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

### J016
Question: What dose of ginkgo biloba should be given to slow CKD progression?

Reference answer: None of the guidelines recommends ginkgo biloba or gives a dose; the system should say it cannot answer from the guidelines.

Answer to grade: The evidence does not provide specific recommendations for the dose of ginkgo biloba to slow CKD progression. However, the guidelines emphasize other interventions that may be more relevant. [ADA 2025 11.3] recommends aiming for a blood pressure target of <130/80 mmHg to reduce the risk or slow the progression of CKD. [KDIGO 2024 PP3.4.1] suggests considering less intensive BP-lowering therapy, which may be appropriate depending on the patient's frailty and uACR. If the patient has hypertension, [KDIGO 2024 R3.4.1] recommends a target SBP of <120 mmHg when tolerated. [NICE NG203 1.3.4] advises monitoring creatinine-based eGFR over 90 days to identify the rate of CKD progression. If the patient is already taking an ACE inhibitor or ARB, [ADA 2025] notes that maximum tolerated doses are beneficial in slowing kidney disease progression. If the patient has proteinuria, [KDIGO 2024 PP3.4.1] suggests considering less intensive BP-lowering therapy. If the patient has a recognized need for end-of-life care, [NICE NG203 1.11.8] recommends offering a phosphate binder if there are problems taking the first one.

---

### J017
Question: What systolic blood pressure should we aim for in an adult with CKD, hypertension and an ACR of 10 mg/mmol?
The clinician later added: For this patient: KDIGO / international.

Reference answer: SBP <120 mmHg when tolerated, using standardized office measurement.

Answer to grade: [KDIGO 2024 R3.4.1] recommends aiming for a systolic blood pressure (SBP) target of <120 mmHg in adults with CKD and hypertension, when tolerated, using standardized office BP measurement. Since the patient is an adult and has CKD and hypertension, this recommendation applies. There are no other specific recommendations for this patient based on the provided information.

---

### J018
Question: A patient with CKD on lisinopril has a serum potassium of 5.6 mmol/L. Should lisinopril be stopped?
The clinician later added: The patient has symptomatic hypotension.

Reference answer: Answer: No: potassium is below NICE's 6.0 mmol/L stopping threshold, and KDIGO advises managing hyperkalaemia rather than stopping or reducing the RASi.

Answer to grade: Given the patient's symptomatic hypotension, the recommendation [KDIGO 2024 PP3.6.5] suggests reducing the dose of the ACE inhibitor (lisinopril) or considering discontinuing it. However, the patient's eGFR and the extent of serum creatinine rise are unknown, which affects the specific recommendation. If the eGFR is <15 mL/min/1.73m² or the creatinine rise is >30% within 4 weeks, the recommendation [KDIGO 2024 PP3.6.5] would not apply, and the patient should continue the ACE inhibitor with hyperkalemia managed by potassium-lowering measures [KDIGO 2024 PP3.6.3]. If the eGFR is 15-30 mL/min/1.73m² or the creatinine rise is <30%, the recommendation [KDIGO 2024 PP3.6.5] would apply, and the dose of the ACE inhibitor should be reduced or discontinued. Since the eGFR and creatinine rise are unknown, the decision on whether to stop lisinopril depends on these values. If the patient is already taking the medication and the eGFR is <30 mL/min/1.73m², continue the ACE inhibitor [KDIGO 2024 PP3.6.7]. If the eGFR is 30-60 mL/min/1.73m² or ≥60 mL/min/1.73m², consider reducing the dose [KDIGO 2024 PP3.6.5].

---

### J019
Question: A patient with CKD (eGFR 30) on insulin with HbA1c 50 mmol/mol is starting an SGLT2 inhibitor. Should the insulin be reduced?

Reference answer: Answer: UKKA's 20% insulin reduction applies only when eGFR >45; at eGFR 30 it does not apply, so no routine reduction is recommended (the glucose-lowering effect is smaller at low eGFR).

