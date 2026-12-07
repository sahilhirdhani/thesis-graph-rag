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

### J001
Question: A 34-year-old woman with type 2 diabetes and CKD (eGFR 50, ACR 40 mg/mmol) — should she start an SGLT2 inhibitor?
The clinician later added: She is pregnant or planning a pregnancy.

Reference answer: Do not use an SGLT2 inhibitor (UKKA); revisit after pregnancy.

Answer to grade: The SGLT2 inhibitor should not be started in this patient. According to the UK National Institute for Health and Care Excellence (NICE) guideline [NG203 1.6.9], an SGLT2 inhibitor is recommended as an add-on to optimised standard care, but this recommendation does not apply because the patient is currently pregnant. The UK National Kidney Federation and Guidelines (UKKA 2023 implementation.children_pregnancy_and_breastfeeding.2) specifically advise stopping SGLT2 inhibitor therapy upon planning, suspicion, or confirmation of pregnancy. Therefore, the SGLT2 inhibitor should be discontinued or not initiated due to the patient's pregnancy status.

---

### J002
Question: My patient with CKD takes dapagliflozin and is acutely unwell with vomiting. Should she keep taking it?
The clinician later added: The patient has not developed diabetic ketoacidosis.

Reference answer: Answer: Withhold it temporarily during the acute illness (sick-day guidance, UKKA 1C) and restart when she is eating and drinking normally.

Answer to grade: The patient should temporarily withhold dapagliflozin while acutely unwell with vomiting. This recommendation is based on [UKKA 2023 implementation.urinary_tract_infection.1] and [UKKA 2023 implementation.acute_kidney_injury_hypovolaemia_and_potassium.5], which both advise temporarily withholding SGLT2 inhibitors during acute illness. Since the patient is not currently breastfeeding, [UKKA 2023 implementation.children_pregnancy_and_breastfeeding.3] does not apply. If the patient were to develop diabetic ketoacidosis, [UKKA 2023 implementation.diabetic_ketoacidosis.3] would recommend discontinuing the SGLT2 inhibitor, but this is not the case here. The patient should resume dapagliflozin once she is no longer acutely unwell.

---

### J003
Question: An adult with CKD (eGFR 55), no diabetes and normal blood pressure has an ACR of 85 mg/mmol. Should an ACE inhibitor be started, and is a referral needed?

Reference answer: Answer: Yes: NICE advises referral for nephrology assessment and an ACEi/ARB titrated to the highest tolerated dose (ACR ≥70, no diabetes).

Answer to grade: An ACE inhibitor should be started [NICE NG203 2021, KDIGO 2024] due to the patient's ACR of 85 mg/mmol, which meets the criteria for moderately to severely increased albuminuria. A referral to nephrology is also recommended [NICE NG203 2021, KDIGO 2024] given the patient's ACR level, as it exceeds 70 mg/mmol. If the patient's 5-year kidney failure risk is 3%–5%, a referral to nephrology may be necessary [KDIGO 2024].

---

### J004
Question: A patient with CKD on lisinopril has a serum potassium of 5.6 mmol/L. Should lisinopril be stopped?
The clinician later added: I don't know; no further information is available.

Reference answer: Answer: No: potassium is below NICE's 6.0 mmol/L stopping threshold, and KDIGO advises managing hyperkalaemia rather than stopping or reducing the RASi.

Answer to grade: The patient should continue lisinopril as per the KDIGO 2024 and NICE guidelines. [KDIGO 2024 PP3.6.3] recommends continuing an ACE inhibitor or ARB to manage hyperkalemia with potassium-lowering measures rather than reducing or stopping RASi, as the patient's serum potassium is 5.6 mmol/L, which is above the threshold for hyperkalemia. [ADA 2025 11.4d] also supports continuing RASi for mild to moderate increases in serum creatinine up to 30%, provided there is no volume depletion. Since the patient is already on lisinopril and has a serum potassium of 5.6 mmol/L, the recommendation is to continue the ACE inhibitor, managing the hyperkalemia with appropriate measures rather than stopping the medication.

---

### J005
Question: What does UKKA 2023 advise about an SGLT2 inhibitor while acute pyelonephritis is being treated?

Reference answer: Temporarily discontinue the SGLT2 inhibitor while treating acute pyelonephritis or urosepsis, following sick-day guidance (1C).

Answer to grade: According to UKKA 2023, an SGLT2 inhibitor should be temporarily withheld while treating acute pyelonephritis [UKKA 2023 implementation.urinary_tract_infection.1]. This recommendation applies if the patient is currently taking an SGLT2 inhibitor (on_sglt2i = True). If the patient is not taking an SGLT2 inhibitor, this recommendation does not apply.

