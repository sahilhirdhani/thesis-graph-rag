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

Answer to grade: The SGLT2 inhibitor should not be started in this patient. According to the UK National Institute for Health and Care Excellence (NICE) guideline [NG203 1.6.9], an SGLT2 inhibitor is recommended as an add-on to optimised standard care, but this recommendation does not apply because the patient's eGFR is 50 mL/min/1.73m², which is above the 45 mL/min/1.73m² threshold. Additionally, the UK National Kidney Federation (UKKA) guideline [2023 implementation.children_pregnancy_and_breastfeeding.2] recommends stopping SGLT2 inhibitor therapy upon planning pregnancy, which applies to this patient as she is pregnant or planning a pregnancy. Therefore, the recommendation to start an SGLT2 inhibitor does not apply to this patient due to her pregnancy status and the eGFR value.

---

### J002
Question: My patient with CKD takes dapagliflozin and is acutely unwell with vomiting. Should she keep taking it?
The clinician later added: The patient has not developed diabetic ketoacidosis.

Reference answer: Answer: Withhold it temporarily during the acute illness (sick-day guidance, UKKA 1C) and restart when she is eating and drinking normally.

Answer to grade: The patient should temporarily withhold dapagliflozin during her acute illness, as the guidelines recommend withholding an SGLT2 inhibitor during acute illness [UKKA 2023 implementation.acute_kidney_injury_hypovolaemia_and_potassium.5]. If the patient's acute illness resolves and she remains unwell, the recommendation to continue dapagliflozin until the need for dialysis or kidney transplantation arises [UKKA 2023 implementation.people_with_or_without_dm_excluding_type_1.4] would apply. However, if the acute illness persists, the decision to continue or withhold dapagliflozin should be reassessed based on the patient's clinical condition.

---

### J003
Question: An adult with CKD (eGFR 55), no diabetes and normal blood pressure has an ACR of 85 mg/mmol. Should an ACE inhibitor be started, and is a referral needed?

Reference answer: Answer: Yes: NICE advises referral for nephrology assessment and an ACEi/ARB titrated to the highest tolerated dose (ACR ≥70, no diabetes).

Answer to grade: An ACE inhibitor should be started [NICE NG203 2021, KDIGO 2024], as the patient has an ACR of 85 mg/mmol, which meets the criteria for starting an ACE inhibitor or ARB. A referral to nephrology is also recommended [NICE NG203 2021, KDIGO 2024], given the severity of albuminuria. If the patient's ACR were below 70 mg/mmol, the recommendation would still apply, but the referral might be less urgent. The decision to refer would depend on whether there are other clinical concerns or a 5-year risk of needing renal replacement therapy greater than 5% [NICE NG203 2021, NICE NG203 2021, KDIGO 2024, UKKA 2023].

---

### J004
Question: A patient with CKD on lisinopril has a serum potassium of 5.6 mmol/L. Should lisinopril be stopped?
The clinician later added: I don't know; no further information is available.

Reference answer: Answer: No: potassium is below NICE's 6.0 mmol/L stopping threshold, and KDIGO advises managing hyperkalaemia rather than stopping or reducing the RASi.

Answer to grade: The patient should continue lisinopril. [KDIGO 2024 PP3.6.3] recommends continuing an ACE inhibitor or ARB to manage hyperkalemia with potassium-lowering measures rather than reducing or stopping RASi, as the patient's serum potassium is 5.6 mmol/L, which is above the threshold for hyperkalemia. [ADA 2025 11.4d] also supports continuing the ACE inhibitor unless there is a significant increase in creatinine, which is not known in this case. If the patient's eGFR falls below 30 mL/min/1.73m² or if there is a significant increase in creatinine, then the decision to continue or stop lisinopril would depend on those specific conditions.

---

### J005
Question: What does UKKA 2023 advise about an SGLT2 inhibitor while acute pyelonephritis is being treated?

Reference answer: Temporarily discontinue the SGLT2 inhibitor while treating acute pyelonephritis or urosepsis, following sick-day guidance (1C).

