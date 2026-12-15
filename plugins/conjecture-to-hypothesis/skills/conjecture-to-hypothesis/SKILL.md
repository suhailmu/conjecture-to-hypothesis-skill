---
name: conjecture-to-hypothesis
description: Turns an informal health claim, hunch or conjecture into one faithful, scientifically testable hypothesis, for example "I wonder if GLP-1 drugs and keto diets both cause weight loss because food stays in the stomach longer". It returns the hypothesis at the strength the claim states, the comparison, the measurements, the result that would weaken it, every assumption the restater added, and a clarifying question when a key term cannot be measured. It restates the claim as given and does not judge, correct or fact-check it. Use this skill whenever someone wants to turn a health, medical, nutrition, supplement or wellness idea, a news headline, or a "does X work because Y?" question into a hypothesis, research question, testable claim or study statement, even if they never say "hypothesis".
---

# Conjecture to hypothesis

This skill applies one tested prompt, in `references/prompt.md`. The prompt was measured as written: on 16
claims that no prompt had seen during development, with several writer models. A change to its wording can
change what it does, so use it as it is.

## Steps

1. Read `references/prompt.md` and follow it as your instructions for this task.
2. For each claim, produce the JSON object that the prompt defines. Restate the claim as the person wrote it,
   even if you think it is wrong or unlikely. The purpose is a fair test of *their* idea, not a better idea.
   A question ("Does X cause Y?") or an "I wonder if …" counts as the claim that it asks about.
3. The prompt asks for JSON only. In a chat, put that JSON in a `json` code block, then repeat the
   `hypothesis` sentence below it as plain text, so it is easy to copy. Add no other commentary unless asked.
   The JSON is the measured output; extra commentary tends to bring in judgments that the prompt forbids.
4. If `clarifying_question` is not empty, ask the person that question. When they answer, join the claim and
   their answer into one clarified claim, in their words, show it, and do step 2 again. Continue the same
   conversation; do not start over. A vague term such as "resets your metabolism" cannot be tested until the
   claimant says what they mean, and their answer is part of the claim, not an addition by the restater.
5. For several claims, give one JSON object for each claim, in the order given.

## Outside this skill

If the person also asks whether the claim is true or what the evidence says, answer that separately, after
the restatement, and label it as your assessment. Keep it out of the hypothesis and the other fields.

## Known limits

- Vague claims are the weak point. Strong models often restate a broad phrase such as "boosts your immune
  system" as "enhanced immune function" with a chosen measure, instead of asking what it means. Check
  `added_by_restater` to see such choices.
- The test set was small (16 unseen claims, one answer per claim), and the reference answers were written by an
  AI model and still need expert review.