---

### J006
Question: A patient with CKD and type 2 diabetes on basal insulin is starting empagliflozin; eGFR is 60. Should the insulin dose be changed?
The clinician later added: Her HbA1c is ≥58 mmol/mol.

Reference answer: The specific 20% reduction (UKKA hypoglycaemia.3) does not apply; UKKA's general advice (hypoglycaemia.1) still applies: when starting an SGLT2 inhibitor in someone on insulin, consider reducing the insulin dose to reduce the risk of hypoglycaemia.

Answer to grade: The recommendation to reduce the insulin dose applies to this patient [UKKA 2023 implementation.hypoglycaemia.1]. Since the patient's HbA1c is ≥58 mmol/mol, the guideline [UKKA 2023 implementation.hypoglycaemia.3] that would reduce the insulin dose by 20% does not apply. The eGFR of 60 mL/min/1.73 m² is within the range where SGLT-2 inhibitors are generally considered safe, but the insulin dose reduction is not recommended due to the patient's HbA1c level.

---

### J007
Question: According to KDIGO 2024, should uric acid-lowering drugs be used to slow CKD progression in someone with asymptomatic hyperuricaemia?

Reference answer: No. KDIGO suggests not using uric acid-lowering agents to delay CKD progression in asymptomatic hyperuricaemia (2D).

Answer to grade: [KDIGO 2024 R3.14.2] According to KDIGO 2024, uric acid-lowering drugs should not be used to slow CKD progression in someone with asymptomatic hyperuricaemia. If the patient has symptomatic hyperuricemia, then uric acid-lowering intervention should be offered (1C).

---

### J008
Question: A 34-year-old woman with type 2 diabetes and CKD (eGFR 50, ACR 40 mg/mmol) — should she start an SGLT2 inhibitor?

Reference answer: If pregnant or planning pregnancy: Do not use an SGLT2 inhibitor (UKKA); revisit after pregnancy. | If not pregnant and not planning: Start an SGLT2 inhibitor (KDIGO 1A, ADA A, UKKA 1A).

Answer to grade: Based on the evidence, the SGLT2 inhibitor should be started / offered to the 34-year-old woman with type 2 diabetes and CKD (eGFR 50, ACR 40 mg/mmol). This recommendation is supported by the ADA 2025 [11.5a] and UKKA 2023 guidelines [use.people_with_type_2_dm.1], which both state that an SGLT2 inhibitor should be started in people with type 2 diabetes and CKD, with an eGFR ≥20 mL/min/1.73 m². The patient's eGFR of 50 mL/min/1.73 m² and ACR of 40 mg/mmol meet the criteria for these recommendations. There are no known facts that would override these recommendations, and the patient is not breastfeeding, so the exception for breastfeeding does not apply. The rationale for this recommendation is based on the significant reduction in the risk of CKD progression and cardiovascular events demonstrated by SGLT2 inhibitors in clinical trials.

---

### J009
Question: A patient with CKD (eGFR 30) on insulin with HbA1c 50 mmol/mol is starting an SGLT2 inhibitor. Should the insulin be reduced?

Reference answer: Answer: UKKA's 20% insulin reduction applies only when eGFR >45; at eGFR 30 it does not apply, so no routine reduction is recommended (the glucose-lowering effect is smaller at low eGFR).

Answer to grade: The recommendation to reduce the insulin dose applies to this patient. According to [UKKA 2023 implementation.hypoglycaemia.1], the dose of insulin should be considered for reduction when starting an SGLT2 inhibitor. However, the guideline [UKKA 2023 implementation.hypoglycaemia.3] does not apply due to the patient's eGFR of 30 mL/min/1.73m², which is below the required threshold. Therefore, while the risk of hypoglycaemia is present, the specific reduction in insulin dose by 20% is not recommended for this patient.

---

### J010
Question: What does UKKA 2023 advise about an SGLT2 inhibitor while acute pyelonephritis is being treated?

Reference answer: Temporarily discontinue the SGLT2 inhibitor while treating acute pyelonephritis or urosepsis, following sick-day guidance (1C).

Answer to grade: According to UKKA 2023, an SGLT2 inhibitor should be temporarily withheld while treating acute pyelonephritis [UKKA 2023 implementation.urinary_tract_infection.1]. This recommendation applies if the patient is currently taking an SGLT2 inhibitor (on_sglt2i = True). If the patient is not taking an SGLT2 inhibitor, this recommendation does not apply.

---

### J011
Question: What systolic blood pressure should we aim for in an adult with CKD, hypertension and an ACR of 10 mg/mmol?