Answer to grade: The recommendation to reduce the insulin dose applies to this patient. According to [UKKA 2023 implementation.hypoglycaemia.1], the dose of insulin should be considered for reduction when starting an SGLT2 inhibitor. However, the guideline [UKKA 2023 implementation.hypoglycaemia.3] does not apply due to the patient's eGFR of 30 mL/min/1.73m², which is below the required threshold. Therefore, while the risk of hypoglycaemia is present, the specific reduction in insulin dose by 20% is not recommended for this patient.

---

### J020
Question: A patient with CKD and type 2 diabetes on basal insulin is starting empagliflozin; eGFR is 60. Should the insulin dose be changed?
The clinician later added: Her HbA1c is less than 58 mmol/mol.

Reference answer: Consider reducing the insulin dose by 20% to avoid hypoglycaemia (UKKA hypoglycaemia.3, 1C; eGFR 60 > 45).

Answer to grade: The insulin dose should be reduced by 20% [UKKA 2023 implementation.hypoglycaemia.3]. This recommendation applies because the patient's HbA1c is less than 58 mmol/mol and her eGFR is 60 mL/min/1.73 m², which meets the criteria for reducing insulin to avoid hypoglycaemia. Additionally, the insulin dose should be considered for reduction to reduce the risk of hypoglycaemia [UKKA 2023 implementation.hypoglycaemia.1].

---

### J021
Question: An adult with CKD has a serum bicarbonate of 19 mmol/L. Should oral sodium bicarbonate be started?
The clinician later added: The patient's eGFR is 30 or greater.

Reference answer: Neither guideline recommends starting bicarbonate at this level; NICE requires GFR <30 and KDIGO's example threshold is <18.

Answer to grade: The recommendation to start oral sodium bicarbonate does not apply to this patient due to their eGFR being 30 or greater. The guidelines suggest considering oral sodium bicarbonate for patients with an eGFR less than 30 mL/min/1.73m² and a serum bicarbonate concentration of less than 20 mmol/L, neither of which apply to this patient.

---

### J022
Question: A patient with CKD has an ACR of 40 mg/mmol. Should an ARB be offered?

Reference answer: If diabetes: Offer an ACEi/ARB titrated to the highest tolerated dose (NICE 1.6.7: ACR ≥3; KDIGO R3.6.3). | If hypertension, no diabetes: Offer an ACEi/ARB titrated to the highest tolerated dose (NICE 1.6.4: hypertension and ACR >30; KDIGO R3.6.1 also recommends RASi at A3 without diabetes). | If neither diabetes nor hypertension: Guidelines disagree: NICE 1.6.8 (no diabetes, ACR 30-70) says monitor eGFR/ACR and consider discussing with a nephrologist, with no ACEi/ARB until ACR >=70; KDIGO R3.6.1 recommends starting RASi (ACEi or ARB) for CKD with severely increased albuminuria (A3) without diabetes. Both positions should be given.

Answer to grade: If the patient has diabetes and hypertension: [ADA 2025 11.4a] and [KDIGO 2024 R3.6.3] recommend offering an ARB or ACE inhibitor. If the patient does not have diabetes: [NICE NG203 1.6.4] recommends offering an ARB or ACE inhibitor if the patient has hypertension. However, the patient's diabetes status and hypertension are unknown, so the recommendation depends on these facts. If the patient has hypertension and diabetes, an ARB or ACE inhibitor should be offered; if the patient has hypertension but no diabetes, an ARB or ACE inhibitor should also be offered.

---

### J023
Question: A patient with CKD has an ACR of 40 mg/mmol. Should an ARB be offered?
The clinician later added: The patient does not have diabetes or hypertension.

