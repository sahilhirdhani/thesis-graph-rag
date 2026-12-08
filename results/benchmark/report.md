Judge: **gemini-4-hydrogen** (external, blind to the system).

# Results on `benchmark`

## Answers (all systems)

Judge per case = main measure: one score per benchmark question (B4: mean over the case's own branches, or its 'I don't know' run; simulated-answer runs are reported separately). Judge per run = mean over all runs.

| System | Cases | Judge per case (0–2) | Per case = 2 | Needs clarification | No clarification | Runs | Judge per run | Citation recall | Both sides named | Abstain correct |
|---|---|---|---|---|---|---|---|---|---|---|
| B1 LLM only | 48 | **0.38** | 0.10 | 0.22 | 0.57 | 48 | 0.38 | 0.00 | 0.30 | 0.67 |
| B2 RAG | 48 | **0.83** | 0.27 | 0.48 | 1.29 | 48 | 0.83 | 0.57 | 0.18 | 0.46 |
| B3 KG, no clarification | 48 | **1.19** | 0.40 | 1.07 | 1.33 | 48 | 1.19 | 0.90 | 0.56 | 0.96 |
| B4 KG + clarification | 47 | **1.31** | 0.43 | 1.28 | 1.35 | 85 | 1.31 | 0.87 | 0.34 | 0.81 |

## Clarification (B4)

| Asked when needed | Unnecessary asks | Factor recall | Factor precision | Question similarity | Questions per run |
|---|---|---|---|---|---|
| 0.74 | 0.15 | 0.34 | 0.50 | 0.68 | 1.07 |

B4 judge on the case's own branches: 1.26; on simulated answers to its first question incl. 'I don't know' (18 runs): 1.33.

## Patient-specific answers (cases that need clarification)

Specific = the answer gives one recommendation for this patient instead of leaving it open ("if X … otherwise …"); marked by the external judge. Specific and correct = specific AND judge score 2. Per case (B4: mean over the case's own branches). A system that cannot ask can only be specific by guessing, so this measures what clarification adds, not accuracy (see the judge columns for that).

| System | Specific | Specific and correct |
|---|---|---|
| B1 LLM only | 0.33 | 0.00 |
| B2 RAG | 0.22 | 0.07 |
| B3 KG, no clarification | 0.48 | 0.18 |
| B4 KG + clarification | 0.72 | 0.47 |

## By category (judge per case / citation recall)

| System | abstain_insufficient_evidence | discrepancy_clarification | multihop_graphrag | standard_rag |
|---|---|---|---|---|
| B1 LLM only | 2.00 / – | 0.22 / 0.00 | 0.50 / 0.00 | 0.50 / 0.00 |
| B2 RAG | 2.00 / – | 0.48 / 0.50 | 0.80 / 0.29 | 1.70 / 1.00 |
| B3 KG, no clarification | 2.00 / – | 1.07 / 0.83 | 0.80 / 1.00 | 1.80 / 1.00 |
| B4 KG + clarification | 2.00 / – | 1.28 / 0.79 | 0.80 / 1.00 | 1.89 / 1.00 |

## Example dialogues (B4)

**CONF_01 — If metabolically unstable or frail**  
Q: An adult with CKD G3b (eGFR 38) asks what daily dietary protein intake they should follow.
> System: Is the patient managed under UK (NICE/UKKA), US (ADA), or international (KDIGO) practice?  
> User: The patient is metabolically unstable or frail.

Answer: Given the patient's metabolic instability, dietary protein intake should be avoided or not used, as per the KDIGO 2024 guideline [KDIGO 2024 PP3.3.1.3]. For the general recommendation, the KDIGO 2024 guideline suggests maintaining a protein intake of 0.8 g/kg body weight/day [KDIGO 2024 R3.3.1.1]. However, the ADA 2025 guideline recommends the same protein intake as for the general population, which is 0.8 g/kg/day [ADA 2025 11.8]. Since the patient is metabolically unstable, the ADA recommendation does not apply, and the patient should follow the KDIGO guideline to avoid low- or very low-protein diets. If the patient is managed under UK practice, NICE NG203 does not offer low-protein diets to adults with CKD [NICE NG203 1.4.9]. For international practice, the KDIGO guidelines recommend maintaining a protein intake of 0.8 g/kg body weight/day, avoiding high protein intake, and not using low- or very low-protein diets [KDIGO 2024 R3.3.1.1, KDIGO 2024 PP3.3.1.3].

**CONF_01 — If metabolically stable adult**  
Q: An adult with CKD G3b (eGFR 38) asks what daily dietary protein intake they should follow.
> System: Is the patient managed under UK (NICE/UKKA), US (ADA), or international (KDIGO) practice?  
> User: The patient is a metabolically stable adult.

Answer: According to the KDIGO 2024 guidelines, the patient should aim for a protein intake of 0.8 g/kg body weight per day. [KDIGO 2024 R3.3.1.1] This recommendation applies to adults with CKD G3a, G3b, G4, or G5. The patient should avoid high protein intake (>1.3 g/kg/day) to prevent potential progression of CKD. [KDIGO 2024 PP3.3.1.1] If the patient is willing and able and at risk of kidney failure, a very low-protein diet (0.3-0.4 g/kg body weight/d) supplemented with essential amino acids or ketoacid analogs (up to 0.6 g/kg body weight/d) may be considered under close supervision. [KDIGO 2024 PP3.3.1.2]

**CONF_02 — ACR < 70, no frailty**  
Q: An adult with CKD and hypertension asks what systolic blood pressure target to aim for.
> System: Is the patient managed under UK (NICE/UKKA), US (ADA) or international (KDIGO) practice? What is the patient's urine albumin-to-creatinine ratio (ACR) in mg/mmol? Is the patient frail?  
> User: The patient's ACR is less than 70 and there is no frailty.
> System: Does the patient have very limited life expectancy? Does the patient have symptomatic (e.g. postural) hypotension?  
> User: As I said: The patient's ACR is less than 70 and there is no frailty. Nothing else is known.

Answer: Given the patient's ACR < 70 mg/mmol and no frailty, the ADA 2025 guideline recommends aiming for a blood pressure target of <130/80 mmHg to reduce the risk or slow the progression of CKD and reduce cardiovascular risk. However, the NICE NG203 guideline suggests a target of clinic SBP < 140 (120-139) mmHg. The KDIGO 2024 guideline also recommends a target of SBP < 120 mmHg when tolerated. Since the patient's ACR is < 70 mg/mmol, the ADA 2025 and NICE NG203 guidelines apply, with the ADA 2025 guideline taking precedence due to its higher level of evidence. If the patient is managed under UK, US, or international practice, the target should be <130/80 mmHg as per the ADA 2025 guideline.


## Judge agreement

Qwen judge vs gemini-4-hydrogen on 229 runs: exact agreement 0.48, Cohen's kappa 0.24; Qwen scored higher on 42% of runs.