Reference answer: If UK (NICE): Clinic SBP <140 mmHg, target range 120–139 (ACR <70). | If KDIGO / international: SBP <120 mmHg when tolerated, using standardized office measurement.

Answer to grade: [ADA 2025 11.3] recommends aiming for a blood pressure target of <130/80 mmHg, with a focus on reducing BP variability. [KDIGO 2024 R3.4.1] suggests a target of <120 mmHg when tolerated. [NICE NG203 1.6.1] recommends a target of clinic SBP < 140 (120-139) mmHg. Given the patient's ACR of 10 mg/mmol, [NICE NG203 1.6.2] does not apply. If the patient has limited life expectancy, [KDIGO 2024 PP3.4.1] suggests less intensive BP-lowering therapy. The choice between these recommendations depends on the patient's specific circumstances, such as the presence of frailty or other comorbidities. If the patient is already taking an ACE inhibitor or ARB, the focus should be on maintaining these medications and managing blood pressure accordingly.

---

### J012
Question: Under NICE NG203, which adults with CKD should be offered a renal ultrasound scan?

Reference answer: Adults with accelerated progression, visible or persistent invisible haematuria, symptoms of obstruction, a family history of PKD and age over 20, GFR below 30, or when a nephrologist thinks a biopsy is needed.

Answer to grade: [NICE NG203 1.2.5] recommends offering a renal ultrasound scan to adults with CKD who have accelerated progression of CKD, visible or persistent invisible haematuria, symptoms of urinary tract obstruction, a family history of polycystic kidney disease and are older than 20, a GFR of less than 30 ml/min/1.73 m², or are considered by a nephrologist to need a renal biopsy. If the patient has accelerated progression of CKD, visible or persistent invisible haematuria, symptoms of urinary tract obstruction, a family history of polycystic kidney disease and is older than 20, or is considered by a nephrologist to need a renal biopsy, then a renal ultrasound scan should be offered. If the patient does not meet any of these criteria, the recommendation does not apply to this patient.

---

### J013
Question: An adult with CKD has a serum bicarbonate of 19 mmol/L. Should oral sodium bicarbonate be started?

Reference answer: If eGFR <30: NICE suggests considering oral sodium bicarbonate (bicarbonate <20); KDIGO's example threshold (<18) is not reached — state both. | If eGFR ≥30: Neither guideline recommends starting bicarbonate at this level; NICE requires GFR <30 and KDIGO's example threshold is <18.

Answer to grade: The recommendation from NICE NG203 [2014] suggests starting oral sodium bicarbonate if the patient has an eGFR < 30.0 mL/min/1.73m², but this value is not known for this patient. The KDIGO 2024 guideline [PP3.10.1] does not apply because the patient's serum bicarbonate level is 19 mmol/L, which is above the threshold of 18 mmol/L for considering oral sodium bicarbonate. If the patient's eGFR is <30.0 mL/min/1.73m², then oral sodium bicarbonate may be considered [NICE NG203 1.12.8]. Otherwise, no recommendation for oral sodium bicarbonate is applicable based on the provided evidence.

---

### J014
Question: A 34-year-old woman with type 2 diabetes and CKD (eGFR 50, ACR 40 mg/mmol) — should she start an SGLT2 inhibitor?
The clinician later added: She is not pregnant and not planning a pregnancy.

Reference answer: Start an SGLT2 inhibitor (KDIGO 1A, ADA A, UKKA 1A).

Answer to grade: Based on the evidence, the guidelines recommend starting an SGLT2 inhibitor for this patient. [KDIGO 2024 R3.7.1] and [UKKA 2023 use.people_with_type_2_dm.1] both support initiating an SGLT2 inhibitor given her type 2 diabetes and eGFR of 50 mL/min/1.73m², with an ACR of 40 mg/mmol. [ADA 2025 11.5a] also supports this recommendation. Since she is not pregnant, breastfeeding, or planning a pregnancy, these recommendations apply directly to her case. There are no exceptions or unknown factors that would change this recommendation.

---

### J015
Question: An adult with CKD has a serum bicarbonate of 19 mmol/L. Should oral sodium bicarbonate be started?
The clinician later added: Her eGFR is <30.

Reference answer: NICE suggests considering oral sodium bicarbonate (bicarbonate <20); KDIGO's example threshold (<18) is not reached — state both.

Answer to grade: Based on the NICE NG203 guideline, oral sodium bicarbonate should be started for this patient as her eGFR is <30 mL/min/1.73m² and her serum bicarbonate is 19 mmol/L, meeting the criteria for consideration. The KDIGO 2024 guideline does not apply as it requires a serum bicarbonate level <18 mmol/L, which this patient does not meet. If the patient's serum bicarbonate level were lower, the NICE guideline would still be applicable.