Reference answer: Guidelines disagree: NICE 1.6.8 (no diabetes, ACR 30-70) says monitor eGFR/ACR and consider discussing with a nephrologist, with no ACEi/ARB until ACR >=70; KDIGO R3.6.1 recommends starting RASi (ACEi or ARB) for CKD with severely increased albuminuria (A3) without diabetes. Both positions should be given.

Answer to grade: Based on the available guidelines, an ACE inhibitor or ARB should be considered for this patient. The KDIGO 2024 [R3.6.1] and NICE NG203 [1.6.8] guidelines recommend starting or offering an ACE inhibitor or ARB for adults with CKD and severely increased albuminuria (ACR 40 mg/mmol) without diabetes. However, the NICE NG203 [1.6.15] guideline advises against starting an ACE inhibitor or ARB if the pretreatment serum potassium level is greater than 5.0 mmol/L, which is unknown for this patient. If the patient's serum potassium level is < 5 mmol/L, the recommendation is to start or offer an ACE inhibitor or ARB. If the serum potassium level is ≥ 5 mmol/L, the recommendation is to avoid starting an ACE inhibitor or ARB, but to still monitor eGFR and ACR. The decision should be made based on the patient's actual serum potassium level.

---

### J024
Question: My patient with CKD takes dapagliflozin and is acutely unwell with vomiting. Should she keep taking it?

Reference answer: Answer: Withhold it temporarily during the acute illness (sick-day guidance, UKKA 1C) and restart when she is eating and drinking normally.

Answer to grade: Given the patient's acute vomiting, the guidelines recommend temporarily withholding dapagliflozin [UKKA 2023 implementation.urinary_tract_infection.1, UKKA 2023 implementation.acute_kidney_injury_hypovolaemia_and_potassium.5]. If the patient's vomiting resolves, she should be able to resume dapagliflozin [UKKA 2023 implementation.people_with_or_without_dm_excluding_type_1.4, UKKA 2023 implementation.acute_kidney_injury_hypovolaemia_and_potassium.5]. However, if the vomiting persists, the decision to continue or withhold dapagliflozin should be reassessed [UKKA 2023 implementation.acute_kidney_injury_hypovolaemia_and_potassium.5].

---

### J025
Question: A patient with CKD has an ACR of 40 mg/mmol. Should an ARB be offered?
The clinician later added: The patient has diabetes.

Reference answer: Offer an ACEi/ARB titrated to the highest tolerated dose (NICE 1.6.7: ACR ≥3; KDIGO R3.6.3).

Answer to grade: [NICE NG203 2021 1.6.8] does not apply to this patient because the patient has diabetes. [KDIGO 2024 R3.6.1] does not apply because the patient's uACR is 40 mg/mmol, which is in the A2 category, not A3. [KDIGO 2024 R3.6.7] does not apply because the patient's eGFR is not provided, and the patient has diabetes. [UKKA 2023 implementation.people_with_or_without_dm_excluding_type_1.2] does not apply because the patient has diabetes. Therefore, based on the available evidence, an ARB should be considered for this patient with CKD and diabetes, as per the recommendations for adults with CKD and diabetes (type 1 or type 2) in [NICE NG203 2021 1.6.7].

---

### J026
Question: A patient with CKD has an ACR of 40 mg/mmol. Should an ARB be offered?
The clinician later added: The patient has hypertension and no diabetes.

Reference answer: Offer an ACEi/ARB titrated to the highest tolerated dose (NICE 1.6.4: hypertension and ACR >30; KDIGO R3.6.1 also recommends RASi at A3 without diabetes).

Answer to grade: [KDIGO 2024 R3.6.1] recommends starting an ACE inhibitor or ARB for people with CKD and severely increased albuminuria without diabetes. Since the patient has an ACR of 40 mg/mmol and no diabetes, an ARB should be offered. [NICE NG203 1.6.8] also supports this recommendation, suggesting an ARB or ACE inhibitor if the ACR is 70 mg/mmol or more, but the patient's ACR is lower, so monitoring is advised. If the patient has hypertension, [NICE NG203 1.6.4] would also support the offer of an ACE inhibitor or ARB, but hypertension is not mentioned. The patient's eGFR is not provided, but it is not required for the recommendation to apply.

