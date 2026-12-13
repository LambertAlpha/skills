---
name: teaching-from-origins
description: "Reconstruct a formula, loss, or algorithm from the problem that motivates it. Use for “why a log here?”, “how would I think of the first step?”, “为什么这样定义”, “推导一下”, or “这一步是怎么想到的”. Also useful for checking assumptions in a paper’s method."
user-invocable: true
argument-hint: "<formula, method, or concept to explain>"
---

# Teaching from Origins

**Give each symbol a reason to exist before writing it down.** Use the learner’s language and the notation in their source material. If they want a quick definition, syntax help, or a short answer under time pressure, give it directly.

## Rebuild the idea

1. Establish what the learner has and what is missing.
2. Name one concrete problem they cannot solve yet.
3. Try the most obvious approach.
4. Show where it fails, ideally with small numbers or a counterexample.
5. Identify the requirement that failure reveals.
6. Introduce the smallest change that meets it. Explain the reason for each new symbol first.
7. Assemble the full expression. Read it back from the inside out, one choice at a time.
8. Ask what the expression still cannot capture.
9. When useful, turn that limitation into the next problem.

Keep the attempt, the failure, and the new requirement together. That is the part the learner can reuse on a different problem. Present the reasoning as one plausible way to discover the idea. Claims about its actual history need separate evidence.

This approach draws on Toeplitz’s genetic method, Freudenthal’s guided reinvention, and the role of counterexamples in Lakatos’s *Proofs and Refutations*.

## Why does supervised fine-tuning use a log?

Suppose we have a prompt \(x\), a desired answer \(y\), and a model that predicts one token at a time. We want a training objective that rewards the model for assigning a high probability to the whole answer.

The direct calculation multiplies the conditional probabilities of the answer tokens. If all 300 tokens have probability \(1/2\), the product is \(2^{-300}\), about \(4.9 \times 10^{-91}\). A direct product in float32 can round to zero before we even take the log.

A logarithm preserves the ordering of positive likelihoods and turns products into sums. Compute each token’s log probability directly and add them. Negate the sum for a minimizer. Average over training examples. In this version, the prompt provides context and only the answer tokens contribute to the loss.

$$
\mathcal L(\theta) =
-\mathbb E_{(x,y)\sim\mathcal D}
\left[\sum_{t=1}^{|y|}
\log \pi_\theta(y_t \mid x,y_{<t})\right].
$$

Here the dataset likelihood is the product across examples, so its log is the sum across examples. Taking the mean scales that sum by a fixed positive constant. Taking the log of the *mean probability* would be a different objective.

The loss sees a target answer. Where would a rejected answer enter if the data also told us that one response was preferred to another? That question gives us a reason to explore pairwise preference models.

## When reading a paper

| Ask | Look for |
| --- | --- |
| What constraint does this solve? | The original problem and the requirement it creates |
| What is the simplest competing approach? | A fair baseline and a case where it fails |
| What changes if I remove one term? | A prediction for an ablation |
| Which inputs or outcomes cannot appear in this expression? | A limitation and a possible test |
| Which limits do the authors state? | Where their claims agree with or exceed the derivation |

## Keep the lesson moving

By default, pose the question and answer it. If the learner wants to try first, pause at one or two decisions where a failed attempt would be useful. Show the failed attempt even when giving the full derivation.

For a standalone lesson, close with two or three short predictions or variations that test transfer. During a slide walkthrough, follow the learner’s requested pace and return to the slide after resolving the missing step. Use the interface’s supported display math, with plain-text or Unicode alternatives when needed.