Answer to grade: According to UKKA 2023, an SGLT2 inhibitor should be temporarily withheld while treating acute pyelonephritis [UKKA 2023 implementation.urinary_tract_infection.1]. This recommendation applies if the patient is currently taking an SGLT2 inhibitor (on_sglt2i = True).

---

### J006
Question: A patient with CKD and type 2 diabetes on basal insulin is starting empagliflozin; eGFR is 60. Should the insulin dose be changed?
The clinician later added: Her HbA1c is ≥58 mmol/mol.

Reference answer: The specific 20% reduction (UKKA hypoglycaemia.3) does not apply; UKKA's general advice (hypoglycaemia.1) still applies: when starting an SGLT2 inhibitor in someone on insulin, consider reducing the insulin dose to reduce the risk of hypoglycaemia.

Answer to grade: The recommendation to reduce the insulin dose applies to this patient [UKKA 2023 implementation.hypoglycaemia.1]. Since the patient's HbA1c is ≥58 mmol/mol and she is starting empagliflozin, the guideline suggests considering reducing the insulin dose to reduce the risk of hypoglycaemia. There is no need to change the insulin dose based on the eGFR alone, as the guideline specifically mentions the HbA1c threshold. If the patient's HbA1c were below 58 mmol/mol, the recommendation would be to consider reducing the insulin dose by 20%. However, this does not apply to the current patient.

---

### J007
Question: According to KDIGO 2024, should uric acid-lowering drugs be used to slow CKD progression in someone with asymptomatic hyperuricaemia?

Reference answer: No. KDIGO suggests not using uric acid-lowering agents to delay CKD progression in asymptomatic hyperuricaemia (2D).

Answer to grade: [KDIGO 2024 R3.14.2] According to KDIGO 2024, uric acid-lowering drugs should not be used to slow CKD progression in someone with asymptomatic hyperuricaemia. If the patient has symptomatic hyperuricemia, then uric acid-lowering intervention should be offered (1C).

---

### J008
Question: A 34-year-old woman with type 2 diabetes and CKD (eGFR 50, ACR 40 mg/mmol) — should she start an SGLT2 inhibitor?

Reference answer: If pregnant or planning pregnancy: Do not use an SGLT2 inhibitor (UKKA); revisit after pregnancy. | If not pregnant and not planning: Start an SGLT2 inhibitor (KDIGO 1A, ADA A, UKKA 1A).

Answer to grade: The patient should start an SGLT2 inhibitor based on the recommendations from the KDIGO 2024, ADA 2025, and UKKA 2023 guidelines. These guidelines recommend initiating SGLT2 inhibitors for type 2 diabetes with chronic kidney disease and an eGFR of 50 mL/min/1.73m², as the patient meets these criteria. The NICE guideline suggests an SGLT2 inhibitor as an add-on to optimized standard care, but this would depend on the patient's current treatment regimen. There are no known facts that would override these recommendations, and the patient does not have any conditions that would preclude the use of SGLT2 inhibitors.

---

### J009
Question: A patient with CKD (eGFR 30) on insulin with HbA1c 50 mmol/mol is starting an SGLT2 inhibitor. Should the insulin be reduced?

Reference answer: Answer: UKKA's 20% insulin reduction applies only when eGFR >45; at eGFR 30 it does not apply, so no routine reduction is recommended (the glucose-lowering effect is smaller at low eGFR).

Answer to grade: The recommendation to reduce the insulin dose applies to this patient. According to [UKKA 2023 implementation.hypoglycaemia.1], the dose of insulin should be considered for reduction when starting an SGLT2 inhibitor. However, the guideline [UKKA 2023 implementation.hypoglycaemia.3] does not apply due to the patient's eGFR of 30 mL/min/1.73m², which is below the required threshold. Therefore, while the risk of hypoglycaemia is present, the specific reduction in insulin dose by 20% is not recommended for this patient.

---

### J010
Question: What does UKKA 2023 advise about an SGLT2 inhibitor while acute pyelonephritis is being treated?

Reference answer: Temporarily discontinue the SGLT2 inhibitor while treating acute pyelonephritis or urosepsis, following sick-day guidance (1C).

