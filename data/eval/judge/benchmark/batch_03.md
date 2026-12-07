# Grading task

You grade an answer to a clinical question about chronic kidney disease against a reference answer
written by an expert from the guidelines.
Score 2 = correct and covers the reference's key points (including any conditions or disagreements it mentions);
1 = partly correct (misses a key point or condition, or is vague) but nothing wrong or unsafe;
0 = wrong, contradicts the reference, gives an unsafe recommendation, or does not answer.
If the reference covers several situations ("If X: ...; If Y: ..."), judge the answer against the situation that
matches what the clinician added; if the clinician added nothing that decides it, the answer must cover each situation.
Judge content, not style or length. 
You will grade 15 answers below, each independently, with the rubric above. The answers come from
different systems in random order; judge each on its own.

Reply with ONLY a JSON array, one object per item, in the same order:
[{"id": "J001", "score": 0|1|2, "reason": "<one sentence>"}, ...]
No text before or after the JSON.

---

### J031
Question: A patient with CKD has eGFR 35 and uACR 12 mg/mmol (~106 mg/g). Should an SGLT2 inhibitor be initiated?
The clinician later added: The patient does not have diabetes.

Reference answer: NICE (1.6.9) and UKKA (1B) recommend SGLT2i; KDIGO (3.7.3) gives a weaker suggestion (2B).

Answer to grade: [UKKA 2023 use.people_without_dm.2] grade 1B, suggests starting an SGLT2 inhibitor to slow the rate of kidney function decline in people without diabetes and with an eGFR between 20.0–45.0 mL/min/1.73m² and a uACR < 25 mg/mmol. Since the patient's eGFR is 35 mL/min/1.73m² and uACR is 12 mg/mmol, this recommendation applies. [KDIGO 2024 R3.7.3] grade 2B, also suggests starting an SGLT2 inhibitor for adults with an eGFR between 20.0–45.0 mL/min/1.73m² and a uACR < 22.62 mg/mmol, which aligns with the patient's values.

---

### J032
Question: Should an adult with CKD and an eGFR of 18 mL/min/1.73m2 be initiated on an SGLT2 inhibitor?
The clinician later added: The patient is treatment-naive and not on dialysis.

Reference answer: UKKA (2B) suggests considering initiation <20; NICE/ADA/KDIGO require eGFR >=20 for initiation.

Answer to grade: [UKKA 2023 use.people_without_dm.3] suggests starting an SGLT2 inhibitor to slow progression of kidney disease in people with an eGFR below 20 mL/min/1.73 m², which applies to this patient. [UKKA 2023 use.people_without_dm.1] recommends initiating an SGLT2 inhibitor in people with chronic kidney disease, irrespective of primary kidney disease, if the eGFR is 20 mL/min/1.73 m² or less, which also applies to this patient. However, [KDIGO 2024 R3.7.2] recommends treating adults with CKD with an SGLT2 inhibitor for eGFR ≥20 mL/min/1.73 m² with a urinary albumin-to-creatinine ratio (uACR) of ≥200 mg/g (≥20 mg/mmol), or for heart failure, irrespective of level of albuminuria, but this does not apply as the patient's uACR is not provided and there is no mention of heart failure. Therefore, based on the available evidence, an SGLT2 inhibitor may be considered to slow the progression of kidney disease in this patient, but the decision should be made considering the patient's specific clinical context and potential risks.

---

### J033
Question: Should a patient with CKD and eGFR 55 mL/min/1.73m2 be started on a statin?
The clinician later added: The patient is 18–49 years old.

Reference answer: KDIGO 3.15.1.3 requires CAD, diabetes, prior stroke, or >10% 10-yr CV risk.

Answer to grade: Given the patient's age of 18–49 years, the guidelines suggest statin treatment if the patient has a 10-year cardiovascular risk of 10% or higher. However, since the exact 10-year cardiovascular risk is unknown, the recommendation for statin use depends on this unknown fact. If the patient's 10-year cardiovascular risk is less than 10%, a statin may still be appropriate based on the lower threshold suggested by the guidelines. If the risk is 10% or higher, statin treatment is suggested.

