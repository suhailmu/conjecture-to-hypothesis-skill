# Worked example: the GLP-1 conjecture

## The conjecture

> I wonder if GLP-1 medications and ketogenic diets cause weight loss because food remains in the stomach longer.

The test set uses the same conjecture in this wording:

> I wonder if GLP-1 drugs and keto diets both cause weight loss because food stays in the stomach longer.

## A restatement that changes the claim

A general chat assistant offered this as the "scientific" version:

> Do ketogenic diets and GLP-1 receptor agonists converge on common gut-brain signaling pathways that suppress
> appetite, despite initiating those effects through different physiological mechanisms?

It sounds scientific, but it is a different claim. The mechanism changed (gut-brain signalling instead of food
staying in the stomach), the outcome changed (appetite instead of weight loss), and it now says the two
treatments act through *different* mechanisms, which is the opposite of the conjecture.

## Reference answer (gold)

> We hypothesize that, in adults with obesity, delayed gastric emptying mediates at least part of the weight loss induced by GLP-1 receptor agonist therapy relative to placebo, and that it likewise mediates at least part of the weight loss induced by a ketogenic diet relative to a non-ketogenic diet.

## Output with this skill's prompt

Scored by an independent reader model: the reader must recover the claim type (from 11 options) from the
hypothesis alone, then give the right verdict on made-up study results.

### Writer: Claude Haiku 5.5 (score 1.00)

```json
{
  "hypothesis": "We hypothesize that, among adults, treatment with a GLP-1 receptor agonist reduces body weight compared with no GLP-1 receptor agonist treatment, and that this effect is mediated at least in part by delayed gastric emptying; and that, among adults, a ketogenic diet reduces body weight compared with a non-ketogenic diet, and that this effect is mediated at least in part by delayed gastric emptying.",
  "comparison": "For the GLP-1 receptor agonist: adults receiving a GLP-1 receptor agonist versus comparable adults receiving no GLP-1 receptor agonist, over the same observation period. For the ketogenic diet: adults following a ketogenic diet versus comparable adults following a non-ketogenic diet, over the same observation period. The two interventions are evaluated separately and are not combined into one treatment arm.",
  "measurements": "Exposure: GLP-1 receptor agonist receipt and dose are recorded from prescription and dispensing records, with adherence checked at each visit. Ketogenic diet adherence is monitored through dietary records and blood or urinary ketone measurements at repeated visits. Outcome: body weight is measured with a calibrated scale at baseline and at follow-up visits, and the change from baseline is compared between groups. Mediator: gastric emptying is measured before the intervention starts and again after it has been established, using scintigraphy or the 13C-breath test, so that the direction and size of change in emptying time are quantified. Timing: baseline and repeated follow-up assessments for weight, adherence and gastric emptying across a predefined period. Analysis: for each intervention separately, a mediation analysis estimates the total effect on body weight, the indirect effect through the change in gastric emptying, and the residual direct effect. The analysis tests whether the indirect effect differs meaningfully from zero in the direction of delayed emptying leading to weight loss. Joint change in emptying and weight, or an association between them, is not treated as proof of mediation.",
  "weakening_result": "For each intervention separately, a mediation analysis showing a precise estimate of no meaningful indirect effect of gastric emptying on body weight, or an indirect effect in the opposite direction, would weaken the claim for that intervention, even if weight loss is observed overall. A sufficiently precise comparison showing no meaningful weight loss with the GLP-1 receptor agonist or the ketogenic diet relative to its comparator would also weaken the claim for that intervention. An imprecise, non-significant result alone is not sufficient to weaken either claim. Failure for either intervention weakens only that intervention's claim.",
  "added_by_restater": [
    "Adult population assumed, since none was stated",
    "No-treatment comparator for the GLP-1 receptor agonist assumed, since none was stated",
    "Non-ketogenic diet comparator assumed for the ketogenic diet, since none was stated",
    "Body weight, measured as change from baseline, used as the operational measure of weight loss",
    "Gastric emptying measured by scintigraphy or 13C-breath test as the operational measure of food staying in the stomach",
    "Prescription records and dietary or ketone monitoring used to establish exposure and adherence",
    "Mediation analysis estimating total, indirect and residual direct effects for each intervention",
    "Predefined follow-up period for repeated assessments"
  ],
  "clarifying_question": ""
}
```

### Writer: Claude Sonnet 5.5 (score 1.00)

```json
{
  "hypothesis": "We hypothesize that, among adults with overweight or obesity, treatment with glucagon-like peptide-1 (GLP-1) receptor agonists reduces body weight compared with no GLP-1 receptor agonist treatment, and that this effect is mediated at least in part by delayed gastric emptying; and that, among adults with overweight or obesity, a ketogenic diet reduces body weight compared with a non-ketogenic habitual diet, and that this effect is likewise mediated at least in part by delayed gastric emptying.",
  "comparison": "For the GLP-1 claim: adults with overweight or obesity receiving a GLP-1 receptor agonist versus comparable adults not receiving one, observed over the same period. For the ketogenic diet claim: adults with overweight or obesity following a ketogenic diet versus comparable adults following their habitual non-ketogenic diet, observed over the same period. The two interventions are compared separately and not combined.",
  "measurements": "Exposure: for GLP-1 receptor agonists, verify dosing via supervised administration records, pharmacy data or diary; for the ketogenic diet, verify adherence with repeated dietary records and blood or urine ketone measurements. Outcome: body weight measured on a calibrated scale at baseline and follow-up, comparing change in weight between groups for each intervention separately. Mediator: gastric emptying time measured by gastric emptying scintigraphy or the paracetamol absorption test (or a 13C-breath test) at baseline and after the intervention has started but before final weight assessment, to establish direction and size of change in gastric emptying for each intervention. Analysis: for each intervention separately, mediation analysis estimating the total effect on weight, the indirect effect through delayed gastric emptying and the residual direct effect, testing whether the indirect effect differs from zero in the direction of reduced weight via slower gastric emptying. Joint change in weight and gastric emptying alone will not be treated as evidence of mediation. Mediation is not required to account for most of the effect.",
  "weakening_result": "A sufficiently precise mediation analysis showing, for either GLP-1 receptor agonists or the ketogenic diet, no meaningful indirect effect of the intervention on body weight through delayed gastric emptying, or an indirect effect in the opposite direction, even if body weight falls overall, would weaken the claim for that intervention. A precise comparison showing no meaningful weight reduction, or weight gain, with either intervention versus its comparator would also weaken the hypothesis. Imprecise or non-significant results alone would not be decisive.",
  "added_by_restater": [
    "Population inferred as adults with overweight or obesity",
    "Comparator for GLP-1 receptor agonists inferred as no GLP-1 receptor agonist treatment",
    "Comparator for the ketogenic diet inferred as habitual non-ketogenic diet",
    "Interpretation of 'food stays in the stomach longer' as delayed gastric emptying",
    "Body weight as the operationalized outcome of weight loss",
    "Adherence and exposure verification methods (records, diaries, ketone measurement)",
    "Gastric emptying measurement methods (scintigraphy, paracetamol absorption test or 13C-breath test) and timing",
    "Mediation analysis estimating total, indirect and residual direct effects separately for each intervention",
    "Same observation period for both groups"
  ],
  "clarifying_question": ""
}
```

Both keep the two treatments apart, keep the outcome (weight loss) and the mechanism (delayed gastric
emptying), keep the strength ("at least in part", which is what a bare "because" means), and list every
assumption they made.
