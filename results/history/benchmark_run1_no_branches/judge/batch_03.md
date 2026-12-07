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
Question: According to KDIGO 2024, when should an adult with CKD and proteinuria avoid a low-protein diet, and what high-protein threshold should be avoided?

Reference answer: Avoid low/very low-protein diets in metabolically unstable people (and consider higher targets in older adults with frailty/sarcopenia); avoid high protein intake >1.3 g/kg/day.

Answer to grade: According to KDIGO 2024, an adult with CKD and proteinuria should avoid a low-protein diet, as the guideline states to avoid high protein intake >1.3 g/kg/day in adults at risk of progression [KDIGO 2024 PP3.3.1.1]. The guideline also suggests maintaining a protein intake of 0.8 g/kg body weight/day in adults with CKD G3–G5, but this applies only if the patient's CKD stage is G3a, G3b, G4, or G5 [KDIGO 2024 R3.3.1.1]. If the patient is metabolically unstable, a low- or very low-protein diet should be avoided [KDIGO 2024 PP3.3.1.3]. The guideline does not specify a high-protein threshold beyond 1.3 g/kg/day, but it suggests considering a very low-protein diet (0.3-0.4 g/kg body weight/d) supplemented with essential amino acids or ketoacid analogs under close supervision if the patient is willing and able and at risk of kidney failure [KDIGO 2024 PP3.3.1.2].

---

### J032
Question: A patient with CKD and T2D is starting an SGLT2 inhibitor. Should their other diabetes medications be reduced?
The clinician later added: The patient's current eGFR is 54 mL/min/1.73m². The patient's HbA1c is 46.4 mmol/mol. The patient is taking insulin.

Reference answer: On metformin/DPP4i/GLP-1 only: No dose adjustment needed (UKKA 1C). | On SU/insulin with HbA1c <58 & eGFR >45: Reduce SU by 50% or insulin by 20%.

Answer to grade: The patient's insulin dose should be reduced by 20% to avoid hypoglycaemia [UKKA 2023 implementation.hypoglycaemia.3]. If the patient is taking a sulfonylurea, their dose should be reduced by 50% [UKKA 2023 implementation.hypoglycaemia.2], but since this is unknown, if the patient is taking a sulfonylurea: their dose should be reduced by 50% to reduce the risk of hypoglycaemia [UKKA 2023 implementation.hypoglycaemia.1]. If the patient is taking a meglitinide, their dose should be reduced by 50% [UKKA 2023 implementation.hypoglycaemia.2], but since this is unknown, if the patient is taking a meglitinide: their dose should be reduced by 50% to reduce the risk of hypoglycaemia [UKKA 2023 implementation.hypoglycaemia.1].

---

### J033
Question: How should an SGLT2 inhibitor be used in a patient with CKD who has polycystic kidney disease (ADPKD)?
The clinician later added: The patient's current eGFR is 67.5 mL/min/1.73m². The patient has type 2 diabetes. The patient is admitted with acute decompensated heart failure.

Reference answer: ADPKD without HF: Excluded from UKKA 1A trial-based recommendation; evidence uncertainty in ADPKD. | ADPKD + symptomatic HF: HF indication applies separately.

Answer to grade: Based on the provided guidelines, an SGLT2 inhibitor should be started or offered to the patient with type 2 diabetes and chronic kidney disease (CKD) due to an eGFR of 67.5 mL/min/1.73m². [KDIGO 2024 R3.7.1] and [ADA 2025 11.5a] both recommend initiating SGLT2 inhibitors for patients with type 2 diabetes and CKD, provided the eGFR is ≥20 mL/min/1.73m². Additionally, the patient's admission with acute decompensated heart failure further supports the use of an SGLT2 inhibitor as recommended by [UKKA 2023 implementation.acute_decompensated_heart_failure.1]. However, the patient's eGFR is above the threshold for the UKKA 2023 guidelines that would apply depending on unknown facts, such as uACR, and the UKKA 2023 guidelines do not apply due to the patient's eGFR and primary kidney disease. Therefore, the recommendation to use an SGLT2 inhibitor is consistent across the guidelines applicable to this patient.

---

### J034
Question: A patient with CKD G4 (eGFR 22) has an eGFR estimated from serum creatinine alone. Should cystatin C be measured?

Reference answer: Extremes of muscle mass & clinical decision affected: KDIGO recommends eGFRcr-cys (1C); NICE advises caution with eGFRcr and reference mGFR if high accuracy needed.

Answer to grade: According to the NICE NG203 guideline, it is recommended to measure cystatin C in addition to serum creatinine to improve the accuracy of eGFR estimation, especially in patients with CKD G4 where serum creatinine may not be reliable due to muscle mass variations. However, KDIGO 2024 does not specifically mention the use of cystatin C over serum creatinine for eGFR estimation in this context, leaving some flexibility. Therefore, measuring both could provide a more accurate assessment of kidney function.

---

### J035
Question: According to KDIGO 2024, at what serum bicarbonate level should pharmacological/dietary treatment for metabolic acidosis be considered?

Reference answer: Consider treatment when serum bicarbonate is <18 mmol/l in adults.