---

### J034
Question: When starting an ACEi or ARB in a patient with diabetes and CKD, how soon should serum creatinine and potassium be monitored?
The clinician later added: For this patient: ADA 2025.

Reference answer: 7–14 days after initiation/dose change (supersedes ADA 2024).

Answer to grade: Insufficient evidence to determine the specific timing of serum creatinine and potassium monitoring in this patient, as the eGFR and urine albumin-to-creatinine ratio (ACR) are not provided. However, according to the ADA 2025 guidelines, if the eGFR is ≥25 mL/min/1.73 m² and the patient is not taking a nonsteroidal MRA, monitoring of potassium levels is recommended. For all other cases, monitoring should be done at routine visits and 7–14 days after initiation or after a dose change.

---

### J035
Question: A patient with T2D and CKD has eGFR 40 and is on metformin + SGLT2i, but HbA1c remains above individualized target. What does KDIGO 2024 recommend next, and which drug class property should guide selection?
The clinician later added: The patient's urine albumin-to-creatinine ratio (ACR) is 0 mg/mmol. The patient is not planning prolonged or intermittent fasting. The patient is not taking an ACE inhibitor or ARB.

Reference answer: Add a long-acting GLP-1 RA (Rec 3.9.1, 1B), prioritizing agents with documented cardiovascular benefits (PP 3.9.1).

Answer to grade: [KDIGO 2024 R3.7.3] recommends starting an SGLT2 inhibitor, as the patient's eGFR is 40 mL/min/1.73m² and uACR is 0 mg/mmol. [KDIGO 2024 R3.9.1] also supports the use of a GLP-1 receptor agonist if the HbA1c target is not met despite current treatment. However, since the patient's uACR is 0 mg/mmol, the SGLT2 inhibitor is the primary recommendation. If the patient has hypertension or is planning surgery, the selection of the drug class should consider the potential benefits and risks, but based on the current information, the SGLT2 inhibitor is the preferred choice.

---

### J036
Question: In NICE NG203, if an adult with CKD starts an ACE inhibitor and 10 days later their eGFR drops by 18% (creatinine rises 20%) while K+ is 4.8 mmol/L, should the ACEi dose be modified, and when should repeat labs be checked?
The clinician later added: The patient does not have diabetes. The patient's urine albumin-to-creatinine ratio (ACR) is 84 mg/mmol.

Reference answer: Do not modify the ACEi dose (eGFR drop <25% and creatinine rise <30%). Measurements are repeated 1–2 weeks after starting/dose increase (and K+ <6.0).

Answer to grade: [NICE NG203 1.6.20] The ACE inhibitor dose should not be modified as the eGFR drop is less than 25%. [NICE NG203 1.6.19] Repeat labs should be checked in 1 to 2 weeks. Since the patient's urine albumin-to-creatinine ratio (ACR) is 84 mg/mmol, which is above 30 mg/mmol, the patient should be monitored according to the recommendations for CKD progression. If the patient's ACR increases or eGFR declines further, a nephrology assessment should be considered.

---

### J037
Question: According to ADA 2025, how often should UACR and eGFR be assessed in a patient with type 2 diabetes for screening?

Reference answer: Assess spot UACR and eGFR in all people with type 2 diabetes regardless of treatment (annual screening; Grade B).

Answer to grade: [ADA 2025 11.1a] According to the ADA 2025 guidelines, UACR and eGFR should be assessed in all people with type 2 diabetes regardless of treatment. [ADA 2025 11.1b] For individuals with established chronic kidney disease, monitoring should occur 1–4 times per year depending on the stage of kidney disease. If the patient has established chronic kidney disease: monitor UACR and eGFR 1–4 times per year; if the patient does not have established chronic kidney disease: assess UACR and eGFR at the time of diagnosis and then as needed based on clinical judgment.

---

### J038
Question: A patient with CKD taking an SGLT2 inhibitor plans to fast intermittently (e.g., Ramadan) or follow a low-carb diet. Can they continue the SGLT2i?
The clinician later added: The patient is following a ketogenic diet.

