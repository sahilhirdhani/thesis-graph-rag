Judge: **gemini-4-hydrogen** (external, blind to the system).

# Results on `benchmark2`

## Answers (all systems)

Judge per case = main measure: one score per benchmark question (B4: mean over the case's own branches, or its 'I don't know' run; simulated-answer runs are reported separately). Judge per run = mean over all runs.

| System | Cases | Judge per case (0–2) | Per case = 2 | Needs clarification | No clarification | Runs | Judge per run | Citation recall | Both sides named | Abstain correct |
|---|---|---|---|---|---|---|---|---|---|---|
| B1 LLM only | 48 | **0.58** | 0.06 | 0.63 | 0.52 | 48 | 0.58 | 0.00 | 0.50 | 0.67 |
| B2 RAG | 48 | **0.83** | 0.23 | 0.67 | 1.05 | 48 | 0.83 | 0.75 | 0.25 | 0.44 |
| B3 KG, no clarification | 48 | **1.08** | 0.29 | 1.00 | 1.19 | 48 | 1.08 | 0.79 | 0.75 | 0.85 |
| B4 KG + clarification | 48 | **1.11** | 0.19 | 1.09 | 1.14 | 119 | 0.99 | 0.74 | 0.86 | 0.91 |

## Clarification (B4)

| Asked when needed | Unnecessary asks | Factor recall | Factor precision | Question similarity | Questions per run |
|---|---|---|---|---|---|
| 0.63 | 0.43 | 0.28 | 0.28 | 0.68 | 0.92 |

B4 judge on the case's own branches: 1.09; on simulated answers to its first question incl. 'I don't know' (53 runs): 0.77.

## Patient-specific answers (cases that need clarification)

Specific = the answer gives one recommendation for this patient instead of leaving it open ("if X … otherwise …"); marked by the external judge. Specific and correct = specific AND judge score 2. Per case (B4: mean over the case's own branches). A system that cannot ask can only be specific by guessing, so this measures what clarification adds, not accuracy (see the judge columns for that).

| System | Specific | Specific and correct |
|---|---|---|
| B1 LLM only | 0.56 | 0.00 |
| B2 RAG | 0.26 | 0.04 |
| B3 KG, no clarification | 0.33 | 0.00 |
| B4 KG + clarification | 0.67 | 0.28 |

## By category (judge per case / citation recall)

| System | abstain_insufficient_evidence | discrepancy_clarification | multihop_graphrag | standard_rag |
|---|---|---|---|---|
| B1 LLM only | 2.00 / – | 0.63 / 0.00 | 0.40 / 0.00 | 0.50 / 0.00 |
| B2 RAG | 2.00 / – | 0.67 / 0.69 | 0.50 / 0.67 | 1.50 / 1.00 |
| B3 KG, no clarification | 2.00 / – | 1.00 / 0.75 | 0.80 / 0.67 | 1.50 / 1.00 |
| B4 KG + clarification | 2.00 / – | 1.09 / 0.81 | 0.70 / 0.63 | 1.50 / 1.00 |

## Example dialogues (B4)

**CONF2_01 — Calcineurin inhibitor, lithium or long-term NSAID**  
Q: An adult with CKD G2 is starting a new long-term medicine. Does kidney function need closer monitoring because of it?
> System: Does the patient have diabetes, and if so which type; has the patient had an episode of acute kidney injury; and what is the patient's urine albumin-to-creatinine ratio (ACR)?  
> User: Closer monitoring of kidney function is needed due to the use of a calcineurin inhibitor.

Answer: Closer monitoring of kidney function is needed due to the use of a calcineurin inhibitor, as per the NICE NG203 guideline [NICE NG203 1.1.20, p.13]. This guideline recommends monitoring GFR at least annually in adults taking medicines that can adversely affect kidney function, such as calcineurin inhibitors. According to the ADA 2025 [ADA 2025 11.1b, p.1] and KDIGO 2024 [KDIGO 2024 PP2.1.1, p.40] guidelines, monitoring eGFR and ACR should be done 1–4 times per year depending on CKD stage, but the use of a calcineurin inhibitor necessitates more frequent monitoring as per the NICE guideline.

**CONF2_01 — Medicine without nephrotoxicity or a narrow therapeutic window**  
Q: An adult with CKD G2 is starting a new long-term medicine. Does kidney function need closer monitoring because of it?
> System: Does the patient have diabetes, and if so which type; has the patient had an episode of acute kidney injury; and what is the patient's urine albumin-to-creatinine ratio (ACR)?  
> User: The medicine does not have nephrotoxicity or a narrow therapeutic window.

Answer: The patient with CKD G2 should have their kidney function monitored according to the recommendations from the American Diabetes Association (ADA) and the Kidney Disease: Improving Global Outcomes (KDIGO) guidelines. Specifically, monitoring eGFR and ACR (UACR and eGFR 1–4 times per year depending on CKD stage (Fig. 11.1)) [ADA 2025 11.1b] and monitoring eGFR and ACR (assess albuminuria and GFR at least annually) [KDIGO 2024 PP2.1.1] are both applicable. If the patient has type 1 diabetes and the duration is ≥5 years, additional monitoring of eGFR and ACR should be considered [ADA 2025 11.1a].

**CONF2_03 — International / KDIGO**  
Q: A 10-year-old with CKD has hypertension. What blood pressure target should be used?
> System: Is the patient managed under UK (NICE/UKKA), US (ADA), or international (KDIGO) practice? Is the patient frail? Does the patient have very limited life expectancy?  
> User: The blood pressure target is based on international/KDIGO guidelines.
> System: Does the patient have symptomatic hypotension?  
> User: As I said: The blood pressure target is based on international/KDIGO guidelines. Nothing else is known.

Answer: Based on the KDIGO 2024 guidelines, the blood pressure target for a 10-year-old with CKD should be based on ambulatory blood pressure monitoring (ABPM). Specifically, the target is to achieve a 24-hour mean arterial pressure (MAP) by ABPM that is at or below the 50th percentile for age, sex, and height (2C). If ABPM is not available, it is reasonable to target a manual auscultatory office systolic blood pressure (SBP) of 50th to 75th percentile for age, sex, and height, unless achieving this target is limited by signs or symptoms of hypotension. If ABPM is available, this should be the preferred method for monitoring blood pressure.


## Judge agreement

Qwen judge vs gemini-4-hydrogen on 263 runs: exact agreement 0.50, Cohen's kappa 0.22; Qwen scored higher on 45% of runs.
