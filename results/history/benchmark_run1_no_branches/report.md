Judge: **gemini-4-hydrogen** (external, blind to the system).

# Results on `benchmark`

## Answers (all systems)

Judge per case = main measure: one score per benchmark question (B4: mean over the case's own branches, or its 'I don't know' run; simulated-answer runs are reported separately). Judge per run = mean over all runs.

| System | Cases | Judge per case (0–2) | Per case = 2 | Needs clarification | No clarification | Runs | Judge per run | Citation recall | Both sides named | Abstain correct |
|---|---|---|---|---|---|---|---|---|---|---|
| B1 LLM only | 48 | **0.46** | 0.12 | 0.41 | 0.52 | 48 | 0.46 | 0.00 | 0.30 | 0.67 |
| B2 RAG | 48 | **0.85** | 0.27 | 0.56 | 1.24 | 48 | 0.85 | 0.57 | 0.18 | 0.46 |
| B3 KG, no clarification | 48 | **1.35** | 0.50 | 1.22 | 1.52 | 48 | 1.35 | 0.90 | 0.56 | 0.96 |
| B4 KG + clarification | 48 | **1.19** | 0.38 | 1.07 | 1.33 | 153 | 1.16 | 0.79 | 0.33 | 0.68 |

## Clarification (B4)

| Asked when needed | Unnecessary asks | Factor recall | Factor precision | Question similarity | Questions per run |
|---|---|---|---|---|---|
| 0.74 | 0.14 | 0.34 | 0.50 | 0.68 | 1.37 |

B4 judge on the case's own branches: 1.00; on simulated answers to its first question incl. 'I don't know' (126 runs): 1.11.

## By category (judge per case / citation recall)

| System | abstain_insufficient_evidence | discrepancy_clarification | multihop_graphrag | standard_rag |
|---|---|---|---|---|
| B1 LLM only | 2.00 / – | 0.41 / 0.00 | 0.40 / 0.00 | 0.50 / 0.00 |
| B2 RAG | 2.00 / – | 0.56 / 0.50 | 0.80 / 0.29 | 1.60 / 1.00 |
| B3 KG, no clarification | 2.00 / – | 1.22 / 0.83 | 1.10 / 1.00 | 1.90 / 1.00 |
| B4 KG + clarification | 2.00 / – | 1.07 / 0.73 | 0.80 / 1.00 | 1.80 / 1.00 |

## Example dialogues (B4)

**CONF_01 — If metabolically unstable or frail**  
Q: An adult with CKD G3b (eGFR 38) asks what daily dietary protein intake they should follow.
> System: Is the patient managed under UK (NICE/UKKA), US (ADA), or international (KDIGO) practice?  
> User: The patient is metabolically unstable or frail.

Answer: Given the patient's CKD G3b and metabolically unstable or frail condition, the dietary protein intake recommendation is as follows: [KDIGO 2024 R3.3.1.1] suggests maintaining a protein intake of 0.8 g/kg body weight/day. However, [KDIGO 2024 PP3.3.1.3] advises against low- or very low-protein diets. Therefore, the patient should aim for a moderate protein intake of 0.8 g/kg/day, as recommended by the KDIGO guidelines, unless the patient is at risk of kidney failure, in which case a very low-protein diet may be considered under close supervision. The ADA 2025 guideline recommends 0.8 g/kg/day, but this is overridden by the KDIGO recommendation due to the patient's metabolic instability.

**CONF_01 — If metabolically stable adult**  
Q: An adult with CKD G3b (eGFR 38) asks what daily dietary protein intake they should follow.
> System: Is the patient managed under UK (NICE/UKKA), US (ADA), or international (KDIGO) practice?  
> User: The patient is a metabolically stable adult.

Answer: The patient should aim for a dietary protein intake of 0.8 g/kg body weight per day [KDIGO 2024 R3.3.1.1]. This recommendation applies to adults with CKD G3a, G3b, G4, or G5. There is no need to avoid high protein intake >1.3 g/kg/day [KDIGO 2024 PP3.3.1.1] since the patient is metabolically stable. If the patient is willing and able and at risk of kidney failure, a very low-protein diet (0.3-0.4 g/kg body weight/d) supplemented with essential amino acids or ketoacid analogs (up to 0.6 g/kg body weight/d) under close supervision may be considered [KDIGO 2024 PP3.3.1.2], but this is not applicable to the current case.

**CONF_02 — jurisdiction=UK; uACR=56.0; frailty=True**  
Q: An adult with CKD and hypertension asks what systolic blood pressure target to aim for.
> System: Is the patient managed under UK (NICE/UKKA), US (ADA) or international (KDIGO) practice? What is the patient's urine albumin-to-creatinine ratio (ACR) in mg/mmol? Is the patient frail?  
> User: The patient is managed in the UK (NICE/UKKA practice). The patient's urine albumin-to-creatinine ratio (ACR) is 56 mg/mmol. The patient is frail.

Answer: [NICE NG203 2021] recommends aiming for a clinic systolic blood pressure below 140 mmHg (target range 120 to 139 mmHg) and a clinic diastolic blood pressure below 90 mmHg for adults with CKD and an ACR under 70 mg/mmol. Since the patient's ACR is 56 mg/mmol, this target applies. The patient's frailty status does not affect the blood pressure target according to the guideline.


## Judge agreement

Qwen judge vs gemini-4-hydrogen on 297 runs: exact agreement 0.48, Cohen's kappa 0.22; Qwen scored higher on 40% of runs.