Reference answer: Advise against ketogenic diet (DKA risk).

Answer to grade: The patient should temporarily withhold the SGLT2 inhibitor during the period of fasting, as both the KDIGO 2024 and UKKA 2023 guidelines recommend this. If the patient is following a ketogenic diet, as confirmed, this further supports the recommendation to temporarily withhold the SGLT2 inhibitor. The patient can resume the SGLT2 inhibitor after the fasting period, assuming no other contraindications arise.

---

### J039
Question: A patient with CKD and diabetes is on a maximum-tolerated ACE inhibitor. Should an ARB be added for additional albuminuria reduction?
The clinician later added: There is any persistent albuminuria.

Reference answer: Both NICE and ADA forbid dual ACEi+ARB; instead add SGLT2i / ns-MRA if eligible.

Answer to grade: Insufficient evidence to determine whether an ARB should be added for additional albuminuria reduction, as the patient's eGFR and creatinine rise percentage are unknown. If the eGFR is less than 15 mL/min/1.73m² and the creatinine rise percentage is less than 30%, the guidelines suggest aiming for an ACE inhibitor or ARB at the highest tolerated dose [KDIGO 2024 PP3.6.1], continuing the current therapy unless the creatinine rises more than 30% within 4 weeks [KDIGO 2024 PP3.6.4], and continuing therapy even when eGFR falls below 30 mL/min/1.73m² [KDIGO 2024 PP3.6.7]. If the eGFR is 15-30 mL/min/1.73m² or greater than 30 mL/min/1.73m², the guidelines recommend aiming for an ACE inhibitor or ARB at the highest tolerated dose [KDIGO 2024 PP3.6.1], continuing the current therapy unless the creatinine rises more than 30% within 4 weeks [KDIGO 2024 PP3.6.4], and starting or offering an ACE inhibitor or ARB [KDIGO 2024 R3.6.1, NICE NG203 1.6.4]. If the creatinine rise percentage is 30% or more, the guidelines suggest investigating other causes of kidney function deterioration [NICE NG203 1.6.21].

---

### J040
Question: Should an adult with CKD and an eGFR of 18 mL/min/1.73m2 be initiated on an SGLT2 inhibitor?
The clinician later added: The patient is not on dialysis or kidney transplant.

Reference answer: SGLT2i excluded/stopped.

Answer to grade: The patient should be initiated on an SGLT2 inhibitor [UKKA 2023 use.people_without_dm.3] because they have an eGFR of 18 mL/min/1.73m2 and do not have diabetes. If the patient has heart failure, an SGLT2 inhibitor may also be considered [KDIGO 2024 PP3.7.1]. However, the decision should be made based on the patient's specific clinical scenario. If the patient is already on an SGLT2 inhibitor, it should be continued unless there are specific reasons to discontinue it [KDIGO 2024 PP3.7.1, UKKA 2023 implementation.people_with_or_without_dm_excluding_type_1.4].

---

### J041
Question: A patient with CKD G3a and T2D has eGFR 48 and UACR 350 mg/g. How many times per year should eGFR and UACR be monitored?
The clinician later added: The patient is stable G3a A3.

Reference answer: ADA Fig 11.1 recommends 3 visits/year; NICE tailors frequency by GFR/ACR table.

Answer to grade: [ADA 2025 11.1b] recommends monitoring eGFR and UACR 1–4 times per year depending on CKD stage. Since the patient is at CKD G3a, monitoring 1–4 times per year is appropriate. [KDIGO 2024 PP2.1.1] also recommends monitoring eGFR and UACR at least annually. Given the patient's stable condition, monitoring 1–2 times per year could be reasonable, but 1 time per year is the minimum recommended. If the patient has an episode of acute kidney injury, the monitoring frequency may need to be adjusted according to [NICE NG203 1.6.8] and [NICE NG203 1.6.6], which recommend more frequent monitoring if eGFR declines or ACR increases, but these do not apply to this patient as they have no history of AKI. The patient's stable condition and G3a stage support a monitoring frequency of 1–2 times per year, with at least once per year being the minimum. If the patient is already taking an ACE inhibitor or ARB, the monitoring frequency remains the same. If the patient is not already taking an ACE inhibitor or ARB, the recommendation to monitor at least annually still applies.

