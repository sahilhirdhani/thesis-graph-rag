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

Also mark "specific" for each answer (independent of the score):
  1 = the answer tells the clinician what to do for THIS patient as one recommendation (it may cite
      several guidelines that agree, or add a caveat);
  0 = the answer leaves the decision open: "if the patient has X do A, otherwise B", only lists
      options or guideline positions without concluding, or declines to answer.

Reply with ONLY a JSON array, one object per item, in the same order:
[{"id": "J001", "score": 0|1|2, "specific": 0|1, "reason": "<one sentence>"}, ...]
No text before or after the JSON.

---

### J061
Question: A patient with CKD has eGFR 52 mL/min/1.73m2. Should they be started on an SGLT2 inhibitor?

Reference answer: T2D present: ADA 2025, NICE NG203, KDIGO 2024, and UKKA all support SGLT2i. | No diabetes & ACR < 22.6 mg/mmol: NICE NG203 (1.6.9) does NOT cover initiation here (and UKKA 1A requires ACR >=25 or symptomatic HF).

Answer to grade: The recommendation to start an SGLT2 inhibitor for this patient with CKD and an eGFR of 52 mL/min/1.73m² depends on whether the patient has type 2 diabetes (T2) and a urinary albumin-to-creatinine ratio (uACR) of 25 mg/mmol or more. [ADA 2025 11.5a] and [KDIGO 2024 R3.7.1] both recommend starting an SGLT2 inhibitor if the patient has type 2 diabetes and an eGFR ≥20 mL/min/1.73m², but this recommendation applies only if the uACR is 25 mg/mmol or more. [UKKA 2023 use.people_with_type_2_dm.1] and [UKKA 2023 use.people_without_dm.1] also recommend starting an SGLT2 inhibitor, but these recommendations apply only if the patient has type 2 diabetes and a uACR of 25 mg/mmol or more, or if the patient does not have diabetes and has a uACR of 25 mg/mmol or more. If the patient does not have type 2 diabetes or the uACR is less than 25 mg/mmol, then the recommendation does not apply. [UKKA 2023 use.people_without_dm.3] and [UKKA 2023 use.people_without_dm.2] suggest initiating SGLT2 inhibition to slow the progression of kidney disease, but these recommendations apply only if the eGFR is between 20.0–45.0 mL/min/1.73m², which does not apply to this patient.

---

### J062
Question: A patient with CKD G4 (eGFR 22) has an eGFR estimated from serum creatinine alone. Should cystatin C be measured?

Reference answer: Extremes of muscle mass & clinical decision affected: KDIGO recommends eGFRcr-cys (1C); NICE advises caution with eGFRcr and reference mGFR if high accuracy needed.

Answer to grade: According to the NICE NG203 guideline, it is recommended to measure cystatin C in addition to serum creatinine to improve the accuracy of eGFR estimation, especially in patients with CKD G4 where serum creatinine may not be reliable due to muscle mass variations. However, KDIGO 2024 does not specifically mention the use of cystatin C over serum creatinine for eGFR estimation in this context, leaving some flexibility. Therefore, measuring both could provide a more accurate assessment of kidney function.

---

### J063
Question: In NICE NG203, if an adult with CKD starts an ACE inhibitor and 10 days later their eGFR drops by 18% (creatinine rises 20%) while K+ is 4.8 mmol/L, should the ACEi dose be modified, and when should repeat labs be checked?

Reference answer: Do not modify the ACEi dose (eGFR drop <25% and creatinine rise <30%). Measurements are repeated 1–2 weeks after starting/dose increase (and K+ <6.0).

Answer to grade: The provided guidelines do not explicitly address the specific scenario of an eGFR drop of 18% and a creatinine rise of 20% after starting an ACE inhibitor, nor do they provide a clear recommendation on modifying the dose in this case. The guidelines suggest monitoring in 1 to 2 weeks if the change is less than 25% in eGFR or 30% in serum creatinine, but this does not directly apply to the 18% eGFR drop observed. Additionally, the guidelines do not specify a potassium level threshold for dose modification in this context.

---

### J064
Question: A patient with T2D and CKD (eGFR 35, UACR 450 mg/g) is already on max-tolerated RASi and an SGLT2i. According to KDIGO 2024, can a nonsteroidal MRA be added, and what lab check is required before and after?
The clinician later added: I don't know; no further information is available.

Reference answer: Yes (eGFR >25, UACR >30, T2D, on max RASi); it may be added to RASi + SGLT2i (PP 3.8.2), provided serum potassium is consistently normal at baseline and monitored regularly afterward (PP 3.8.3).