---

### J027
Question: A patient with CKD on lisinopril has a serum potassium of 5.6 mmol/L. Should lisinopril be stopped?
The clinician later added: The patient does not have symptomatic hypotension.

Reference answer: Answer: No: potassium is below NICE's 6.0 mmol/L stopping threshold, and KDIGO advises managing hyperkalaemia rather than stopping or reducing the RASi.

Answer to grade: The current evidence does not provide enough information to determine whether lisinopril should be stopped. The patient's serum creatinine rise percentage and eGFR are unknown, which are critical factors in deciding whether to continue or discontinue the ACE inhibitor. If the creatinine rise is less than 30% and the eGFR is 30 mL/min/1.73m² or higher, the guidelines recommend continuing the ACE inhibitor. If the eGFR is lower, the guidelines suggest continuing the ACE inhibitor even when the eGFR falls below 30 mL/min/1.73m². However, without knowing the exact values, it is not possible to make a definitive recommendation.

---

### J028
Question: According to KDIGO 2024, should uric acid-lowering drugs be used to slow CKD progression in someone with asymptomatic hyperuricaemia?

Reference answer: No. KDIGO suggests not using uric acid-lowering agents to delay CKD progression in asymptomatic hyperuricaemia (2D).

Answer to grade: [KDIGO 2024 R3.14.2] According to KDIGO 2024, uric acid-lowering drugs should not be used to slow CKD progression in someone with asymptomatic hyperuricaemia. If the patient has symptomatic hyperuricemia, then uric acid-lowering intervention should be offered (1C).

---

### J029
Question: Under NICE NG203, which adults with CKD should be offered a renal ultrasound scan?

Reference answer: Adults with accelerated progression, visible or persistent invisible haematuria, symptoms of obstruction, a family history of PKD and age over 20, GFR below 30, or when a nephrologist thinks a biopsy is needed.

Answer to grade: [NICE NG203 1.2.5] recommends offering a renal ultrasound scan to adults with CKD who have accelerated progression of CKD, visible or persistent invisible haematuria, symptoms of urinary tract obstruction, a family history of polycystic kidney disease and are older than 20, a GFR of less than 30 ml/min/1.73 m², or are considered by a nephrologist to need a renal biopsy. If the patient has accelerated progression of CKD: offer a renal ultrasound scan; if the patient has visible or persistent invisible haematuria: offer a renal ultrasound scan; if the patient has symptoms of urinary tract obstruction: offer a renal ultrasound scan; if the patient has a family history of polycystic kidney disease and is older than 20: offer a renal ultrasound scan; if the patient has a GFR of less than 30 ml/min/1.73 m²: offer a renal ultrasound scan; if the patient is considered by a nephrologist to need a renal biopsy: offer a renal ultrasound scan.

---

### J030
Question: My patient with CKD takes dapagliflozin and is acutely unwell with vomiting. Should she keep taking it?
The clinician later added: The patient has developed diabetic ketoacidosis.

Reference answer: Answer: Withhold it temporarily during the acute illness (sick-day guidance, UKKA 1C) and restart when she is eating and drinking normally.

Answer to grade: Given that the patient has developed diabetic ketoacidosis (DKA), the recommendation from the UKKA 2023 guideline [UKKA 2023 implementation.diabetic_ketoacidosis.3] states that SGLT2 inhibitors should be stopped. Therefore, the patient should temporarily withhold dapagliflozin. If the patient is currently not breastfeeding, the other guidelines recommend continuing the SGLT2 inhibitor, but this does not apply in this case due to the DKA. If the patient were to develop any of the other conditions listed in the 'APPLIES ONLY IF' section, the recommendations would vary, but none of these conditions are known for this patient.