Answer to grade: The UKKA 2023 guidelines advise that an SGLT2 inhibitor should be temporarily withheld during acute pyelonephritis [UKKA 2023 implementation.urinary_tract_infection.1]. If the patient is currently taking an SGLT2 inhibitor, it should be temporarily discontinued while treating the acute pyelonephritis. This recommendation overrides any other ongoing recommendations for SGLT2 inhibitor use, such as those for modifying cardiovascular risk or slowing kidney function decline [UKKA 2023 use.people_with_type_2_dm.2].

---

### J011
Question: What systolic blood pressure should we aim for in an adult with CKD, hypertension and an ACR of 10 mg/mmol?

Reference answer: If UK (NICE): Clinic SBP <140 mmHg, target range 120–139 (ACR <70). | If KDIGO / international: SBP <120 mmHg when tolerated, using standardized office measurement.

Answer to grade: Based on the evidence, the target systolic blood pressure for an adult with CKD and an ACR of 10 mg/mmol should be aimed at <130 mmHg, as recommended by the ADA 2025 [11.3]. This recommendation is supported by the rationale that hypertension is a strong risk factor for the development and progression of CKD, and antihypertensive therapy reduces the risk of albuminuria. However, there is disagreement between guidelines on the exact target, with some suggesting a more intensive target of <120 mmHg [KDIGO 2024 R3.4.1]. If the patient has symptomatic hypotension, less intensive BP-lowering therapy may be considered [KDIGO 2024 PP3.4.1].

---

### J012
Question: Under NICE NG203, which adults with CKD should be offered a renal ultrasound scan?

Reference answer: Adults with accelerated progression, visible or persistent invisible haematuria, symptoms of obstruction, a family history of PKD and age over 20, GFR below 30, or when a nephrologist thinks a biopsy is needed.

Answer to grade: [NICE NG203 1.2.5] recommends offering a renal ultrasound scan to adults with CKD who have accelerated progression of CKD, visible or persistent invisible haematuria, symptoms of urinary tract obstruction, a family history of polycystic kidney disease and are older than 20, a GFR of less than 30 ml/min/1.73 m², or are considered by a nephrologist to need a renal biopsy. If the patient has accelerated progression of CKD: offer a renal ultrasound scan; if the patient has visible or persistent invisible haematuria: offer a renal ultrasound scan; if the patient has symptoms of urinary tract obstruction: offer a renal ultrasound scan; if the patient has a family history of polycystic kidney disease and is older than 20: offer a renal ultrasound scan; if the patient has a GFR of less than 30 ml/min/1.73 m²: offer a renal ultrasound scan; if the patient is considered by a nephrologist to need a renal biopsy: offer a renal ultrasound scan.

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

Answer to grade: Based on the evidence, the SGLT2 inhibitor should be started / offered to the patient. [KDIGO 2024 R3.7.2] and [ADA 2025 11.5a] both recommend starting an SGLT2 inhibitor for a 34-year-old woman with type 2 diabetes and chronic kidney disease (CKD) given her eGFR of 50 mL/min/1.73m² and ACR of 40 mg/mmol. [UKKA 2023 use.people_with_type_2_dm.1] also supports this recommendation. If the patient is already taking an SGLT2 inhibitor, [UKKA 2023 implementation.people_with_or_without_dm_excluding_type_1.4] suggests continuing it until the need for dialysis or kidney transplantation arises.

---

### J015
Question: An adult with CKD has a serum bicarbonate of 19 mmol/L. Should oral sodium bicarbonate be started?
The clinician later added: Her eGFR is <30.

Reference answer: NICE suggests considering oral sodium bicarbonate (bicarbonate <20); KDIGO's example threshold (<18) is not reached — state both.

Answer to grade: Based on the NICE NG203 guideline, oral sodium bicarbonate should be considered for this patient as her eGFR is <30 and her serum bicarbonate is 19 mmol/L, meeting the criteria for supplementation. However, the KDIGO 2024 guideline does not apply due to the patient's serum bicarbonate level being above 18 mmol/L. The NICE guideline is the only applicable recommendation in this case.
