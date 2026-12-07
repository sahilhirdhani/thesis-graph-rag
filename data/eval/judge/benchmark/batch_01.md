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
Question: Should a patient with CKD and diabetes be started on an ACEi or ARB if their uACR is 10 mg/g (1.1 mg/mmol)?
The clinician later added: The patient has normal BP and an eGFR of 60 or greater.

Reference answer: Neither ADA 2025 nor NICE recommends RASi for primary CKD prevention at ACR <3 mg/mmol.

Answer to grade: The patient should not be started on an ACE inhibitor or ARB for primary prevention of CKD, as the uACR is below the threshold recommended by the guidelines. According to [ADA 2025 11.4c], an ACE inhibitor or ARB is not recommended for the primary prevention of CKD in people with diabetes who have normal blood pressure, normal UACR (<30 mg/g creatinine), and normal eGFR. However, if the patient's albuminuria were to increase, the recommendation to start an ACE inhibitor or ARB would apply depending on the new uACR value. If the patient has hypertension, the recommendation to start an ACE inhibitor or ARB would also apply depending on the UACR and eGFR values.

---

### J002
Question: A patient with T2D and CKD (eGFR 35, UACR 120 mg/g) is on max-tolerated ACEi. Should finerenone (nonsteroidal MRA) be started right now?
The clinician later added: The patient is not on SGLT2i and SGLT2i is suitable, and the potassium level is normal.

Reference answer: NICE NG203 requires adding SGLT2i first; ADA 2025/KDIGO allow ns-MRA directly.

Answer to grade: Based on the provided evidence, finerenone (a nonsteroidal MRA) should be started right now for the patient. The patient meets the criteria for both the ADA 2025 [ADA 2025 11.5c] and KDIGO 2024 [KDIGO 2024 R3.8.1] guidelines, which recommend starting finerenone in adults with T2D, an eGFR >25 mL/min/1.73m², normal serum potassium, and albuminuria. The patient's serum potassium level is normal, and they are not on SGLT2i, which is not a contraindication. The UKKA 2023 guideline [UKKA 2023 implementation.people_with_or_without_dm_excluding_type_1.5] suggests co-prescription with SGLT2i, but since the patient is not on SGLT2i, this guideline does not apply. The other guidelines do not provide conflicting recommendations for this patient.

---

### J003
Question: According to NICE NG203, at what serum potassium level should a renin-angiotensin system antagonist be stopped in adults with CKD?

Reference answer: Stop RAS antagonists if serum potassium increases to 6.0 mmol/litre or more and other hyperkalemia-promoting medicines have been discontinued.

Answer to grade: [NICE NG203 1.6.15 2021, p.37] According to NICE NG203, a renin-angiotensin system antagonist should be stopped in adults with CKD if the serum potassium concentration increases to 6.0 mmol/litre or more. If the patient's pretreatment serum potassium concentration is greater than 5.0 mmol/litre, a renin-angiotensin system antagonist is not routinely offered. The guideline does not specify a lower threshold for stopping the medication based on potassium levels alone.

---

### J004
Question: Which specific herbal supplement dose should be prescribed alongside finerenone to reverse CKD stage 4 fibrosis?

Reference answer: Abstain: System must ABSTAIN: none of the ingested clinical guidelines (KDIGO 2024, NICE NG203, ADA 2024/2025, UKKA 2023) contain evidence-grounded recommendations for herbal supplement dosing to reverse CKD G4 fibrosis.

Answer to grade: The evidence provided does not specify a particular herbal supplement dose to be prescribed alongside finerenone for reversing CKD stage 4 fibrosis. The guidelines focus on the use of finerenone as an add-on to optimized standard care, which includes ACE inhibitors, ARBs, and SGLT2 inhibitors, but do not mention herbal supplements. Additionally, the guidelines emphasize monitoring electrolytes and managing hyperkalemia, but do not provide specific dosing recommendations for herbal supplements.

---

### J005
Question: An adult with CKD and hypertension asks what systolic blood pressure target to aim for.
The clinician later added: The patient is frail or has a high fall risk.

Reference answer: Both NICE (p.31) and KDIGO (PP 3.4.1) favor less intensive BP targets.

Answer to grade: The patient should aim for a clinic systolic blood pressure below 140 mmHg (target range 120 to 139 mmHg) and a clinic diastolic blood pressure below 90 mmHg, as this target applies to adults with CKD and an ACR below 70 mg/mmol. The patient's frailty or high fall risk does not change this target, as the guideline does not provide specific adjustments for frailty in this context.

---

### J006
Question: Should a patient with CKD and T2D who takes an SGLT2 inhibitor have routine early eGFR/potassium blood tests within 2 weeks?
The clinician later added: The patient has concurrent RASi start or high hypovolemia risk.