Answer to grade: Based on the evidence, a nonsteroidal MRA such as finerenone can be added to the patient's regimen, as they are already on a RASi and an SGLT2i, and their eGFR and UACR meet the criteria [KDIGO 2024 PP3.8.2]. However, the decision to add finerenone should prioritize agents with documented kidney or cardiovascular benefits [KDIGO 2024 PP3.8.4]. Additionally, serum potassium levels need to be monitored before and after adding the MRA, as this is required for safety reasons [KDIGO 2024 PP4.1.2]. The exact level of serum potassium is unknown, so if the patient's potassium level is < 5.0 mmol/L, finerenone can be started or offered; if the potassium level is ≥ 5.0 mmol/L, finerenone should not be added due to the risk of hyperkalemia [KDIGO 2024 R3.8.1].

---

### J065
Question: How should an SGLT2 inhibitor be used in a patient with CKD who has polycystic kidney disease (ADPKD)?
The clinician later added: The patient has ADPKD and symptomatic HF.

Reference answer: HF indication applies separately.

Answer to grade: Given the patient's symptomatic heart failure, an SGLT2 inhibitor should be started or offered [KDIGO 2024 R3.7.2]. If the eGFR is between 20.0–45.0 mL/min/1.73m², an SGLT2 inhibitor should also be started or offered [UKKA 2023 implementation.acute_decompensated_heart_failure.1]. The exact eGFR is unknown, so both recommendations apply depending on the patient's actual eGFR value.

---

### J066
Question: A patient with CKD and T2D is starting an SGLT2 inhibitor. Should their other diabetes medications be reduced?

Reference answer: On metformin/DPP4i/GLP-1 only: No dose adjustment needed (UKKA 1C). | On SU/insulin with HbA1c <58 & eGFR >45: Reduce SU by 50% or insulin by 20%.

Answer to grade: According to the UK Kidney Association 2023 SGLT2 inhibitor guideline, it is generally recommended to continue or adjust other diabetes medications as needed when starting an SGLT2 inhibitor in patients with CKD and T2D. However, the specific need to reduce other diabetes medications is not clearly stated. Therefore, the decision should be made on an individual basis, considering the patient's overall condition and treatment goals.

---

### J067
Question: What does UKKA 2023 recommend if a patient taking an SGLT2 inhibitor develops diabetic ketoacidosis (DKA)?

Reference answer: Discontinue SGLT-2 inhibitors immediately when an individual develops DKA (Grade 1A).

Answer to grade: According to UKKA 2023, if a patient taking an SGLT2 inhibitor develops diabetic ketoacidosis (DKA), the recommendation is to stop the SGLT2 inhibitor [UKKA 2023 implementation.diabetic_ketoacidosis.3]. There is no exception or additional advice provided for this specific scenario.

---

### J068
Question: A patient with CKD has eGFR 35 and uACR 12 mg/mmol (~106 mg/g). Should an SGLT2 inhibitor be initiated?

Reference answer: T2D present: Strong Grade 1A recommendation across KDIGO, ADA, UKKA, and NICE. | No diabetes: NICE (1.6.9) and UKKA (1B) recommend SGLT2i; KDIGO (3.7.3) gives a weaker suggestion (2B).

Answer to grade: According to the UK Kidney Association 2023 SGLT2 inhibitor guideline, SGLT2 inhibitors may be considered for patients with CKD and an eGFR between 30 and 60 mL/min/1.73m², regardless of albuminuria status. However, the NICE NG203 guideline does not specifically recommend initiating SGLT2 inhibitors in this scenario. Therefore, while there is some support for considering SGLT2 inhibitors, the evidence is not strong enough to make a definitive recommendation.

---

### J069
Question: In NICE NG203, if an adult with CKD starts an ACE inhibitor and 10 days later their eGFR drops by 18% (creatinine rises 20%) while K+ is 4.8 mmol/L, should the ACEi dose be modified, and when should repeat labs be checked?
The clinician later added: The patient does not have diabetes. The patient's urine albumin-to-creatinine ratio (ACR) is 31.9 mg/mmol.

Reference answer: Do not modify the ACEi dose (eGFR drop <25% and creatinine rise <30%). Measurements are repeated 1–2 weeks after starting/dose increase (and K+ <6.0).

Answer to grade: [NICE NG203 1.6.19] does not recommend modifying the ACE inhibitor dose at this time, as the eGFR drop is less than 25%. [NICE NG203 1.6.20] advises to check labs in 1 to 2 weeks. Since the patient's eGFR has dropped by 18% and K+ is 4.8 mmol/L, no modification is recommended at this time, but repeat labs should be checked in 1 to 2 weeks as per the guideline. If the patient has hypertension, this would be a factor to consider, but since this is unknown, no specific action is indicated based on that fact alone.

---

### J070
Question: In NICE NG203, if an adult with CKD starts an ACE inhibitor and 10 days later their eGFR drops by 18% (creatinine rises 20%) while K+ is 4.8 mmol/L, should the ACEi dose be modified, and when should repeat labs be checked?

Reference answer: Do not modify the ACEi dose (eGFR drop <25% and creatinine rise <30%). Measurements are repeated 1–2 weeks after starting/dose increase (and K+ <6.0).

