# 我在 Codex 和 Claude Code 里用的 Skills

[English](./README.md) · 简体中文

期末复习时，我说得最多的两句话大概是「继续」和「等一下，这一步怎么来的？」前面十几页课件我都学过，可以一口气翻过去。但证明里有一行，我愿意花五分钟把它弄明白。[Study Tutor](./study-tutor/SKILL.md) 就是这么来的。

## 同一个证明，三种学法

拿 Karger 的最小割算法来说，选哪个取决于你现在卡在哪儿。

| 什么时候用 | 选哪个 Skill | 我会怎么问 |
| --- | --- | --- |
| 复习时大部分都懂，只想在卡住的地方慢下来。 | [Study Tutor](./study-tutor/SKILL.md) | 「图论基础跳过吧。拿一张四个顶点的图，带我做一次边收缩。」 |
| 照着答案看，每一步都懂，换我自己却想不到这个思路。 | [Teaching from Origins](./teaching-from-origins/SKILL.md) | 「我怎么会想到先给边数找个下界？」 |
| 合上书，想试试自己能不能把道理讲清楚。 | [Socratic Tutor](./socratic-tutor/SKILL.md) | 「考考我这个证明，一次问一道，等我答完。」 |

Socratic Tutor 改自[简街（Jane Street）的原版](https://github.com/janestreet/agent_skills/tree/45a7e47ad18b692e0df94df5619bc38b482f3d51/socratic-tutor)。我调整了中英文触发词，加了主题提示。说「讲讲」时先讲，等我明确说「考我」才开始提问。教学流程沿用简街原版。[MIT 许可](./socratic-tutor/LICENSE.md)

## 我还常问这四个问题

| 什么时候用 | 选哪个 Skill | 我会怎么问 |
| --- | --- | --- |
| 几条路都说得通，想弄清什么证据会让我改主意。 | [Decision Review](./decision-review/SKILL.md) | 「周五就截止申请了。我今天就得想清楚拿到 offer 去不去吗？」 |
| 计划改过几次，希望新对话能接着最新的笔记往下聊。 | [Telos](./telos/SKILL.md) | 「这事我写过好几次了，哪篇笔记里是我现在的打算？」 |
| 想比较不同社区的一手经历，也想回到原帖核实细节。 | [TikHub Social Research](./tikhub-social-research/SKILL.md) | 「同一个问题，小红书、X 和 Reddit 上的人分别怎么说？」 |
| 网站改版后，想从访客的角度把常用操作走一遍。 | [ego-browser](./ego-browser/SKILL.md) | 「网站有一栏搬家了。拿旧书签试试，三个语言版本还能找到它吗？」 |

做重大选择时，我喜欢想想每条路上一个普通的星期二。那天我跟谁一起工作？时间由谁安排？趁还有机会去求证，先写下一句话。

> 我暂选［方案］，理由是［理由］。如果在［日期］前看到［新证据］，我会改选［另一方案］。

## 先试一个

用 [Skills CLI](https://github.com/vercel-labs/skills#install-a-skill) 安装 Study Tutor 时，在你想用它的项目目录里运行下面这条命令，按提示选择客户端。

```sh
npx skills add LambertAlpha/skills --skill study-tutor
```

也可以把整个技能文件夹复制到 Codex 的 `~/.agents/skills/` 或 Claude Code 的 `~/.claude/skills/` 下。已有自己改过的版本就先保留。想换一个试试，把 `--skill` 后面的名字换成对应的文件夹名即可。

开一个新对话，附上课件，在 Codex 里输入 `$study-tutor`，在 Claude Code 里输入 `/study-tutor`，然后试着这样说。

> 跟我过一遍这份课件，熟悉的跳过。讲到证明的时候，用同一张小图从头推到尾。

每个 Skill 只维护一份英文指令，里面有中英文触发示例。你可以直接用中文提问。Study Tutor 会保留课件里的英文术语和原有符号。

## 使用前留意

- **Telos** 提供索引模板，示例是虚构的。个人笔记留在仓库外，只告诉助手允许查阅的位置。
- **TikHub Social Research** 附带一个 Python 3.10+ 客户端，默认离线预览。[实际查询](./tikhub-social-research/SKILL.md)需要自己提供 API 密钥，可能产生费用。
- **ego-browser** 记录了我用 [CitroLabs 的 ego lite](https://github.com/citrolabs/ego-lite) 检查网页的做法。如果已经安装了[官方 Skill](https://github.com/citrolabs/ego-lite/tree/main/skills/ego-browser)，保留原版，把这份当作使用笔记就好。[MIT 许可](./ego-browser/LICENSE)
