---
name: ego-browser
description: "A personal workflow for using the installed CitroLabs ego lite browser to inspect a page, verify a site change or navigate a multi-step browser task. Requires the local ego-browser command. Useful for 浏览网页、核对页面、检查上线效果."
---

# A workflow for ego lite

This is a companion to [CitroLabs' official browser skill](https://github.com/citrolabs/ego-lite/tree/main/skills/ego-browser). If the installer already provides an `ego-browser` skill, keep its version in place and use this file as a reading guide. It contains no browser binary, profile, cookies or login data.

1. Run `ego-browser skill` and follow the guide for the installed version. If the command is missing, use the [official installation instructions](https://github.com/citrolabs/ego-lite/blob/main/skills/ego-browser/references/install.md).
2. Reuse the same task space for one goal. Start with a page snapshot. Read what is visible before choosing a control. For content below the fold, request the full page. Use a screenshot when the appearance itself is in question.
3. For a site check, decide in advance what a visitor should be able to do. Follow the visible link and verify the destination and the text on the page. A successful click alone proves little.
4. Keep credentials, browser profiles and private page contents out of shared reports. Hand control back to the user for sign-in, verification or a required manual step. Stop when the user takes control. Do not take an action that changes another account or sends information without the user's authorization.
5. Finish the task space according to the runtime guide. Keep a page open only if the user needs it. Leave unrelated tabs alone.

## A check I use after moving a section

Open the old bookmark. Does it take you to the right heading in the same language? Open a link from the new section and check the destination. Report the final public URL and any broken route. Avoid pasting the entire page into the answer.

The browser and its official skill are maintained by [CitroLabs](https://github.com/citrolabs/ego-lite). The upstream [MIT license](LICENSE) accompanies this workflow.
