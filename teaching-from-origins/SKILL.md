---
name: teaching-from-origins
description: "Use when explaining a formula, loss function, algorithm, or technical method and the learner needs to know why it has this shape, not just what it says — 'explain DPO', 'why is there a log here', 'walk me through the derivation', 'I don't get this equation', 讲讲这个公式, 为什么要这样定义, 推导一下. Also for reading a paper's method section to locate its load-bearing assumptions. Keywords: genetic method, motivated derivation, first-principles teaching."
user-invocable: true
argument-hint: "<formula, method, or concept to explain>"
---

# Teaching from Origins

## Overview

Rebuild the concept the way it was forced into existence. Every symbol appears only after a concrete constraint demands it; every limitation is read off the final shape and becomes the next problem.

Lineage: genetic method (Toeplitz 1927), guided reinvention (Freudenthal), the try → fail → fix loop (Lakatos, *Proofs and Refutations*).

**Core rule: no symbol before its reason.**

## When to Use

- Learner asks what a formula / loss / algorithm *is*, has the prerequisites, lacks the field
- "Why is it defined this way?", "where does the log / σ / β come from?"
- Reading a paper's method section to decide what to ablate or how to falsify it

**Do not use** for axiom systems, syntax, API reference, or anything without a problem-driven history — it turns into storytelling. Do not use under time pressure: it is 3–5× slower than formula-first.

## The Loop

```
①  Scene       what we have, what is missing
②  Problem     the one concrete thing we cannot do yet
③  Naive try   the most direct idea                    ┐
④  Failure     show it breaking, with numbers          │  the engine
⑤  Need        the failure defines what is missing     ┘
⑥  Solution    each symbol answers ⑤; state its reason BEFORE writing it
⑦  Assemble    write the formula; read it right-to-left, one decision per layer
⑧  Shape       stare at it: what can it NOT express?
⑨  Next        ⑧ is the next ①
```

③④⑤ are not optional. Without them ⑥ falls from the sky and cannot transfer to new problems.

## Example: SFT loss in one pass

```
①  10k (prompt, good answer) pairs + a model that only outputs next-token probabilities
②  turn them into one differentiable number
③  maximize P(answer) = product of per-token probabilities
④  300 tokens × p<1 → ~10⁻⁹⁰ → float underflow → zero gradient
⑤  need multiplication → addition, without moving the optimum
⑥  log (monotone, product→sum); minus (optimizers minimize); E over dataset;
    sum over answer tokens only (do not train on the prompt)
⑦  L = −E[ Σ_t log π_θ(y_t | x, y_<t) ]   read back: one layer per decision above
⑧  no slot anywhere for a bad answer; y is human-written → ceiling is human
⑨  data must become (x, y_w, y_l)  → next loop (Bradley-Terry, reward model …)
```

## Reading mode: the reverse checklist

| Ask of any unfamiliar formula | Recovers |
|---|---|
| What constraint is this responding to? | ② ⑤ |
| Drop this term — what breaks? | ⑥ · the paper's key ablation |
| What was the naive approach, and why not? | ③ ④ · the fair baseline |
| What can the shape not express? | ⑧ · what would falsify it |
| Author's stated limits vs. shape-read limits — same? | ⑧ check |

## Pacing

- **Default**: pose the question, then answer it yourself. Keep the drive; do not stall waiting.
- **Productive failure**: at most 1–2 stops per chain where the learner tries first (5–10 min, failing counts). Stopping at every step kills momentum.
- **Always close with 2–3 retrieval questions** — variants or predictions, never recall. A clean derivation produces the strongest illusion of mastery there is; the questions are the only check.
- Keep the failed attempts in the text. Do not present only the polished final form.
- In terminals, put display formulas in `$$ … $$` on their own lines; inline math in Unicode.

## Common Mistakes

| Mistake | Fix |
|---|---|
| Formula first, then a symbol-by-symbol table | Delete it. Start at ①. |
| Skipping ③④⑤ to save time | That is the part that transfers. |
| Stopping at ⑦ | ⑧ is where research questions come from. |
| Presenting the reconstruction as history | It is a rational reconstruction; say so if asked. |
| Trusting "I get it now" | It tracks fluency, not durability. Ask the retrieval questions. |