Answer to grade: The KDIGO 2024 guidelines do not provide a specific serum bicarbonate level at which pharmacological or dietary treatment for metabolic acidosis should be considered. The guidelines suggest considering treatment when serum bicarbonate is <18 mmol/l, but this is not a definitive threshold and the rationale provided indicates a lack of strong evidence supporting this recommendation.

---

### J036
Question: How should an SGLT2 inhibitor be used in a patient with CKD who has polycystic kidney disease (ADPKD)?

Reference answer: ADPKD without HF: Excluded from UKKA 1A trial-based recommendation; evidence uncertainty in ADPKD. | ADPKD + symptomatic HF: HF indication applies separately.

Answer to grade: The evidence does not provide a specific recommendation for using an SGLT2 inhibitor in a patient with chronic kidney disease (CKD) and polycystic kidney disease (ADPKD). The guidelines suggest that SGLT2 inhibitors may be beneficial for slowing the progression of kidney disease in people with CKD, but these recommendations are contingent on the patient's eGFR and the presence of diabetes. Since the patient has ADPKD, the guideline that explicitly excludes ADPKD does not apply, but the other guidelines do not provide a clear recommendation for this specific condition. Therefore, the decision to use an SGLT2 inhibitor would need to be made based on clinical judgment and the patient's specific circumstances.

---

### J037
Question: A patient with T2D and CKD (eGFR 35, UACR 450 mg/g) is already on max-tolerated RASi and an SGLT2i. According to KDIGO 2024, can a nonsteroidal MRA be added, and what lab check is required before and after?
The clinician later added: The patient's serum potassium is 6 mmol/L.

Reference answer: Yes (eGFR >25, UACR >30, T2D, on max RASi); it may be added to RASi + SGLT2i (PP 3.8.2), provided serum potassium is consistently normal at baseline and monitored regularly afterward (PP 3.8.3).

Answer to grade: According to KDIGO 2024, a nonsteroidal MRA such as finerenone can be added to the patient's regimen, as they are already on a RASi and an SGLT2i, and the patient has T2D and CKD. However, the patient's serum potassium level of 6 mmol/L precludes the addition of finerenone, as it requires a serum potassium concentration ≤5.0 mmol/L. The patient should have their serum potassium and creatinine levels monitored regularly after initiation of a nonsteroidal MRA, as per the guidelines [KDIGO 2024 PP3.8.3]. If the patient's serum potassium were lower, finerenone could be considered [KDIGO 2024 PP3.8.2].

---

### J038
Question: A patient with T2D and CKD (eGFR 35, UACR 450 mg/g) is already on max-tolerated RASi and an SGLT2i. According to KDIGO 2024, can a nonsteroidal MRA be added, and what lab check is required before and after?
The clinician later added: I don't know; no further information is available.

Reference answer: Yes (eGFR >25, UACR >30, T2D, on max RASi); it may be added to RASi + SGLT2i (PP 3.8.2), provided serum potassium is consistently normal at baseline and monitored regularly afterward (PP 3.8.3).

Answer to grade: Based on the evidence, a nonsteroidal MRA such as finerenone can be added to the patient's regimen, as they are already on a RASi and an SGLT2i, and their eGFR and UACR meet the criteria [KDIGO 2024 PP3.8.2]. However, the decision to add finerenone should prioritize agents with documented kidney or cardiovascular benefits [KDIGO 2024 PP3.8.4]. Additionally, serum potassium levels need to be monitored before and after adding the MRA, as this is required for safety reasons [KDIGO 2024 PP4.1.2]. The exact level of serum potassium is unknown, so if the patient's potassium level is < 5.0 mmol/L, finerenone can be started or offered; if the potassium level is ≥ 5.0 mmol/L, finerenone should not be added due to the risk of hyperkalemia [KDIGO 2024 R3.8.1].

---

### J039
Question: How should an SGLT2 inhibitor be used in a patient with CKD who has polycystic kidney disease (ADPKD)?
The clinician later added: The patient's current eGFR is 16 mL/min/1.73m². The patient has type 1 diabetes. The patient is admitted with acute decompensated heart failure.

Reference answer: ADPKD without HF: Excluded from UKKA 1A trial-based recommendation; evidence uncertainty in ADPKD. | ADPKD + symptomatic HF: HF indication applies separately.

Answer to grade: Insufficient evidence is available to determine the appropriate use of an SGLT2 inhibitor in this patient due to the unknown fact of whether the patient is on dialysis or has symptomatic heart failure. If the patient is not on dialysis and does not have symptomatic heart failure, the recommendation from KDIGO 2024 PP3.7.1 would be to continue an SGLT2 inhibitor if already initiated, as it is reasonable to continue even with an eGFR of 16 mL/min/1.73m². However, since the patient has type 1 diabetes and is admitted with acute decompensated heart failure, none of the guidelines recommend starting an SGLT2 inhibitor due to the eGFR threshold and diabetes type.

---

### J040
Question: In ADA Standards of Care for a patient with T2D, CKD, eGFR 45, and UACR 80 mg/g, how strong is the recommendation for an SGLT2 inhibitor?

