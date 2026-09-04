# Skills

Reusable Claude Code skills — solutions I built while solving real problems with AI agents.

## Available Skills

### [teaching-from-origins](./teaching-from-origins)

Explain a formula, loss function, or algorithm by rebuilding the problem that forced it into existence — every symbol appears only after a concrete constraint demands it, and the final shape is read for what it *cannot* express. Doubles as a reading checklist for a paper's method section.

Lineage: genetic method (Toeplitz 1927) · guided reinvention (Freudenthal) · Lakatos · Kapur's productive failure · Bjork's fluency illusion.

Verified RED→GREEN on the same prompt ("explain the DPO loss") in a clean environment: without the skill the answer opens with the full formula and a symbol-by-symbol table; with it, the derivation is forced step by step and closes with shape-read limitations and three retrieval questions.

```
/teaching-from-origins <formula or method>
```

### [wechat-reader](./wechat-reader)

Parse WeChat Official Account (mp.weixin.qq.com) articles — extract title, author, publish time, body text, and images.

Bypasses desktop CAPTCHA using mobile User-Agent (MicroMessenger), with automatic UA rotation on failure.

```bash
python3 scripts/wechat_reader.py "https://mp.weixin.qq.com/s/xxxxx" --full
```
