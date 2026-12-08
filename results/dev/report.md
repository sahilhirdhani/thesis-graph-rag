Judge: **gemini-4-hydrogen** (external, blind to the system).

# Results on `dev`

## Answers (all systems)

Judge per case = main measure: one score per benchmark question (B4: mean over the case's own branches, or its 'I don't know' run; simulated-answer runs are reported separately). Judge per run = mean over all runs.

| System | Cases | Judge per case (0–2) | Per case = 2 | Needs clarification | No clarification | Runs | Judge per run | Citation recall | Both sides named | Abstain correct |
|---|---|---|---|---|---|---|---|---|---|---|
| B1 LLM only | 13 | **0.61** | 0.15 | 0.60 | 0.62 | 13 | 0.61 | 0.00 | 0.20 | 0.61 |
| B2 RAG | 13 | **0.77** | 0.31 | 0.20 | 1.12 | 13 | 0.77 | 0.67 | 0.20 | 0.31 |
| B3 KG, no clarification | 13 | **1.46** | 0.54 | 1.20 | 1.62 | 13 | 1.46 | 0.94 | 0.40 | 1.00 |
| B4 KG + clarification | 13 | **1.50** | 0.54 | 1.70 | 1.38 | 23 | 1.48 | 0.94 | 0.30 | 0.96 |

## Clarification (B4)

| Asked when needed | Unnecessary asks | Factor recall | Factor precision | Question similarity | Questions per run |
|---|---|---|---|---|---|
| 1.00 | 0.25 | 1.00 | 0.73 | 0.82 | 1.04 |

B4 judge on the case's own branches: 1.64; on simulated answers to its first question incl. 'I don't know' (6 runs): 1.17.

## By category (judge per case / citation recall)

| System | abstain_insufficient_evidence | discrepancy_clarification | standard_rag |
|---|---|---|---|
| B1 LLM only | 2.00 / – | 0.67 / 0.00 | 0.00 / 0.00 |
| B2 RAG | 2.00 / – | 0.22 / 0.57 | 2.00 / 1.00 |
| B3 KG, no clarification | 2.00 / – | 1.22 / 0.93 | 2.00 / 1.00 |
| B4 KG + clarification | 2.00 / – | 1.28 / 0.94 | 2.00 / 1.00 |

## Example dialogues (B4)

**DEV_04 — If eGFR <30**  
Q: An adult with CKD has a serum bicarbonate of 19 mmol/L. Should oral sodium bicarbonate be started?
> System: What is the patient's current eGFR in mL/min/1.73m²?  
> User: Her eGFR is <30.

Answer: Based on the NICE NG203 guideline, oral sodium bicarbonate should be considered for this patient as her eGFR is <30 and her serum bicarbonate is 19 mmol/L, meeting the criteria for supplementation. However, the KDIGO 2024 guideline does not apply due to the patient's serum bicarbonate level being above 18 mmol/L. The NICE guideline is the only applicable recommendation in this case.

**DEV_04 — If eGFR ≥30**  
Q: An adult with CKD has a serum bicarbonate of 19 mmol/L. Should oral sodium bicarbonate be started?
> System: What is the patient's current eGFR in mL/min/1.73m²?  
> User: The patient's eGFR is 30 or greater.

Answer: The recommendation does not apply to this patient because their eGFR is 30 or greater, and the serum bicarbonate level is 19 mmol/L, which is above the threshold for starting oral sodium bicarbonate according to the guidelines. [NICE NG203 1.12.8] [KDIGO 2024 PP3.10.1]

**DEV_05 — If diabetes**  
Q: A patient with CKD has an ACR of 40 mg/mmol. Should an ARB be offered?
> System: Does the patient have diabetes, and if so which type (options: none, T1, T2)? Does the patient have hypertension? What is the patient's current eGFR (in mL/min/1.73m²)?  
> User: The patient has diabetes.

Answer: [NICE NG203 1.6.7] recommends starting or offering an ARB or ACE inhibitor for adults with CKD and diabetes if the ACR is 3 mg/mmol or more, which applies to this patient. [KDIGO 2024 R3.6.3] also supports starting an ACE inhibitor or ARB for people with CKD and moderately-to-severely increased albuminuria (G1–G4, A2 and A3) with diabetes, provided the patient's CKD stage is G1, G2, G3a, or G3b. However, the exact CKD stage is unknown for this patient, so the recommendation applies only if the patient has a G1, G2, G3a, or G3b stage. [ADA 2025 11.4c] does not apply because the patient's ACR is higher than the threshold for primary prevention. The patient's eGFR is not stated, so the recommendation from [NICE NG203 1.6.7] applies if the eGFR is <15 mL/min/1.73m², and from [NICE NG203 1.6.7] and [KDIGO 2024 R3.6.3] if the eGFR is 15–30 mL/min/1.73m² or ≥30 mL/min/1.73m².


## Judge agreement

Qwen judge vs gemini-4-hydrogen on 62 runs: exact agreement 0.53, Cohen's kappa 0.25; Qwen scored higher on 42% of runs.
