# Skills I use with Codex and Claude Code

English · [简体中文](./README.zh.md)

During finals, the two things I said most were “Keep going” and “Wait, how did we get there?” I wanted to skip a dozen familiar slides and spend five minutes on one line of a proof. That’s how [Study Tutor](./study-tutor/SKILL.md) started.

## Three ways to study the same proof

Take Karger’s minimum cut algorithm. Which part would you like help with?

| I’d ask | Skill |
| --- | --- |
| “Skip the graph review. Walk me through the first contraction with four vertices.” | [Study Tutor](./study-tutor/SKILL.md) |
| “I can follow the proof. How would I ever think to bound the number of edges first?” | [Teaching from Origins](./teaching-from-origins/SKILL.md) |
| “Quiz me on the proof. One question at a time.” | [Socratic Tutor](./socratic-tutor/SKILL.md) |

I adapted [Jane Street’s Socratic Tutor](https://github.com/janestreet/agent_skills/tree/45a7e47ad18b692e0df94df5619bc38b482f3d51/socratic-tutor). I changed the trigger phrases and added a topic hint. It waits for an explicit request to practice, in English or Chinese. The teaching procedure is Jane Street’s. [MIT license](./socratic-tutor/LICENSE.md)

## Four other questions I keep asking

| I’d ask | Skill |
| --- | --- |
| “Applications close Friday. Do I have to decide whether I’d take the offer yet?” | [Decision Review](./decision-review/SKILL.md) |
| “I’ve written this down before. Which note has my current plan?” | [Telos](./telos/SKILL.md) |
| “How do people talk about the same issue on Xiaohongshu, X, and Reddit?” | [TikHub Social Research](./tikhub-social-research/SKILL.md) |
| “I moved a section on my site. Does the old bookmark still work in all three languages?” | [ego-browser](./ego-browser/SKILL.md) |

For big decisions, I like to picture an ordinary Tuesday in each future. Who would I spend the day with? Who would set my schedule? Then I write one sentence while I still have time to check my assumptions.

> I’m leaning toward [choice] because [reason]. If I learn [new evidence] by [date], I’ll switch to [alternative].

## Try one skill

With the [Skills CLI](https://github.com/vercel-labs/skills#install-a-skill), run this from the project where you want to use Study Tutor. Choose your agent when prompted.

```sh
npx skills add LambertAlpha/skills --skill study-tutor
```

You can also copy a whole skill folder into `~/.agents/skills/` for Codex or `~/.claude/skills/` for Claude Code. Keep any existing installation you want to preserve. The folder name is the name to use after `--skill`.

In a new session, attach a lecture deck and try `$study-tutor` in Codex or `/study-tutor` in Claude Code.

> Go through these slides with me. Skip what I know. When we reach the proof, use one small graph all the way through.

Each skill has one English instruction file with examples of English and Chinese requests. You can ask in either language. Study Tutor keeps the course’s original terminology and notation.

## Before using the tools

- **Telos** is a template with a fictional example. Keep personal notes outside the repository and point your agent to the ones you want it to use.
- **TikHub Social Research** includes a Python 3.10+ client. It previews requests offline. [Live queries](./tikhub-social-research/SKILL.md) require your own API key and may cost money.
- **ego-browser** describes how I check websites with [CitroLabs’ ego lite](https://github.com/citrolabs/ego-lite). If you already have the [official skill](https://github.com/citrolabs/ego-lite/tree/main/skills/ego-browser), keep it installed and read mine as a guide. [MIT license](./ego-browser/LICENSE)
