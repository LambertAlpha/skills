# Skills

Reusable Claude Code skills — solutions I built while solving real problems with AI agents.

## Available Skills

### [wechat-reader](./wechat-reader)

Parse WeChat Official Account (mp.weixin.qq.com) articles — extract title, author, publish time, body text, and images.

Bypasses desktop CAPTCHA using mobile User-Agent (MicroMessenger), with automatic UA rotation on failure.

```bash
python3 scripts/wechat_reader.py "https://mp.weixin.qq.com/s/xxxxx" --full
```