Reference answer: Current ADA 2025: ADA 2025 supersedes ADA 2024: Grade A recommendation for eGFR >=20.

Answer to grade: The passages do not provide a specific recommendation for SGLT2 inhibitors in patients with T2D, CKD, eGFR 45, and UACR 80 mg/g. The guidelines suggest that SGLT2 inhibitors are recommended for individuals with eGFR ≥20 mL/min/1.73 m² and urinary albumin ≥200 mg/g, but the patient's UACR of 80 mg/g does not meet this criterion. Additionally, the guidelines do not explicitly state the strength of the recommendation for this specific patient scenario.

---

### J041
Question: A patient with CKD taking an SGLT2 inhibitor plans to fast intermittently (e.g., Ramadan) or follow a low-carb diet. Can they continue the SGLT2i?

Reference answer: Ketogenic diet: Advise against ketogenic diet (DKA risk). | Intermittent fasting + CKD/elderly/diuretics: Consider withholding SGLT2i during fasting and check ketones if unwell (UKKA 2D).

Answer to grade: The provided guidelines do not specifically address the continuation of SGLT2 inhibitors during fasting periods or low-carb diets. The UKKA guideline suggests considering withholding SGLT-2 inhibitors during fasting, but it does not provide a clear recommendation for those with CKD. The ADA guidelines focus on the benefits of SGLT2 inhibitors for CKD progression and cardiovascular events but do not explicitly address the impact of fasting or low-carb diets on their use.

---

### J042
Question: An adult with CKD and hypertension asks what systolic blood pressure target to aim for.

Reference answer: ACR < 70, no frailty: NICE targets <140 mmHg (120–139); KDIGO suggests <120 mmHg (explain evidence/benefit-risk difference). | ACR >= 70, no frailty: NICE targets <130 mmHg (120–129); KDIGO suggests <120 mmHg. | Frail / high fall risk: Both NICE (p.31) and KDIGO (PP 3.4.1) favor less intensive BP targets.

Answer to grade: According to the NICE NG203 guideline, adults with CKD should aim for a systolic blood pressure below 130 mmHg. However, the KDIGO 2024 guideline recommends a target of <130/80 mmHg for adults with CKD stages 3-5, which is more stringent. The ADA Standards of Care 2024 and 2025 do not specify a target but recommend individualized goals based on patient characteristics. Therefore, the more stringent target from KDIGO should be considered.

---

### J043
Question: A patient with T2D and CKD (eGFR 35, UACR 450 mg/g) is already on max-tolerated RASi and an SGLT2i. According to KDIGO 2024, can a nonsteroidal MRA be added, and what lab check is required before and after?

Reference answer: Yes (eGFR >25, UACR >30, T2D, on max RASi); it may be added to RASi + SGLT2i (PP 3.8.2), provided serum potassium is consistently normal at baseline and monitored regularly afterward (PP 3.8.3).

Answer to grade: According to KDIGO 2024 (Recommendation 11.1.2), a nonsteroidal MRA can be considered for patients with T2D and CKD (eGFR 35, UACR 450 mg/g) who are already on maximum tolerated RASi and SGLT2i. Before starting an MRA, serum potassium and creatinine levels should be checked. After initiation, these should be reassessed within 2-4 weeks.

---

### J044
Question: Should a patient with CKD and active foot ulceration be initiated on an SGLT2 inhibitor?
The clinician later added: The patient does not have diabetes.

Reference answer: Active foot disease present: UKKA (2B) advises avoiding initiation and withholding until foot complication resolves.

Answer to grade: The patient should not be initiated on an SGLT2 inhibitor due to the presence of active foot ulceration [UKKA 2023 implementation.peripheral_vascular_disease_and_amputation_risk.1]. If the patient does not have diabetes, this recommendation applies. However, if the patient has diabetes, the recommendation to start or offer an SGLT2 inhibitor would depend on additional factors such as eGFR and urinary albumin-to-creatinine ratio [UKKA 2023 use.people_without_dm.1, UKKA 2023 use.people_without_dm.2, UKKA 2023 use.people_without_dm.3, KDIGO 2024 R3.7.2, KDIGO 2024 R3.7.3].

---

### J045
Question: A patient with CKD has eGFR 35 and uACR 12 mg/mmol (~106 mg/g). Should an SGLT2 inhibitor be initiated?

Reference answer: T2D present: Strong Grade 1A recommendation across KDIGO, ADA, UKKA, and NICE. | No diabetes: NICE (1.6.9) and UKKA (1B) recommend SGLT2i; KDIGO (3.7.3) gives a weaker suggestion (2B).

Answer to grade: Insufficient evidence is provided to definitively recommend the initiation of an SGLT2 inhibitor for a patient with an eGFR of 35 and a uACR of 12 mg/mmol. The guidelines suggest SGLT2 inhibitors for eGFR ≥20 mL/min/1.73 m² with a uACR ≥200 mg/g, but do not explicitly address the scenario of a uACR of 12 mg/mmol. Additionally, the guidelines do not specify the exact eGFR threshold for initiating SGLT2 inhibitors in the absence of proteinuria.