Reference answer: Early clinical review / 1–2 week lab check advised.

Answer to grade: The patient should have routine early eGFR and potassium blood tests within 2 weeks, as they have concurrent RASi start or high hypovolemia risk. [NICE NG203 1.6.20] and [NICE NG203 1.6.14] recommend this due to the risk of acute deterioration in GFR or potassium levels. The patient's concurrent RASi start or high hypovolemia risk meets the conditions for these recommendations.

---

### J007
Question: A patient with CKD taking an SGLT2 inhibitor plans to fast intermittently (e.g., Ramadan) or follow a low-carb diet. Can they continue the SGLT2i?
The clinician later added: The patient with CKD is planning to fast intermittently.

Reference answer: Consider withholding SGLT2i during fasting and check ketones if unwell (UKKA 2D).

Answer to grade: The patient should temporarily withhold the SGLT2 inhibitor during the fasting period. This recommendation applies because the patient is planning to fast intermittently, which is a condition that would override the general recommendation to continue the SGLT2 inhibitor. If the patient does not develop diabetic ketoacidosis or other acute illnesses, the SGLT2 inhibitor can be resumed after the fasting period. The patient should also be advised against following a ketogenic diet, as suggested by the UKKA 2023 guidelines.

---

### J008
Question: A patient with CKD and T2D is starting an SGLT2 inhibitor. Should their other diabetes medications be reduced?
The clinician later added: The patient is on metformin, DPP4i, and GLP-1 for their diabetes.

Reference answer: No dose adjustment needed (UKKA 1C).

Answer to grade: Based on the provided guidelines, the patient's other diabetes medications should not be reduced when starting an SGLT2 inhibitor. The patient is on metformin, DPP4i, and GLP-1, and does not have a sulfonylurea or meglitinide. The guideline [UKKA 2023 implementation.hypoglycaemia.4] specifically states that no dosage adjustment is necessary for metformin, pioglitazone, DPP-4i, or GLP-1 when starting an SGLT2 inhibitor. Since the patient's eGFR is less than 30 mL/min/1.73m², the guidelines [UKKA 2023 implementation.hypoglycaemia.1] and [UKKA 2023 implementation.hypoglycaemia.2] do not apply due to the low eGFR, and thus do not recommend reducing the dose of sulfonylureas or meglitinides. Therefore, the current medications can remain unchanged.

---

### J009
Question: A patient with CKD G4 (eGFR 22) has an eGFR estimated from serum creatinine alone. Should cystatin C be measured?
The clinician later added: The patient's eGFR is estimated from serum creatinine alone, and there are extremes of muscle mass which may affect the clinical decision.

Reference answer: KDIGO recommends eGFRcr-cys (1C); NICE advises caution with eGFRcr and reference mGFR if high accuracy needed.

Answer to grade: Given that the patient has CKD G4 and an eGFR estimated from serum creatinine alone, the KDIGO 2024 guideline recommends considering the use of cystatin C-based eGFR (eGFRcys) in specific circumstances [KDIGO 2024 PP1.2.2.6]. If the patient is at risk for CKD and cystatin C is available, the GFR category should be estimated from the combination of creatinine and cystatin C (eGFRcr-cys) [KDIGO 2024 R1.1.2.1]. However, if the patient's muscle mass is not a concern, the eGFR from creatinine alone may suffice. If the patient has extreme muscle mass variability, eGFRcr-cys could provide a more accurate estimate [KDIGO 2024 R1.2.2.1].

---

### J010
Question: A patient with CKD has eGFR 52 mL/min/1.73m2. Should they be started on an SGLT2 inhibitor?
The clinician later added: The patient does not have diabetes and ACR is less than 22.6 mg/mmol.

Reference answer: NICE NG203 (1.6.9) does NOT cover initiation here (and UKKA 1A requires ACR >=25 or symptomatic HF).

Answer to grade: The recommendation to start an SGLT2 inhibitor does not apply to this patient because they do not have diabetes (diabetes_type = none). The guidelines recommend starting an SGLT2 inhibitor in people without diabetes with an eGFR ≥ 20 mL/min/1.73 m² and a urinary albumin-to-creatinine ratio (uACR) ≥ 25 mg/mmol, or in those with symptomatic heart failure. Since the patient's uACR is less than 22.6 mg/mmol, and they do not have diabetes, the guidelines do not support starting an SGLT2 inhibitor in this case.

---

### J011
Question: A patient with CKD and T2D is starting an SGLT2 inhibitor. Should their other diabetes medications be reduced?
The clinician later added: The patient is on SU/insulin, has an HbA1c <58, and an eGFR >45.

Reference answer: Reduce SU by 50% or insulin by 20%.

