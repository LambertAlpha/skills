"""Preview a TikHub read offline, or make one explicit, potentially billable request."""

import json
import os
import re
import sys
from contextlib import closing
from http.client import HTTPException, HTTPSConnection
from urllib.parse import parse_qs, urlencode, urlsplit

HOST = "api.tikhub.io"
MAX_BYTES = 16 * 1024 * 1024

# Method, endpoint relative to /api/v1/, required keys, optional keys.
ACTIONS = {
    "x-post": ("GET", "twitter/web/fetch_tweet_detail", ("tweet_id",), ()),
    "x-search": ("GET", "twitter/web/fetch_search_timeline", ("keyword",), ("search_type", "cursor")),
    "x-replies": ("GET", "twitter/web/fetch_post_comments", ("tweet_id",), ("cursor",)),
    "xhs-search": ("GET", "xiaohongshu/app_v2/search_notes", ("keyword",), ()),
    "xhs-note": ("GET", "xiaohongshu/app_v2/get_note_detail", ("note_id",), ()),
    "linkedin-jobs": ("GET", "linkedin/web_v2/search_jobs", ("keywords",), ()),
    "reddit-search": ("GET", "reddit/app/fetch_dynamic_search", ("query",), ()),
    "youtube-captions": ("GET", "youtube/web_v2/get_video_captions", ("video_id",), ("language_code", "format")),
    "bilibili-subtitles": ("GET", "bilibili/web/fetch_video_subtitle", ("a_id", "c_id"), ()),
    "wechat-article": ("POST", "wechat_mp/v2/fetch_article_detail", ("url",), ()),
}

ID = r"[1-9][0-9]{0,19}"
PATTERNS = {
    "tweet_id": ID,
    "a_id": ID,
    "c_id": ID,
    "note_id": r"[0-9a-fA-F]{24}",
    "video_id": r"[A-Za-z0-9_-]{11}",
    "search_type": r"Top|Latest|Media|People|Lists",
    "language_code": r"[A-Za-z0-9.-]{1,32}",
    "format": r"srt|xml|json3|txt",
}


class ClientError(Exception):
    """An error safe to display without including user or server input."""


def article_or_post(action, url):
    """Keep only canonical article fields or the post ID. Never visit the input URL."""
    if len(url) > 2048 or re.search(r"\s|\\|%(?![0-9a-fA-F]{2})", url):
        raise ClientError("Invalid URL.")
    parts = urlsplit(url)
    host = parts.netloc.lower()
    if parts.scheme != "https":
        raise ClientError("An HTTPS URL is required.")
    if action == "x-post" and host in {"x.com", "www.x.com", "twitter.com", "www.twitter.com"}:
        match = re.fullmatch(rf"/(?:[A-Za-z0-9_]{{1,15}}|i/web)/status/({ID})/?", parts.path)
        if match:
            return {"tweet_id": match[1]}
    if action == "wechat-article" and host == "mp.weixin.qq.com":
        base = "https://mp.weixin.qq.com/s"
        if re.fullmatch(r"/s/[A-Za-z0-9_-]+", parts.path):
            return {"url": base + parts.path[2:]}
        if parts.path == "/s":
            query = parse_qs(parts.query, keep_blank_values=True)
            fields = ("__biz", "mid", "idx", "sn")
            if all(len(query.get(k, [])) == 1 and query[k][0] for k in fields):
                params = {k: query[k][0] for k in fields}
                return {"url": base + "?" + urlencode(params)}
    raise ClientError("Expected a canonical post or article URL.")


def prepare(action, arguments):
    if action not in ACTIONS:
        raise ClientError("Unknown action. Use --help for the supported actions.")
    method, endpoint, required, optional = ACTIONS[action]
    params = {}
    for item in arguments:
        name, sep, value = item.partition("=")
        if not sep or name in params or not value.strip() or not value.isprintable():
            raise ClientError("Use unique key=value arguments with nonempty values.")
        params[name] = value

    if params.keys() == {"url"} and action in {"x-post", "wechat-article"}:
        params = article_or_post(action, params["url"])
    if not set(required) <= params.keys() or params.keys() - set(required + optional):
        raise ClientError("Missing or unsupported parameters. See --help.")
    for name, value in params.items():
        limit = {"query": 512, "cursor": 8192, "url": 2048}.get(name, 1024)
        if len(value) > limit or (name in PATTERNS and not re.fullmatch(PATTERNS[name], value)):
            raise ClientError(f"Invalid value for {name}.")
    if action == "wechat-article":
        return method, "/api/v1/" + endpoint, {**params, "raw": False}
    return method, "/api/v1/" + endpoint, params


def fetch(method, path, params):
    key = os.getenv("TIKHUB_API_KEY", "")
    if not re.fullmatch(r"[A-Za-z0-9._~+/-]+=*", key):
        raise ClientError("Set a valid TIKHUB_API_KEY in the environment for --live.")
    headers = {"Authorization": "Bearer " + key, "Accept": "application/json"}
    body = None
    if method == "POST":
        headers["Content-Type"] = "application/json"
        body = json.dumps(params).encode("utf-8")
    else:
        path += "?" + urlencode(params)

    # A direct HTTPS connection does not follow redirects or retry failed requests.
    with closing(HTTPSConnection(HOST, timeout=30)) as connection:
        connection.request(method, path, body=body, headers=headers)
        with connection.getresponse() as response:
            if response.status != 200:
                raise ClientError(f"TikHub returned HTTP {response.status}.")
            payload = response.read(MAX_BYTES + 1)
    if len(payload) > MAX_BYTES:
        raise ClientError("Response exceeded the size limit.")
    result = json.loads(payload)
    if not isinstance(result, dict) or result.get("code") != 200 or "data" not in result:
        raise ClientError("Unsuccessful or unexpected TikHub response.")
    output = json.dumps(result["data"], ensure_ascii=False, allow_nan=False)
    if key in output:
        raise ClientError("Withheld a response containing the API key.")
    return output


def main(argv):
    if not argv or argv in (["--help"], ["-h"]):
        print(__doc__)
        print("python scripts/tikhub.py ACTION key=value ... [--live]")
        for action, (_, _, required, optional) in ACTIONS.items():
            args = [f"{name}=..." for name in required]
            if action == "x-post":
                args.append("or url=...")
            print(" ", action, *args, *(f"[{name}=...]" for name in optional))
        return 0 if argv else 2
    try:
        args = list(argv)
        live = "--live" in args
        if live:
            args.remove("--live")
        if not args:
            raise ClientError("An action is required. See --help.")
        method, path, params = prepare(args[0], args[1:])
        if live:
            print(fetch(method, path, params))
        else:
            print(json.dumps({
                "method": method, "endpoint": f"https://{HOST}{path}", "parameters": sorted(params)
            }))
        return 0
    except ClientError as error:
        print(error, file=sys.stderr)
    except (OSError, HTTPException, ValueError, RecursionError):
        print("Invalid input, network failure or malformed response.", file=sys.stderr)
    return 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