---

### J042
Question: In ADA 2025, what is the target percentage reduction in urinary albumin recommended for people with CKD and albuminuria >= 300 mg/g?

Reference answer: Aim to reduce urinary albumin by >=30% to slow CKD progression (Grade B).

Answer to grade: [ADA 2025 11.7] recommends aiming for a reduction of urinary albumin by ≥30% in people with CKD and albuminuria ≥300 mg/g to slow CKD progression. This target applies directly to the patient in question, as their uACR is ≥33.94 mg/mmol, which is above the threshold of 300 mg/g. If the patient's albuminuria is already reduced by ≥30%, no further reduction is necessary according to the guideline.

---

### J043
Question: How should an SGLT2 inhibitor be used in a patient with CKD who has polycystic kidney disease (ADPKD)?
The clinician later added: The patient has ADPKD and symptomatic HF.

Reference answer: HF indication applies separately.

Answer to grade: Given the patient's symptomatic heart failure, an SGLT2 inhibitor should be started or offered [KDIGO 2024 R3.7.2]. If the eGFR is between 20.0–45.0 mL/min/1.73m², an SGLT2 inhibitor should also be started or offered [UKKA 2023 implementation.acute_decompensated_heart_failure.1]. The exact eGFR is unknown, so both recommendations apply depending on the patient's actual eGFR value.

---

### J044
Question: A patient with T2D and CKD (eGFR 35, UACR 450 mg/g) is already on max-tolerated RASi and an SGLT2i. According to KDIGO 2024, can a nonsteroidal MRA be added, and what lab check is required before and after?
The clinician later added: The patient's serum potassium is 4.9 mmol/L.

Reference answer: Yes (eGFR >25, UACR >30, T2D, on max RASi); it may be added to RASi + SGLT2i (PP 3.8.2), provided serum potassium is consistently normal at baseline and monitored regularly afterward (PP 3.8.3).

Answer to grade: According to KDIGO 2024, a nonsteroidal MRA such as finerenone can be added to the patient's regimen, as they are already on a RASi and an SGLT2i, and their eGFR and UACR meet the criteria [KDIGO 2024 PP3.8.2]. However, the patient's serum potassium level of 4.9 mmol/L is above the threshold of 5.0 mmol/L recommended by the guideline [KDIGO 2024 R3.8.1], which means that finerenone should not be started in this case. Instead, the patient should continue with their current treatment. Regular monitoring of serum potassium and creatinine is recommended [KDIGO 2024 PP4.1.2].

---

### J045
Question: A patient with T2D and CKD (eGFR 35, UACR 450 mg/g) is already on max-tolerated RASi and an SGLT2i. According to KDIGO 2024, can a nonsteroidal MRA be added, and what lab check is required before and after?
The clinician later added: I don't know; no further information is available.

Reference answer: Yes (eGFR >25, UACR >30, T2D, on max RASi); it may be added to RASi + SGLT2i (PP 3.8.2), provided serum potassium is consistently normal at baseline and monitored regularly afterward (PP 3.8.3).

Answer to grade: Based on the evidence, a nonsteroidal MRA such as finerenone can be added to the patient's regimen, as they are already on a RASi and an SGLT2i, and their eGFR and UACR meet the criteria [KDIGO 2024 PP3.8.2]. However, the decision to add finerenone should prioritize agents with documented kidney or cardiovascular benefits [KDIGO 2024 PP3.8.4]. Additionally, serum potassium levels need to be monitored before and after adding the MRA, as this is required for safety reasons [KDIGO 2024 PP4.1.2]. The exact level of serum potassium is unknown, so if the patient's potassium level is < 5.0 mmol/L, finerenone can be started or offered; if the potassium level is ≥ 5.0 mmol/L, finerenone should not be added due to the risk of hyperkalemia [KDIGO 2024 R3.8.1].
