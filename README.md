# Conjecture to hypothesis

A tested prompt, packaged as a Claude skill, that restates an informal health claim as **one faithful,
scientifically testable hypothesis**. It keeps the claim's meaning: the same intervention, outcome, mechanism
and strength. It does not judge, correct or fact-check the claim.

## Before and after

**Conjecture:**

> I wonder if GLP-1 medications and ketogenic diets cause weight loss because food remains in the stomach longer.

**A typical "scientific" rewrite from a chat assistant** (it changes the claim: new mechanism, new outcome, and
"different mechanisms" where the conjecture said one shared mechanism):

> Do ketogenic diets and GLP-1 receptor agonists converge on common gut-brain signaling pathways that suppress
> appetite, despite initiating those effects through different physiological mechanisms?

**With this skill** (writer Claude Haiku 5.5, score 1.00):

> We hypothesize that, among adults, treatment with a GLP-1 receptor agonist reduces body weight compared with
> no GLP-1 receptor agonist treatment, and that this effect is mediated at least in part by delayed gastric
> emptying; and that, among adults, a ketogenic diet reduces body weight compared with a non-ketogenic diet, and
> that this effect is mediated at least in part by delayed gastric emptying.

The full output also gives the comparison, the measurements, the result that would weaken the hypothesis, and a
list of every assumption the writer added. See [examples/glp1.md](examples/glp1.md).

## What you get

| Field | Content |
|---|---|
| `hypothesis` | "We hypothesize that …" with population, comparator, intervention, outcome, and mechanism at the stated strength |
| `comparison` | The groups or conditions to compare |
| `measurements` | How to measure exposure, outcome and mechanism, and the analysis |
| `weakening_result` | The result that would count against the hypothesis |
| `added_by_restater` | Every assumption the writer added (population, comparator, measures) |
| `clarifying_question` | One question, only when a key term cannot be measured (for example "resets your metabolism") |

In a chat, the skill asks the clarifying question and continues with your answer; you do not start again.

## Install

**Claude Code, from GitHub:**

```text
/plugin marketplace add suhailmu/conjecture-to-hypothesis-skill
/plugin install conjecture-to-hypothesis@c2h
```

Then run `/reload-plugins` or start a new session. The skill starts by itself when you give it a health claim;
you can also call it as `/conjecture-to-hypothesis:conjecture-to-hypothesis`.

**Claude Code, by hand:** copy `plugins/conjecture-to-hypothesis/skills/conjecture-to-hypothesis/` to
`~/.claude/skills/conjecture-to-hypothesis/` (all projects) or to `.claude/skills/conjecture-to-hypothesis/`
in one project.

**Claude apps (web, desktop):** download `conjecture-to-hypothesis.skill` from the
[latest release](https://github.com/suhailmu/conjecture-to-hypothesis-skill/releases/latest) and upload it under
your skills settings. You can also zip the folder `conjecture-to-hypothesis/` (the folder with `SKILL.md` in it)
and upload the zip.

**Any model, through an API:** use [prompt/system-prompt.txt](prompt/system-prompt.txt) as the system prompt
and send `Claim: <your claim>` as the user message. The prompt asks for a JSON object with the six fields above.

**For reference only:** [prompt/full-prompt-v1.txt](prompt/full-prompt-v1.txt) is the full 7,030-word prompt
that GEPA produced before compression ("v1" below). It contains material copied from its tuning claims. The
skill does not use it.

## How it was made

1. **An eval for faithfulness.** A reader model sees only the hypothesis. It must pick which version of the
   claim it restates (11 options that differ in strength or mechanism), then give the right verdict on
   made-up study results. Hard gates set the score to 0 for copied claims, truth judgments, missing fields, or
   a wrong decision to ask a clarifying question. Score = faithfulness × (0.5 + 0.5 × scientific-term coverage).
2. **Adjunct screening.** Candidate prompt parts ("adjuncts") were tested one by one and in combination.
3. **GEPA optimization.** The prompt grew from 244 to 7,030 words ("v1"). It also memorized its tuning claims.
4. **Seed bootstrapping.** One Claude Fable 5.2 call rewrote v1 at three lengths, with no topic words.
5. **Length-aware GEPA** from the shortened seed found no further gain.
6. **Acceptance on unseen claims** (8 held-out claims plus 8 new ones), with several writer models.

## Results on 16 unseen claims

| Writer | v1 (7,030 words) | This prompt (1,808 words) |
|---|---|---|
| Claude Haiku 5.5 | 0.863 | 0.803 |
| Claude Sonnet 5.5 | 0.878 | 0.839 |
| Qwen (local, open weights) | 0.715 | 0.715 |

Scores are means from 0 to 1, read by a local Qwen model. For every writer, the 95% interval of the difference
includes zero (one answer per claim, so one claim moves a mean by about 0.06). This prompt is about a quarter of
v1's length.

## Known limits

- **Vague claims are the weak point.** Strong models often turn a broad phrase such as "boosts your immune
  system" into "enhanced immune function" with a chosen measure, instead of asking what it means. Check
  `added_by_restater`.
- **Small test set:** 16 unseen claims in 4 topics (GLP-1, vitamin D, iron, meditation), one answer per claim.
- **Reference answers were written by an AI model** and still need review by clinical and causal-methods
  experts.
- The prompt restates claims. It does not find evidence, and its output is not medical advice.

## Check the files

`python3 -m unittest discover -s tests -v` checks that both prompt copies are byte for byte the tested prompt
and that the skill and plugin files are valid.

## License

MIT. See [LICENSE](LICENSE).
