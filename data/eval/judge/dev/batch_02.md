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

Answer to grade: The evidence provided does not contain any specific recommendations regarding the dose of ginkgo biloba to slow CKD progression. The guidelines focus on other aspects of CKD management such as blood pressure control, dietary recommendations, and medication use, but do not address the use of ginkgo biloba. Therefore, there is insufficient evidence to determine an appropriate dose of ginkgo biloba based on the given guidelines.

---

### J017
Question: What systolic blood pressure should we aim for in an adult with CKD, hypertension and an ACR of 10 mg/mmol?
The clinician later added: For this patient: KDIGO / international.

Reference answer: SBP <120 mmHg when tolerated, using standardized office measurement.

Answer to grade: For this adult patient with CKD and hypertension, we should aim for a systolic blood pressure (SBP) target of <120 mmHg, when tolerated, using standardized office BP measurement [KDIGO 2024 R3.4.1]. If the patient's age were known and found to be a child, the target would be the 50th-75th percentile for age, sex, and height based on manual auscultatory office SBP [KDIGO 2024 PP3.4.3], but this does not apply to this patient as the age is not stated.

---

### J018
Question: A patient with CKD on lisinopril has a serum potassium of 5.6 mmol/L. Should lisinopril be stopped?
The clinician later added: The patient has symptomatic hypotension.

Reference answer: Answer: No: potassium is below NICE's 6.0 mmol/L stopping threshold, and KDIGO advises managing hyperkalaemia rather than stopping or reducing the RASi.

Answer to grade: Given the patient's symptomatic hypotension, the recommendation from [KDIGO 2024 PP3.6.5] suggests reducing the dose of the ACE inhibitor (lisinopril) rather than stopping it. However, [KDIGO 2024 PP3.6.3] advises managing hyperkalemia with potassium-lowering measures rather than reducing or stopping the RASi. Therefore, the clinician should consider reducing the dose of lisinopril to manage the hypotension while continuing the medication to avoid hyperkalemia. If the patient's eGFR is below 30 mL/min/1.73m², [KDIGO 2024 PP3.6.7] supports continuing the ACE inhibitor. The patient's eGFR and creatinine rise percentage are unknown, so the decision to reduce the dose or continue the medication will depend on these values.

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

Answer to grade: The insulin dose should be considered for reduction. According to the UKKA 2023 guidelines, the dose of insulin should be reduced when starting empagliflozin, especially since the patient is already on insulin [UKKA 2023 implementation.hypoglycaemia.1]. Additionally, if the patient's HbA1c is less than 58 mmol/mol and eGFR is greater than 45 mL/min/1.73m², the insulin dose should be reduced by 20% [UKKA 2023 implementation.hypoglycaemia.3].

---

### J021
Question: An adult with CKD has a serum bicarbonate of 19 mmol/L. Should oral sodium bicarbonate be started?
The clinician later added: The patient's eGFR is 30 or greater.

Reference answer: Neither guideline recommends starting bicarbonate at this level; NICE requires GFR <30 and KDIGO's example threshold is <18.

Answer to grade: The recommendation does not apply to this patient because their eGFR is 30 or greater, and the serum bicarbonate level is 19 mmol/L, which is above the threshold for starting oral sodium bicarbonate according to the guidelines. [NICE NG203 1.12.8] [KDIGO 2024 PP3.10.1]

---

### J022
Question: A patient with CKD has an ACR of 40 mg/mmol. Should an ARB be offered?

Reference answer: If diabetes: Offer an ACEi/ARB titrated to the highest tolerated dose (NICE 1.6.7: ACR ≥3; KDIGO R3.6.3). | If hypertension, no diabetes: Offer an ACEi/ARB titrated to the highest tolerated dose (NICE 1.6.4: hypertension and ACR >30; KDIGO R3.6.1 also recommends RASi at A3 without diabetes). | If neither diabetes nor hypertension: Guidelines disagree: NICE 1.6.8 (no diabetes, ACR 30-70) says monitor eGFR/ACR and consider discussing with a nephrologist, with no ACEi/ARB until ACR >=70; KDIGO R3.6.1 recommends starting RASi (ACEi or ARB) for CKD with severely increased albuminuria (A3) without diabetes. Both positions should be given.