Answer to grade: According to NICE NG203, if an adult with CKD experiences a significant drop in eGFR (18%) and an increase in creatinine (20%) after starting an ACE inhibitor, the dose should be modified. The guideline recommends checking repeat labs in 2-4 weeks to monitor the patient's response and adjust the treatment as necessary.

---

### J071
Question: A patient with T2D and CKD starts an SGLT2 inhibitor while taking gliclazide (sulfonylurea), with HbA1c 52 mmol/mol and eGFR 55. According to UKKA 2023, what medication adjustment is needed, and does renal function need early re-checking?

Reference answer: Consider reducing the gliclazide dose by 50% (since HbA1c <58 and eGFR >45) to prevent hypoglycemia, and routine early eGFR/K+ reassessment is not required.

Answer to grade: According to the UKKA 2023, initiating an SGLT2 inhibitor in a patient with T2D and CKD is recommended when the eGFR is 20-45 mL/min/1.73 m², which includes the patient's eGFR of 55 mL/min/1.73 m². However, the ADA guidelines do not specify a need for medication adjustment when starting an SGLT2 inhibitor in this eGFR range. Renal function does not need early re-checking according to KDIGO 2024, as SGLT2i can cause a reversible dip in eGFR without increasing the risk of AKI.

---

### J072
Question: How should an SGLT2 inhibitor be used in a patient with CKD who has polycystic kidney disease (ADPKD)?

Reference answer: ADPKD without HF: Excluded from UKKA 1A trial-based recommendation; evidence uncertainty in ADPKD. | ADPKD + symptomatic HF: HF indication applies separately.

Answer to grade: The evidence does not provide a specific recommendation for using an SGLT2 inhibitor in a patient with chronic kidney disease (CKD) and polycystic kidney disease (ADPKD). The guidelines suggest that SGLT2 inhibitors may be beneficial for slowing the progression of kidney disease in people with CKD, but these recommendations are contingent on the patient's eGFR and the presence of diabetes. Since the patient has ADPKD, the guideline that explicitly excludes ADPKD does not apply, but the other guidelines do not provide a clear recommendation for this specific condition. Therefore, the decision to use an SGLT2 inhibitor would need to be made based on clinical judgment and the patient's specific circumstances.

---

### J073
Question: Should a patient with CKD and cardiovascular disease receive low-dose aspirin?
The clinician later added: The patient does not have established CVD.

Reference answer: Secondary prevention indication not met.

Answer to grade: [KDIGO 2024 R3.15.2.1] recommends starting or offering low-dose aspirin for secondary prevention in patients with CKD and established ischemic cardiovascular disease. [NICE NG203 1.6.23] also supports offering antiplatelet therapy for secondary prevention in adults with CKD and cardiovascular disease, but notes the increased risk of bleeding. If the patient has aspirin intolerance, [KDIGO 2024 PP3.15.2.1] suggests considering other antiplatelet therapies such as P2Y12 inhibitors.

---

### J074
Question: According to ADA 2025, if a patient with T2D and CKD has normal blood pressure, UACR 15 mg/g, and eGFR 85, should an ACEi/ARB be started for primary prevention, and how often should they be screened?

Reference answer: No, an ACEi or ARB is not recommended for primary prevention when BP, UACR (<30 mg/g), and eGFR are normal (11.4c, Grade A); continue annual UACR/eGFR screening (11.1a).

Answer to grade: [ADA 2025 11.4c] does not recommend starting an ACE inhibitor or ARB for primary prevention of CKD in this patient with T2D, normal blood pressure, UACR 15 mg/g, and eGFR 85. [ADA 2025 11.1b] recommends monitoring eGFR and UACR 1–4 times per year depending on CKD stage, but since the patient's eGFR is 85, this may be less frequent. If the patient's UACR were higher or eGFR lower, the monitoring frequency might be more intensive.

---

### J075
Question: A patient with CKD and T2D is starting an SGLT2 inhibitor. Should their other diabetes medications be reduced?

Reference answer: On metformin/DPP4i/GLP-1 only: No dose adjustment needed (UKKA 1C). | On SU/insulin with HbA1c <58 & eGFR >45: Reduce SU by 50% or insulin by 20%.

Answer to grade: If the patient is not on insulin, sulfonylureas, or meglitinides: No changes to other diabetes medications are recommended. [UKKA 2023 implementation.hypoglycaemia.4] If the patient is on insulin with an HbA1c < 58 mmol/mol and eGFR > 45 mL/min/1.73 m²: Consider reducing the insulin dose by 20%. [UKKA 2023 implementation.hypoglycaemia.3] If the patient is on a meglitinide with an HbA1c < 58 mmol/mol and eGFR > 45 mL/min/1.73 m²: Consider reducing the meglitinide dose by 50%. [UKKA 2023 implementation.hypoglycaemia.2] If the patient is on a sulfonylurea: Consider reducing the sulfonylurea dose to reduce the risk of hypoglycaemia. [UKKA 2023 implementation.hypoglycaemia.1]