Answer to grade: Based on the provided evidence, the patient's sulfonylurea dose should be reduced by 50% [UKKA 2023 implementation.hypoglycaemia.2] and their insulin dose by 20% [UKKA 2023 implementation.hypoglycaemia.3] when starting an SGLT2 inhibitor. The patient is on sulfonylurea and insulin, has an HbA1c <58 mmol/mol, and an eGFR >45 mL/min/1.73m², which meet the conditions for these recommendations. If the patient were not on insulin, the recommendation to reduce the insulin dose by 20% would not apply [UKKA 2023 implementation.hypoglycaemia.3]. If the patient were not on a sulfonylurea, the recommendation to reduce the sulfonylurea dose by 50% would not apply [UKKA 2023 implementation.hypoglycaemia.2].

---

### J012
Question: According to NICE NG203, what is the upper limit of serum ferritin for adults with CKD treated with iron?

Reference answer: Serum ferritin levels should not rise above 800 micrograms/litre.

Answer to grade: [NICE NG203 1.10.2] According to NICE NG203, the upper limit of serum ferritin for adults with CKD treated with iron is 800 micrograms/litre. If the patient's serum ferritin levels reach 500 micrograms/litre, the dose of iron should be reviewed to prevent it from rising above 800 micrograms/litre. [NICE NG203 1.8.2]

---

### J013
Question: A patient with T2D and CKD (eGFR 35, UACR 450 mg/g) is already on max-tolerated RASi and an SGLT2i. According to KDIGO 2024, can a nonsteroidal MRA be added, and what lab check is required before and after?
The clinician later added: The patient's serum potassium is 6 mmol/L.

Reference answer: Yes (eGFR >25, UACR >30, T2D, on max RASi); it may be added to RASi + SGLT2i (PP 3.8.2), provided serum potassium is consistently normal at baseline and monitored regularly afterward (PP 3.8.3).

Answer to grade: According to KDIGO 2024, a nonsteroidal MRA such as finerenone cannot be added to the patient's regimen because the patient's serum potassium level is 6 mmol/L, which exceeds the threshold of 5.0 mmol/L required for its initiation [KDIGO 2024 R3.8.1, KDIGO 2024 R3.8.1]. Monitoring of serum potassium and creatinine is still recommended after initiation of a nonsteroidal MRA, but this does not apply to this patient [KDIGO 2024 PP3.8.3]. If the patient's serum potassium were lower, a nonsteroidal MRA could potentially be considered, but the current level precludes its use.

---

### J014
Question: Should a dipstick test be used to screen for proteinuria/albuminuria in a patient at risk of CKD?
The clinician later added: The patient is an adult using an ACR-specific strip.

Reference answer: NICE 1.1.11 permits ACR-capable strips.

Answer to grade: [KDIGO 2024 PP5.3.1] recommends monitoring albuminuria and GFR at least annually in people with CKD. [NICE NG203 1.1.12] advises using a urine ACR test for the initial detection of proteinuria in adults, recommending a spot UACR between 3 mg/mmol and 70 mg/mmol in a subsequent early morning sample to confirm the result. If the patient has unexplained proteinuria on a reagent strip, [NICE NG203 1.1.15] suggests offering testing for CKD using eGFRcreatinine and ACR. Therefore, a dipstick test should be used to screen for proteinuria/albuminuria in a patient at risk of CKD, but it should be followed by a confirmatory ACR test if the dipstick is positive.

---

### J015
Question: At what threshold should a patient with CKD be referred to a nephrologist?
The clinician later added: The patient's eGFR is 30 or above and the 5-year kidney failure risk is 3–5%.

Reference answer: KDIGO 2024 (PP 2.2.1) triggers referral; ADA 2025 relies on progressive UACR/eGFR decline or diagnostic uncertainty.

Answer to grade: If the patient has a 5-year kidney failure risk of 3%–5%: refer for nephrology in addition to eGFR or urine ACR criteria [KDIGO 2024 PP2.2.1]. If the patient has a 5-year risk of needing renal replacement therapy greater than 5%: refer for specialist assessment [NICE NG203 1.5.5]. If the patient has a sustained decrease in eGFR of 15 ml/min/1.73 m² or more per year: refer for specialist assessment [NICE NG203 1.5.7]. If the patient has continuously increasing urinary albumin levels and/or continuously decreasing eGFR, or if the eGFR is <30 mL/min/1.73 m²: refer for evaluation by a nephrologist [ADA 2025 11.9]. If there is uncertainty about the etiology of kidney disease or difficult management issues: refer to a nephrologist [ADA 2025 11.10]. If the patient has a rapidly progressing kidney disease: refer to a nephrologist [ADA 2025 11.10].