Answer to grade: If the patient has hypertension: [NICE NG203 2021] and [KDIGO 2024] recommend starting an ACE inhibitor or ARB. If the patient has diabetes: [ADA 2025] and [KDIGO 2024] recommend starting an ACE inhibitor or ARB. If the patient does not have hypertension or diabetes: [NICE NG203 2021] recommends starting an ACE inhibitor or ARB if the ACR is 70 mg/mmol or more, but the patient's ACR is 40 mg/mmol, so this does not apply. If the patient has normal to mildly increased albuminuria (A1): [KDIGO 2024] does not recommend starting an ACE inhibitor or ARB, as the patient's ACR is 40 mg/mmol, which is not A1. The patient's ACR of 40 mg/mmol falls into the moderately increased albuminuria category (A2 or A3), but the guidelines are unclear on whether an ACE inhibitor or ARB should be started without additional information such as the presence of diabetes or hypertension.

---

### J023
Question: A patient with CKD has an ACR of 40 mg/mmol. Should an ARB be offered?
The clinician later added: The patient does not have diabetes or hypertension.

Reference answer: Guidelines disagree: NICE 1.6.8 (no diabetes, ACR 30-70) says monitor eGFR/ACR and consider discussing with a nephrologist, with no ACEi/ARB until ACR >=70; KDIGO R3.6.1 recommends starting RASi (ACEi or ARB) for CKD with severely increased albuminuria (A3) without diabetes. Both positions should be given.

Answer to grade: [NICE NG203 1.6.8] does not apply to this patient because the ACR is 40 mg/mmol, which is below the threshold of 70 mg/mmol required for the recommendation to offer an ARB or ACE inhibitor. [KDIGO 2024 R3.6.1] also does not apply because the patient does not have diabetes. If the patient's eGFR were lower, [NICE NG203 1.6.8] would recommend referring for nephrology assessment and offering an ARB or ACE inhibitor if the ACR is 70 mg/mmol or more. If the patient had diabetes, [KDIGO 2024 R3.6.1] would recommend starting or offering an ACE inhibitor or ARB. However, since the patient does not have diabetes or a high ACR, no specific recommendation for an ARB can be made at this time.

---

### J024
Question: My patient with CKD takes dapagliflozin and is acutely unwell with vomiting. Should she keep taking it?

Reference answer: Answer: Withhold it temporarily during the acute illness (sick-day guidance, UKKA 1C) and restart when she is eating and drinking normally.

Answer to grade: Given the patient's acute illness with vomiting, the guidelines recommend temporarily withholding dapagliflozin. Specifically, [UKKA 2023 implementation.acute_kidney_injury_hypovolaemia_and_potassium.5] and [UKKA 2023 implementation.urinary_tract_infection.1] both recommend temporarily withholding an SGLT2 inhibitor during acute illness. If the patient's vomiting resolves and she is no longer acutely unwell, she should be able to resume dapagliflozin, unless there are other complicating factors such as diabetic ketoacidosis or mycotic genital infections that would require further evaluation.

---

### J025
Question: A patient with CKD has an ACR of 40 mg/mmol. Should an ARB be offered?
The clinician later added: The patient has diabetes.

Reference answer: Offer an ACEi/ARB titrated to the highest tolerated dose (NICE 1.6.7: ACR ≥3; KDIGO R3.6.3).

