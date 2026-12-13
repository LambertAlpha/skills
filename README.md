# Skills I use with Codex and Claude Code

During finals, I kept telling my tutor, “Keep going.” Then, a few slides later, “Wait, how did we get there?” I wanted to skip the parts I knew and take my time over a single line of a proof.

That became [Study Tutor](./study-tutor/SKILL.md). Here are a few more questions I keep coming back to and the skills I use to work through them.

## Start with a question

| What I’d ask | Skill |
| --- | --- |
| “Can we skip the review slides and slow down when we get to the new proof?” | [Study Tutor](./study-tutor/SKILL.md) |
| “I can follow the proof. How would I ever think of the first step?” | [Teaching from Origins](./teaching-from-origins/SKILL.md) |
| “Quiz me, one question at a time.” | [Socratic Tutor](./socratic-tutor/SKILL.md), adapted from Jane Street |
| “What would actually change my mind about this choice?” | [Decision Review](./decision-review/SKILL.md) |
| “I’ve written this down before. Which note has the current answer?” | [Telos](./telos/SKILL.md), a template for your own notes |
| “How do people describe this on Xiaohongshu, X and Reddit?” | [TikHub Social Research](./tikhub-social-research/SKILL.md) |
| “Can you keep the text, author and date with this WeChat link?” | [WeChat Reader](./wechat-reader/SKILL.md) |
| “Does my old bookmark still take me to the right place?” | [My ego-browser workflow](./ego-browser/SKILL.md), using CitroLabs’ ego lite |

## Before making a big decision

I like to put a deadline on the question. Do I have to decide today whether to apply, or whether to accept an offer? They ask very different things of me.

[Decision Review](./decision-review/SKILL.md) starts with the costs I can’t afford. Then it asks what I could still do a year from now, what I might regret, what the extra year buys me and how I’d feel about an ordinary Tuesday. I finish by writing down the evidence that would make me switch, while I still have time to go and look for it.

[Telos](./telos/SKILL.md) is a map for finding a fact in notes you choose. It comes with a fictional example. Keep your actual notes outside this repository.

## One topic, three ways to learn it

Consider Karger’s minimum cut algorithm.

- **Study Tutor** walks through a small graph. If the only confusing step is the lower bound on the number of edges, it explains that step and returns to the slides. It defaults to Chinese and keeps the original notation and English technical terms.
- **Teaching from Origins** starts with the problem of shrinking a graph without destroying a minimum cut. It rebuilds the argument so you can see why the probability bound takes its particular form.
- **Socratic Tutor** asks you to do the reasoning. For example, “What cut do you get by putting a single vertex on one side?” It waits for your answer before moving on.

I adapted [Jane Street’s Socratic Tutor](https://github.com/janestreet/agent_skills/tree/45a7e47ad18b692e0df94df5619bc38b482f3d51/socratic-tutor) to distinguish requests for an explanation from explicit requests for practice in Chinese and English. I changed the trigger description and added a topic hint. The teaching procedure is Jane Street’s. See the [original MIT license](./socratic-tutor/LICENSE.md).

## Use a skill

Each folder contains a `SKILL.md`. Copy the whole folder into your agent’s skills directory, or link it to a local clone so future updates come from one place.

For example, on macOS or Linux, start in a directory where you want to keep the clone. These commands install Study Tutor for both agents and leave any existing installation alone.

```sh
git clone https://github.com/LambertAlpha/skills.git
cd skills
for root in "$HOME/.agents/skills" "$HOME/.claude/skills"; do
  mkdir -p "$root"
  if [ ! -e "$root/study-tutor" ] && [ ! -L "$root/study-tutor" ]; then
    ln -s "$PWD/study-tutor" "$root/study-tutor"
  fi
done
```

Start a new session and ask `$study-tutor` in Codex or `/study-tutor` in Claude Code to review a lecture. For example, “跟我过一下这份课件。熟悉的部分跳过，遇到推导就用一个小例子讲。”

If your chat app does not support skills, paste the teaching instructions below the frontmatter into the chat. WeChat Reader also needs its Python script and the `requests` and `beautifulsoup4` packages.

## Reading and browsing

[TikHub Social Research](./tikhub-social-research/SKILL.md) includes a small Python client. The example below runs offline and prints a request plan. A live request needs your own TikHub API key and can cost money. See [the client instructions](./tikhub-social-research/SKILL.md) before enabling it.

```sh
uv run --no-project python tikhub-social-research/scripts/tikhub.py x-search "keyword=community gardens"
```

[ego lite](https://github.com/citrolabs/ego-lite) and its [official skill](https://github.com/citrolabs/ego-lite/tree/main/skills/ego-browser) are by CitroLabs. My [workflow notes](./ego-browser/SKILL.md) cover how I check a site after a change. Keep the installer’s copy if you already have it. The [upstream license](./ego-browser/LICENSE) is included.

### WeChat Reader

You can run the reader directly from the repository with [uv](https://docs.astral.sh/uv/). Replace the example URL with a public article you can access.

```sh
uv run --with requests --with beautifulsoup4 python wechat-reader/scripts/wechat_reader.py "https://mp.weixin.qq.com/s/ARTICLE_ID" --json
```

Use `--full` for plain text. Articles that require a login or verification may be unavailable.
