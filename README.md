# Skills for studying and reading

I use these skills with Codex and Claude Code. When I’m studying, I switch between three kinds of help. Sometimes I want to move through a lecture quickly. Sometimes I want to understand where one equation came from. Sometimes I want the tutor to put the question back to me.

## Pick a skill

| What you want to do | Skill | Try asking |
| --- | --- | --- |
| Review a lecture | [study-tutor](./study-tutor/SKILL.md) | “Walk me through these slides. Skip the review and slow down at the first new idea.” |
| Reconstruct a derivation | [teaching-from-origins](./teaching-from-origins/SKILL.md) | “Why does this algorithm need randomization? Show me where a deterministic approach breaks.” |
| Practice without seeing the answer | [socratic-tutor](./socratic-tutor/SKILL.md) · adapted from Jane Street | “Drill me on randomized algorithms, one question at a time.” |
| Read a public WeChat article | [wechat-reader](./wechat-reader/SKILL.md) | “Extract the article text, author, publication date, and image links from this URL.” |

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

## WeChat Reader

You can run the reader directly from the repository with [uv](https://docs.astral.sh/uv/). Replace the example URL with a public article you can access.

```sh
uv run --with requests --with beautifulsoup4 python wechat-reader/scripts/wechat_reader.py "https://mp.weixin.qq.com/s/ARTICLE_ID" --json
```

Use `--full` for plain text. Articles that require a login or verification may be unavailable.
