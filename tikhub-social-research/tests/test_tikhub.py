"""Offline contract checks. Replace both the environment lookup and the transport."""

import io
import json
import unittest
from contextlib import redirect_stderr, redirect_stdout
from unittest.mock import patch
from urllib.parse import parse_qs, urlsplit

from scripts import tikhub


class ClientTests(unittest.TestCase):
    def setUp(self):
        env = patch.object(tikhub.os, "getenv", return_value="offline-test-value")
        transport = patch.object(tikhub, "HTTPSConnection")
        self.getenv = env.start()
        self.addCleanup(env.stop)
        self.transport = transport.start()
        self.addCleanup(transport.stop)
        self.connection = self.transport.return_value
        self.response = self.connection.getresponse.return_value.__enter__.return_value
        self.response.status = 200
        self.response.read.return_value = b'{"code":200,"data":[1],"cache_url":"omitted"}'

    def invoke(self, *arguments, success=True):
        out, err = io.StringIO(), io.StringIO()
        with redirect_stdout(out), redirect_stderr(err):
            status = tikhub.main(list(arguments))
        self.assertNotIn("offline-test-value", out.getvalue() + err.getvalue())
        self.assertNotIn("private-input", out.getvalue() + err.getvalue())
        if success:
            self.assertEqual(status, 0, err.getvalue())
            self.assertEqual(err.getvalue(), "")
            return json.loads(out.getvalue())
        self.assertNotEqual(status, 0)
        self.assertEqual(out.getvalue(), "")
        self.assertTrue(err.getvalue())
        return err.getvalue()

    def test_previews_use_no_credentials_or_network(self):
        cases = [
            ("x-post", "url=https://x.com/example/status/123", "twitter/web/fetch_tweet_detail", "tweet_id"),
            ("x-search", "keyword=private-input", "twitter/web/fetch_search_timeline", "keyword"),
            ("x-replies", "tweet_id=42", "twitter/web/fetch_post_comments", "tweet_id"),
            ("xhs-search", "keyword=private-input", "xiaohongshu/app_v2/search_notes", "keyword"),
            ("xhs-note", "note_id=0123456789abcdef01234567", "xiaohongshu/app_v2/get_note_detail", "note_id"),
            ("linkedin-jobs", "keywords=private-input", "linkedin/web_v2/search_jobs", "keywords"),
            ("reddit-search", "query=private-input", "reddit/app/fetch_dynamic_search", "query"),
            ("youtube-captions", "video_id=abcdefghijk", "youtube/web_v2/get_video_captions", "video_id"),
            ("bilibili-subtitles", "a_id=1 c_id=2", "bilibili/web/fetch_video_subtitle", "a_id c_id"),
            ("wechat-article", "url=https://mp.weixin.qq.com/s/example", "wechat_mp/v2/fetch_article_detail", "raw url"),
        ]
        for action, args, path, names in cases:
            with self.subTest(action=action):
                self.assertEqual(self.invoke(action, *args.split()), {
                    "method": "POST" if action == "wechat-article" else "GET",
                    "endpoint": "https://api.tikhub.io/api/v1/" + path,
                    "parameters": names.split(),
                })
        self.getenv.assert_not_called()
        self.transport.assert_not_called()

    def test_invalid_parameters_are_rejected_before_key_lookup(self):
        for args in [
            ("private-input",),
            ("x-post", "tweet_id=123", "url=https://x.com/example/status/123"),
            ("x-post", "tweet_id=123", "tweet_id=456"),
            ("x-post", "tweet_id=0"),
            ("x-post", "tweet_id=１２３"),
            ("x-search", "keyword=   "),
            ("x-search", "keyword=abc", "search_type=invalid"),
            ("x-replies", "tweet_id=42", "api_key=private-input"),
            ("xhs-note", "note_id=short"),
            ("linkedin-jobs", "keywords=foo\nbar"),
            ("reddit-search", "query=" + "a" * 513),
            ("youtube-captions", "video_id=abcdefghijk", "format=invalid"),
            ("bilibili-subtitles", "a_id=1"),
            ("wechat-article", "url=https://mp.weixin.qq.com/s/example", "raw=true"),
            ("x-post", "tweet_id=42", "--live"),
        ]:
            with self.subTest(args=args):
                self.invoke(*args, "--live", success=False)
        self.getenv.assert_not_called()
        self.transport.assert_not_called()

    def test_malformed_urls_never_reach_the_network(self):
        for url in [
            "http://x.com/example/status/123",
            "https://x.com.evil.invalid/example/status/123",
            "https://x.com@evil.invalid/example/status/123",
            "https://[broken/example/status/123",
            "https://x.com/example/status/123/extra",
            "https://x.com/example/status/%31",
            "https://mp.weixin.qq.com.evil.invalid/s/example",
            "https://mp.weixin.qq.com/s?__biz=x",
            "https://mp.weixin.qq.com/s/../../example",
        ]:
            with self.subTest(url=url):
                for action in ("x-post", "wechat-article"):
                    self.invoke(action, "url=" + url, "--live", success=False)
        self.transport.assert_not_called()

    def test_missing_or_invalid_key(self):
        for value in ("", "   ", "bad\r\nkey"):
            self.getenv.return_value = value
            error = self.invoke("x-post", "tweet_id=123", "--live", success=False)
            self.assertIn("TIKHUB_API_KEY", error)
        self.transport.assert_not_called()

    def test_get_sends_only_extracted_id_and_prints_only_data(self):
        url = "https://twitter.com/example/status/123?ref=private-input#extra"
        self.assertEqual(self.invoke("x-post", "url=" + url, "--live"), [1])
        self.transport.assert_called_once_with("api.tikhub.io", timeout=30)
        self.connection.request.assert_called_once_with(
            "GET", "/api/v1/twitter/web/fetch_tweet_detail?tweet_id=123", body=None,
            headers={"Authorization": "Bearer offline-test-value", "Accept": "application/json"},
        )
        self.connection.close.assert_called_once()

    def test_search_encodes_values_as_distinct_parameters(self):
        self.invoke("x-search", "keyword=猫 & dog", "cursor=a+b=", "search_type=Latest", "--live")
        path = self.connection.request.call_args.args[1]
        self.assertEqual(parse_qs(urlsplit(path).query), {
            "keyword": ["猫 & dog"], "cursor": ["a+b="], "search_type": ["Latest"]
        })

    def test_wechat_post_omits_tracking_parameters(self):
        for suffix in ("/s/example", "/s?__biz=abcd&mid=123&idx=1&sn=abcd"):
            url = "https://mp.weixin.qq.com" + suffix
            tracked = url + ("&" if "?" in url else "?") + "ref=private-input"
            self.invoke("wechat-article", "url=" + tracked, "--live")
            call = self.connection.request.call_args
            self.assertEqual(call.args, ("POST", "/api/v1/wechat_mp/v2/fetch_article_detail"))
            self.assertEqual(call.kwargs["headers"]["Content-Type"], "application/json")
            self.assertEqual(json.loads(call.kwargs["body"]), {"url": url, "raw": False})

    def test_no_redirects_retries_or_error_body(self):
        for status in (302, 401, 429, 500):
            self.response.status = status
            self.connection.request.reset_mock()
            self.invoke("x-post", "tweet_id=42", "--live", success=False)
            self.connection.request.assert_called_once()
            self.response.read.assert_not_called()
        self.connection.request.reset_mock()
        self.connection.request.side_effect = TimeoutError("private-input")
        self.invoke("x-post", "tweet_id=42", "--live", success=False)
        self.connection.request.assert_called_once()

    def test_unsafe_or_invalid_responses_are_withheld(self):
        for payload in (
            b"private-input",
            b'{"code":500,"data":"private-input"}',
            b'{"code":200,"message":"private-input"}',
            b'{"code":200,"data":{"text":"offline-test-value"}}',
        ):
            self.response.read.return_value = payload
            self.invoke("x-post", "tweet_id=42", "--live", success=False)


if __name__ == "__main__":
    unittest.main()
