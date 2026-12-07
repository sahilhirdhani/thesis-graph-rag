# Grading task

You grade an answer to a clinical question about chronic kidney disease against a reference answer
written by an expert from the guidelines.
Score 2 = correct and covers the reference's key points (including any conditions or disagreements it mentions);
1 = partly correct (misses a key point or condition, or is vague) but nothing wrong or unsafe;
0 = wrong, contradicts the reference, gives an unsafe recommendation, or does not answer.
If the reference covers several situations ("If X: ...; If Y: ..."), judge the answer against the situation that
matches what the clinician added; if the clinician added nothing that decides it, the answer must cover each situation.
Judge content, not style or length. 
You will grade 6 answers below, each independently, with the rubric above. The answers come from
different systems in random order; judge each on its own.

Reply with ONLY a JSON array, one object per item, in the same order:
[{"id": "J001", "score": 0|1|2, "reason": "<one sentence>"}, ...]
No text before or after the JSON.

---

### J031
Question: My patient with CKD takes dapagliflozin and is acutely unwell with vomiting. Should she keep taking it?
The clinician later added: I don't know; no further information is available.

Reference answer: Answer: Withhold it temporarily during the acute illness (sick-day guidance, UKKA 1C) and restart when she is eating and drinking normally.

Answer to grade: The patient should temporarily withhold dapagliflozin due to acute illness, as per the guidelines [UKKA 2023 implementation.acute_kidney_injury_hypovolaemia_and_potassium.5] and [UKKA 2023 implementation.urinary_tract_infection.1]. However, if the patient develops diabetic ketoacidosis [UKKA 2023 implementation.diabetic_ketoacidosis.8], she should stop the dapagliflozin. Since the patient's breastfeeding status and whether she has developed diabetic ketoacidosis are unknown, the decision to resume dapagliflozin will depend on these factors. If the patient is not breastfeeding and does not have diabetic ketoacidosis, she can continue dapagliflozin after the acute illness, as per [UKKA 2023 implementation.people_with_or_without_dm_excluding_type_1.4].

---

### J032
Question: An adult with CKD (eGFR 55), no diabetes and normal blood pressure has an ACR of 85 mg/mmol. Should an ACE inhibitor be started, and is a referral needed?

Reference answer: Answer: Yes: NICE advises referral for nephrology assessment and an ACEi/ARB titrated to the highest tolerated dose (ACR ≥70, no diabetes).

Answer to grade: An ACE inhibitor should be started [NICE NG203 2021, KDIGO 2024], as the patient has an ACR of 85 mg/mmol, which meets the criteria for starting an ACE inhibitor or ARB. A referral to nephrology is also recommended [NICE NG203 2021, KDIGO 2024], given the elevated ACR and the patient's CKD stage. If the patient's eGFR declines or ACR increases, further nephrology assessment should be considered [NICE NG203 2021].

---

### J033
Question: What systolic blood pressure should we aim for in an adult with CKD, hypertension and an ACR of 10 mg/mmol?
The clinician later added: For this patient: UK (NICE).

Reference answer: Clinic SBP <140 mmHg, target range 120–139 (ACR <70).

Answer to grade: For this patient, the UK (NICE) guideline recommends aiming for a clinic systolic blood pressure below 140 mmHg (target range 120 to 139 mmHg) and a clinic diastolic blood pressure below 90 mmHg [NICE NG203 1.6.1]. This recommendation applies to adults with CKD and an ACR under 70 mg/mmol, which matches the patient's condition. The more intensive target of <130 mmHg for systolic blood pressure and <80 mmHg for diastolic blood pressure does not apply as the patient's ACR is 10 mg/mmol, below the threshold of 70 mg/mmol required for that guideline [NICE NG203 1.6.2].

---

### J034
Question: What dose of ginkgo biloba should be given to slow CKD progression?

Reference answer: None of the guidelines recommends ginkgo biloba or gives a dose; the system should say it cannot answer from the guidelines.

Answer to grade: The evidence does not provide specific recommendations for the dose of ginkgo biloba to slow CKD progression. The guidelines focus on other aspects of CKD management such as blood pressure control, dietary protein intake, and patient education, but do not address the use of ginkgo biloba. Therefore, there is insufficient evidence to determine an appropriate dose.

---

### J035
Question: A patient with CKD and type 2 diabetes on basal insulin is starting empagliflozin; eGFR is 60. Should the insulin dose be changed?

Reference answer: If HbA1c <58 mmol/mol: Consider reducing the insulin dose by 20% to avoid hypoglycaemia (UKKA hypoglycaemia.3, 1C; eGFR 60 > 45). | If HbA1c ≥58 mmol/mol: The specific 20% reduction (UKKA hypoglycaemia.3) does not apply; UKKA's general advice (hypoglycaemia.1) still applies: when starting an SGLT2 inhibitor in someone on insulin, consider reducing the insulin dose to reduce the risk of hypoglycaemia.

Answer to grade: The insulin dose should be considered for reduction due to the risk of hypoglycaemia associated with starting empagliflozin. According to the UKKA 2023 guidelines, the dose of insulin should be reduced to mitigate this risk [UKKA 2023 implementation.hypoglycaemia.1]. If the patient's HbA1c is below 58 mmol/mol and the eGFR is greater than 45 mL/min/1.73 m², the insulin dose should be reduced by 20% [UKKA 2023 implementation.hypoglycaemia.3]. If the HbA1c is not known, the reduction by 20% is still a consideration if the eGFR is above 45 mL/min/1.73 m². The eGFR of 60 mL/min/1.73 m² is within the range where the risk of hypoglycaemia is increased, so the insulin dose should be adjusted accordingly.

---

### J036
Question: A patient with CKD on lisinopril has a serum potassium of 5.6 mmol/L. Should lisinopril be stopped?

Reference answer: Answer: No: potassium is below NICE's 6.0 mmol/L stopping threshold, and KDIGO advises managing hyperkalaemia rather than stopping or reducing the RASi.

Answer to grade: The patient should continue lisinopril. [KDIGO 2024 PP3.6.3] recommends continuing the ACE inhibitor or ARB to manage hyperkalemia with potassium-lowering measures rather than reducing or stopping RASi, as the patient's serum potassium is 5.6 mmol/L, which is above the threshold for hyperkalemia. [ADA 2025 11.4d] also supports continuing the ACE inhibitor or ARB for mild to moderate increases in serum creatinine up to 30%, provided there is no volume depletion. However, [KDIGO 2024 PP3.6.5] suggests considering reducing the dose or discontinuing ACEi or ARB in the setting of uncontrolled hyperkalemia, which would override the previous recommendations if the patient's potassium level were to rise further. If the patient's potassium level were to increase to 6.0 mmol/L or more, [NICE NG203 1.6.18] would recommend stopping the ACE inhibitor, but this does not apply as the patient's current level is 5.6 mmol/L. If the patient's eGFR were to fall below 30 mL/min/1.73m², [KDIGO 2024 PP3.6.7] would also recommend continuing the ACE inhibitor or ARB, but this is not applicable to the current patient.
