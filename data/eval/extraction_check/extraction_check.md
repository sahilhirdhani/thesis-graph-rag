# Extraction accuracy check (knowledge graph rules)

**Rater: Claude (Anthropic), a large language model.** This is an LLM-assisted check, not an
independent human rating. Claude had also reviewed these rules earlier in the project, so the check
is not independent of the extraction and review process. Report it as such.

Date: 2026-12-07. Graph checked: the version before the fixes listed below (570 rules, 420 recommendations).

## Method

- **Population.** All 420 recommendations in the graph: 390 extracted by Gemini (chat) and then
  reviewed, plus 30 written by hand.
- **Sample.** 30 recommendations drawn at random with a fixed seed (20261207), stratified by guideline
  in proportion to its size: NICE NG203 12, KDIGO 2024 12, UKKA 2023 4, ADA 2024 1, ADA 2025 1.
  28 were Gemini-extracted and 2 hand-written. 5 had no rule, because their text has no
  patient-level recommendation.
- **Unit of rating.** Each extracted rule (45 rules), compared with the recommendation text.
  - **correct:** conditions, action and target match the text.
  - **minor:** right idea with a small slip (an approximated or missing qualifier, an odd verb).
  - **wrong:** the rule would lead to a different recommendation than the text.
- **Per recommendation:** also whether the text recommends something no rule captures ("missing rule").
- **Files.** `extraction_check_rated_by_claude.xlsx` holds every rule with its rating and a note.
  `sample_rows.json` holds the sample.

## Results (95% Wilson confidence intervals)

| Measure | Result | 95% CI |
|---|---|---|
| Rules rated correct | 38 / 45 = **84.4%** | 71.2–92.3% |
| Rules rated correct or minor | 44 / 45 = **97.8%** | 88.4–99.6% |
| Rules rated wrong | 1 / 45 = 2.2% | 0.4–11.6% |
| Recommendations with all rules correct | 24 / 30 = **80.0%** | 62.7–90.5% |
| Recommendations with a missing rule | 0 / 30 | — |

By guideline, the share of recommendations fully correct: NICE 10/12, KDIGO 9/12, UKKA 3/4,
ADA 2024 1/1, ADA 2025 1/1.

## Errors found

| # | Recommendation | Rating | Problem |
|---|---|---|---|
| 20 | KDIGO PP1.1.3.1 (proof of chronicity) | 1 wrong, 1 minor | The ways chronicity *can be established* (imaging, pathology) were turned into tests for everyone with CKD. A kidney biopsy for everyone is a wrong reading. |
| 12 | NICE 1.9.19 (maintenance iron) | minor | The text joins its iron-replete criteria with OR (hypochromic <6% OR reticulocyte Hb >29 pg OR TSAT >20% with ferritin >100). The rule made ferritin >100 mandatory. |
| 17 | KDIGO PP5.4.5 (pre-emptive transplant in children) | minor | Added a "rapid eGFR decline" condition that the text does not state. |
| 3 | NICE 1.11.1 (dietary phosphate advice) | minor | The section's context (hyperphosphataemia, CKD stage 4–5) was not carried into the rule. |
| 16 | KDIGO PP2.1.5 (ACR doubling) | minor | "Doubling of ACR" was approximated as "ACR rising". |
| 27 | UKKA multimorbidity.1 | minor | Multimorbidity was not captured, because no variable expresses it; only frailty was. |

The minor errors are mostly approximations forced by the fixed variable list (no variable for
"ACR doubled" or "multimorbidity"), or section context that was not carried down. The one wrong rule
turns a list of evidence sources into actions.

## Corrections made before the benchmark (graph freeze)

Fixed because the error changes what the rule says:
- **KDIGO PP1.1.3.1:** removed the ultrasound and biopsy rules.
- **NICE 1.9.19:** the iron-replete criteria are now one OR-condition stated as a caveat; ferritin is no longer required on its own.
- **KDIGO PP5.4.5:** removed the added "rapid eGFR decline" condition.

Left as they are, and listed as limitations: items 3, 16 and 27. They are approximations of the
variable list, not misreadings.

After the fixes the graph has 568 rules, and graph tests T1–T3 are still at 100%. None of the
corrected rules is used by a dev case, so the dev results stay valid.

The accuracy above is measured **before** the corrections. The sample is now no longer an unbiased
estimate for the corrected graph (its errors were fixed and the rest of the graph was not), so the
pre-correction figure is the one to report.

## Separate finding: a hand-written rule fixed through the dev set

NICE 1.6.15 ("do not routinely offer a RAS antagonist if the **pretreatment** potassium is > 5.0")
had been written without the "pretreatment" condition. For patients already on an ACE inhibitor it
created a false conflict with KDIGO PP3.6.3. The dev set exposed it (case DEV_10). The rule now
requires `on_rasi = false`. That removed one false conflict pair (525 → 524).

## Limitations

- **One rater, and that rater is an LLM** that had also reviewed the rules before: this is not an
  independent verification. A human rating of the same sample, with inter-rater agreement, would
  make the figure stronger.
- **Small sample** (30 recommendations, 45 rules): the confidence intervals are wide, about ±10–15
  percentage points.
- **Only rules for sampled recommendations were checked.** Errors elsewhere in the graph are only
  estimated, not found.
- **Only "missing rule" within a recommendation was judged.** Whether whole recommendations are
  missing from the graph (ingestion coverage) was not part of this check.

## Suggested thesis text

> Extraction accuracy was assessed on a stratified random sample of 30 of the 420 recommendations
> (45 rules). Each rule was compared with the guideline text by an LLM rater (Claude), which had also
> been used to review the extracted rules, so the check is not independent. 84% of rules (95% CI
> 71–92%) were fully correct and 98% (88–100%) correct or with a minor deviation. One rule (2%) was
> wrong. 80% of recommendations (63–91%) had all rules correct, and no recommendation missed a rule.
> The errors found were corrected before the final evaluation. The accuracy reported is the
> pre-correction estimate.