Answer to grade: [NICE NG203 1.6.7] recommends starting or offering an ARB or ACE inhibitor for adults with CKD and diabetes if the ACR is 3 mg/mmol or more, which applies to this patient. [KDIGO 2024 R3.6.3] also supports starting an ACE inhibitor or ARB for people with CKD and moderately-to-severely increased albuminuria (G1–G4, A2 and A3) with diabetes, provided the patient's CKD stage is G1, G2, G3a, or G3b. However, the exact CKD stage is unknown for this patient, so the recommendation applies only if the patient has a G1, G2, G3a, or G3b stage. [ADA 2025 11.4c] does not apply because the patient's ACR is higher than the threshold for primary prevention. The patient's eGFR is not stated, so the recommendation from [NICE NG203 1.6.7] applies if the eGFR is <15 mL/min/1.73m², and from [NICE NG203 1.6.7] and [KDIGO 2024 R3.6.3] if the eGFR is 15–30 mL/min/1.73m² or ≥30 mL/min/1.73m².

---

### J026
Question: A patient with CKD has an ACR of 40 mg/mmol. Should an ARB be offered?
The clinician later added: The patient has hypertension and no diabetes.

Reference answer: Offer an ACEi/ARB titrated to the highest tolerated dose (NICE 1.6.4: hypertension and ACR >30; KDIGO R3.6.1 also recommends RASi at A3 without diabetes).

Answer to grade: Based on the evidence, an ARB should be offered to the patient with CKD and an ACR of 40 mg/mmol who has hypertension and no diabetes. [NICE NG203 1.6.4] recommends offering an ARB or ACE inhibitor if the ACR is 70 mg/mmol or more, but since the patient's ACR is 40 mg/mmol, this guideline does not apply. However, [KDIGO 2024 R3.6.1] recommends starting an ACE inhibitor or ARB for people with CKD and severely increased albuminuria (G1–G4, A3) without diabetes, which applies to this patient. Therefore, an ARB should be offered to this patient.

---

### J027
Question: A patient with CKD on lisinopril has a serum potassium of 5.6 mmol/L. Should lisinopril be stopped?
The clinician later added: The patient does not have symptomatic hypotension.

Reference answer: Answer: No: potassium is below NICE's 6.0 mmol/L stopping threshold, and KDIGO advises managing hyperkalaemia rather than stopping or reducing the RASi.

Answer to grade: The patient should continue lisinopril. According to the KDIGO 2024 guidelines [PP3.6.3], hyperkalemia can often be managed with potassium-lowering measures rather than reducing or stopping the RASi. The ADA 2025 guidelines [11.4d] also support continuing the RASi for mild to moderate increases in serum creatinine up to 30%, provided there is no volume depletion. Since the patient does not have symptomatic hypotension and the serum potassium is 5.6 mmol/L, which is above the threshold for stopping the RASi, the recommendation is to continue lisinopril and manage the hyperkalemia with appropriate measures.

---

### J028
Question: According to KDIGO 2024, should uric acid-lowering drugs be used to slow CKD progression in someone with asymptomatic hyperuricaemia?

Reference answer: No. KDIGO suggests not using uric acid-lowering agents to delay CKD progression in asymptomatic hyperuricaemia (2D).

Answer to grade: [KDIGO 2024 R3.14.2] According to KDIGO 2024, uric acid-lowering drugs should not be used to slow CKD progression in someone with asymptomatic hyperuricaemia. [KDIGO 2024 R3.14.1] However, if the patient has symptomatic hyperuricemia, uric acid-lowering intervention should be offered.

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

Answer to grade: The patient should temporarily withhold dapagliflozin during the acute illness, as per the UKKA 2023 guideline [UKKA 2023 implementation.acute_kidney_injury_hypovolaemia_and_potassium.5]. This recommendation applies because the patient is acutely unwell with vomiting and has developed diabetic ketoacidosis, which is an acute illness. The guideline also recommends stopping the SGLT2 inhibitor when an individual develops diabetic ketoacidosis [UKKA 2023 implementation.diabetic_ketoacidosis.3].
