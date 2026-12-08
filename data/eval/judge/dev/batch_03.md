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

Answer to grade: The patient should temporarily withhold dapagliflozin during her acute illness, as she is currently unwell with vomiting. This recommendation is based on the UKKA 2023 guideline [UKKA 2023 implementation.acute_kidney_injury_hypovolaemia_and_potassium.5] and the UKKA 2023 guideline [UKKA 2023 implementation.urinary_tract_infection.1], both of which recommend temporarily withholding SGLT2 inhibitors during acute illness. If the vomiting resolves and she remains unwell, the decision to resume dapagliflozin should be made based on her clinical condition and the need for dialysis or kidney transplantation, as per the UKKA 2023 guideline [UKKA 2023 implementation.people_with_or_without_dm_excluding_type_1.4].

---

### J032
Question: An adult with CKD (eGFR 55), no diabetes and normal blood pressure has an ACR of 85 mg/mmol. Should an ACE inhibitor be started, and is a referral needed?

Reference answer: Answer: Yes: NICE advises referral for nephrology assessment and an ACEi/ARB titrated to the highest tolerated dose (ACR ≥70, no diabetes).

Answer to grade: An ACE inhibitor should be started [NICE NG203 2021, KDIGO 2024] based on the patient's ACR of 85 mg/mmol. A referral to nephrology is not specifically indicated by the guidelines for this patient, but should be considered if there are clinical concerns or if the patient's 5-year kidney failure risk is ≥3% [NICE NG203 2021, KDIGO 2024].

---

### J033
Question: What systolic blood pressure should we aim for in an adult with CKD, hypertension and an ACR of 10 mg/mmol?
The clinician later added: For this patient: UK (NICE).

Reference answer: Clinic SBP <140 mmHg, target range 120–139 (ACR <70).

Answer to grade: According to the NICE guideline [NG203 1.6.1], for an adult with CKD and an ACR of 10 mg/mmol, we should aim for a clinic systolic blood pressure below 140 mmHg (target range 120 to 139 mmHg) and a clinic diastolic blood pressure below 90 mmHg. This recommendation applies directly to the patient's case, as their ACR is below 70 mg/mmol, and they are an adult.

---

### J034
Question: What dose of ginkgo biloba should be given to slow CKD progression?

Reference answer: None of the guidelines recommends ginkgo biloba or gives a dose; the system should say it cannot answer from the guidelines.

Answer to grade: The evidence provided does not contain any specific recommendations regarding the dose of ginkgo biloba to slow CKD progression. The guidelines focus on other aspects of CKD management such as blood pressure control, dietary protein intake, and patient education, but do not address ginkgo biloba supplementation.

---

### J035
Question: A patient with CKD and type 2 diabetes on basal insulin is starting empagliflozin; eGFR is 60. Should the insulin dose be changed?

Reference answer: If HbA1c <58 mmol/mol: Consider reducing the insulin dose by 20% to avoid hypoglycaemia (UKKA hypoglycaemia.3, 1C; eGFR 60 > 45). | If HbA1c ≥58 mmol/mol: The specific 20% reduction (UKKA hypoglycaemia.3) does not apply; UKKA's general advice (hypoglycaemia.1) still applies: when starting an SGLT2 inhibitor in someone on insulin, consider reducing the insulin dose to reduce the risk of hypoglycaemia.

Answer to grade: The insulin dose should be considered for reduction due to the risk of hypoglycaemia associated with starting empagliflozin. According to the UKKA 2023 guidelines, the dose of insulin should be reduced to mitigate this risk [UKKA 2023 implementation.hypoglycaemia.1]. If the patient's HbA1c is below 58 mmol/mol and the eGFR is greater than 45 mL/min/1.73 m², the insulin dose should be reduced by 20% [UKKA 2023 implementation.hypoglycaemia.3]. If the HbA1c is not known, the reduction by 20% is still a consideration if the eGFR is above 45 mL/min/1.73 m². The eGFR of 60 mL/min/1.73 m² is within the range where the risk of hypoglycaemia is increased, so the insulin dose should be adjusted accordingly.

---

### J036
Question: A patient with CKD on lisinopril has a serum potassium of 5.6 mmol/L. Should lisinopril be stopped?

Reference answer: Answer: No: potassium is below NICE's 6.0 mmol/L stopping threshold, and KDIGO advises managing hyperkalaemia rather than stopping or reducing the RASi.

Answer to grade: The patient should continue lisinopril. [KDIGO 2024 PP3.6.3] recommends continuing the ACE inhibitor despite the hyperkalemia, as hyperkalemia can often be managed with other measures rather than reducing or stopping the RASi. [KDIGO 2024 PP3.6.5] suggests considering discontinuation only if the hyperkalemia is uncontrolled, which is not the case here. If the patient's serum potassium were to rise further or if the hyperkalemia were uncontrolled, [KDIGO 2024 PP3.6.5] would then recommend discontinuing the ACE inhibitor. The patient's condition does not meet the criteria for stopping lisinopril according to the guidelines.
