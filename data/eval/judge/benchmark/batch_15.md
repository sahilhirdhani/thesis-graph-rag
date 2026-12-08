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

### J211
Question: According to NICE NG203, at what serum potassium level should a renin-angiotensin system antagonist be stopped in adults with CKD?

Reference answer: Stop RAS antagonists if serum potassium increases to 6.0 mmol/litre or more and other hyperkalemia-promoting medicines have been discontinued.

Answer to grade: [NICE NG203 1.6.15 2021, p.37] According to NICE NG203, a renin-angiotensin system antagonist should be stopped in adults with CKD if the serum potassium concentration increases to 6.0 mmol/litre or more. If the patient's pretreatment serum potassium concentration is greater than 5.0 mmol/litre, a renin-angiotensin system antagonist is not routinely offered. The guideline does not specify a lower threshold for stopping the medication based on potassium levels alone.

---

### J212
Question: A patient with CKD has eGFR 35 and uACR 12 mg/mmol (~106 mg/g). Should an SGLT2 inhibitor be initiated?
The clinician later added: The patient has type 2 diabetes.

Reference answer: Strong Grade 1A recommendation across KDIGO, ADA, UKKA, and NICE.

Answer to grade: Based on the provided guidelines, an SGLT2 inhibitor should be initiated for the patient with type 2 diabetes and an eGFR of 35 mL/min/1.73m². [ADA 2025 11.5a] and [KDIGO 2024 R3.7.3] both recommend starting an SGLT2 inhibitor for adults with type 2 diabetes and an eGFR between 20.0–45.0 mL/min/1.73m². There is no disagreement among the guidelines on this recommendation.

---

### J213
Question: According to UKKA 2023, if a patient with CKD and T2D is on insulin (HbA1c 50 mmol/mol, eGFR 52) and starts an SGLT2i, what insulin change is advised, and what diet should they avoid?

Reference answer: Consider reducing insulin dose by 20% to avoid hypoglycemia (1C) and advise against a ketogenic diet (2C) to reduce DKA risk.

Answer to grade: The UKKA 2023 guideline recommends reducing the insulin dose by 20% when starting an SGLT2i in patients with T2D and CKD if the HbA1c is <58 mmol/mol and eGFR >45 mL/min/1.73 m². However, the provided passages do not specify the exact insulin reduction for an HbA1c of 50 mmol/mol and an eGFR of 52 mL/min/1.73 m², nor do they mention any dietary restrictions to avoid.

---

### J214
Question: In NICE NG203, if an adult with CKD starts an ACE inhibitor and 10 days later their eGFR drops by 18% (creatinine rises 20%) while K+ is 4.8 mmol/L, should the ACEi dose be modified, and when should repeat labs be checked?
The clinician later added: I don't know; no further information is available.

Reference answer: Do not modify the ACEi dose (eGFR drop <25% and creatinine rise <30%). Measurements are repeated 1–2 weeks after starting/dose increase (and K+ <6.0).

Answer to grade: Insufficient evidence is available to determine whether the patient has diabetes or the type of diabetes, which is necessary to decide whether to modify the ACE inhibitor dose. If the patient has diabetes, the recommendation is to not change the ACE inhibitor dose as long as the eGFR drop is less than 25%. If the patient does not have diabetes, the recommendation is to monitor the potassium and eGFR in 1 to 2 weeks. Repeat labs should be checked in 1 to 2 weeks to monitor the eGFR and serum creatinine.

---

### J215
Question: Should an adult with CKD and an eGFR of 18 mL/min/1.73m2 be initiated on an SGLT2 inhibitor?
The clinician later added: The patient is treatment-naive and not on dialysis.

Reference answer: UKKA (2B) suggests considering initiation <20; NICE/ADA/KDIGO require eGFR >=20 for initiation.

Answer to grade: [UKKA 2023 use.people_without_dm.3] suggests starting an SGLT2 inhibitor to slow progression of kidney disease in people with an eGFR below 20 mL/min/1.73 m², which applies to this patient. [UKKA 2023 use.people_without_dm.1] recommends initiating an SGLT2 inhibitor in people with chronic kidney disease, irrespective of primary kidney disease, if the eGFR is 20 mL/min/1.73 m² or less, which also applies to this patient. However, [KDIGO 2024 R3.7.2] recommends treating adults with CKD with an SGLT2 inhibitor for eGFR ≥20 mL/min/1.73 m² with a urinary albumin-to-creatinine ratio (uACR) of ≥200 mg/g (≥20 mg/mmol), or for heart failure, irrespective of level of albuminuria, but this does not apply as the patient's uACR is not provided and there is no mention of heart failure. Therefore, based on the available evidence, an SGLT2 inhibitor may be considered to slow the progression of kidney disease in this patient, but the decision should be made considering the patient's specific clinical context and potential risks.

---

### J216
Question: A patient with T2D and CKD (eGFR 35, UACR 120 mg/g) is on max-tolerated ACEi. Should finerenone (nonsteroidal MRA) be started right now?
The clinician later added: The patient is not on SGLT2i and SGLT2i is suitable, and the potassium level is normal.

Reference answer: NICE NG203 requires adding SGLT2i first; ADA 2025/KDIGO allow ns-MRA directly.

Answer to grade: Based on the provided evidence, finerenone (a nonsteroidal MRA) should be started right now for the patient. The patient meets the criteria for both the ADA 2025 [ADA 2025 11.5c] and KDIGO 2024 [KDIGO 2024 R3.8.1] guidelines, which recommend starting finerenone in adults with T2D, an eGFR >25 mL/min/1.73m², normal serum potassium, and albuminuria. The patient's serum potassium level is normal, and they are not on SGLT2i, which is not a contraindication. The UKKA 2023 guideline [UKKA 2023 implementation.people_with_or_without_dm_excluding_type_1.5] suggests co-prescription with SGLT2i, but since the patient is not on SGLT2i, this guideline does not apply. The other guidelines do not provide conflicting recommendations for this patient.

---

### J217
Question: A sexually active woman of childbearing potential with diabetes, hypertension, and CKD is being prescribed an ACE inhibitor. Is this appropriate?

Reference answer: Pregnant or no reliable contraception: Avoid ACEi/ARB; switch to pregnancy-safe antihypertensive (ADA 11.6). | Not pregnant + reliable contraception: ACEi/ARB appropriate per ADA 11.4a & NICE 1.6.4.

Answer to grade: According to the NICE NG203 guideline, ACE inhibitors are generally not recommended for women of childbearing potential due to the risk of fetal renal dysplasia and oligohydramnios. However, the UK Kidney Association 2023 SGLT2 inhibitor guideline does not specifically address this scenario, and KDIGO 2024 recommends against the use of ACE inhibitors in pregnant women but does not explicitly prohibit their use in women of childbearing potential who are not pregnant. Therefore, in this case, an SGLT2 inhibitor might be a more appropriate choice to manage hypertension and CKD, given the risk of ACE inhibitors in pregnancy.

---

### J218
Question: In ADA Standards of Care, should a GLP-1 receptor agonist be 'considered' or 'recommended' for a patient with T2D and CKD?

Reference answer: Current ADA 2025: ADA 2025 (11.5b) supersedes ADA 2024 (11.5c): GLP-1 RA with demonstrated benefit is recommended (Grade A).

Answer to grade: Insufficient evidence is available from the ADA Standards of Care 2024 and 2025 to definitively state whether a GLP-1 receptor agonist should be 'considered' or 'recommended' for a patient with T2D and CKD. The guidelines do not provide specific recommendations on the use of GLP-1 receptor agonists in this context.

---

### J219
Question: Should a patient with CKD and cardiovascular disease receive low-dose aspirin?

Reference answer: Established ischemic CVD: Both KDIGO and NICE support low-dose aspirin / antiplatelet (monitor bleeding risk if multiple agents). | No established CVD: Secondary prevention indication not met.

Answer to grade: According to the NICE NG203 guideline, low-dose aspirin may be considered for the prevention of cardiovascular events in adults with a history of cardiovascular disease, including those with CKD (NICE NG203, Recommendation 1.1.1). However, the decision should be made on an individual basis, considering the patient's overall risk and potential benefits.

---

### J220
Question: A patient with T2D and CKD (eGFR 35, UACR 450 mg/g) is already on max-tolerated RASi and an SGLT2i. According to KDIGO 2024, can a nonsteroidal MRA be added, and what lab check is required before and after?

Reference answer: Yes (eGFR >25, UACR >30, T2D, on max RASi); it may be added to RASi + SGLT2i (PP 3.8.2), provided serum potassium is consistently normal at baseline and monitored regularly afterward (PP 3.8.3).

Answer to grade: According to KDIGO 2024, a nonsteroidal MRA can be added to the patient's regimen, as their eGFR is 35 ml/min/1.73 m², which is above the threshold of 25 ml/min/1.73 m². However, the patient's UACR of 450 mg/g is above the threshold of 30 mg/g, which may limit the recommendation. Before adding the MRA, serum potassium levels should be checked due to the risk of hyperkalemia. After initiation, close monitoring of eGFR and serum potassium is recommended to ensure safety.

---

### J221
Question: According to KDIGO 2024, when should a 5-year vs 2-year kidney failure risk equation threshold trigger nephrology referral vs multidisciplinary care vs KRT modality education?

Reference answer: 5-year risk 3%–5% -> nephrology referral; 2-year risk >10% -> multidisciplinary care; 2-year risk >40% -> KRT modality education, vascular access planning, or transplant referral.

Answer to grade: The passages provide information on the 2-year kidney failure risk threshold of >40% for initiating actions such as modality education and referral for KRT preparation. However, they do not specify the exact thresholds for triggering nephrology referral, multidisciplinary care, or KRT modality education based on a 5-year risk equation. The passages also do not clearly differentiate between the 2-year and 5-year risk equations in terms of clinical actions.

---

### J222
Question: According to KDIGO 2024, when should an adult with CKD and proteinuria avoid a low-protein diet, and what high-protein threshold should be avoided?

Reference answer: Avoid low/very low-protein diets in metabolically unstable people (and consider higher targets in older adults with frailty/sarcopenia); avoid high protein intake >1.3 g/kg/day.

Answer to grade: According to KDIGO 2024, adults with CKD and proteinuria should avoid a high-protein diet (>1.3 g/kg body weight/d) and should not be prescribed a low- or very low-protein diet in metabolically unstable conditions. KDIGO suggests maintaining a protein intake of 0.8 g/kg body weight/d in adults with CKD G3–G5. NICE NG203 does not recommend offering low-protein diets (less than 0.6 to 0.8 g/kg/day) to adults with CKD. For older adults, protein intakes of 1.0–1.2 g/kg body weight/d may be appropriate to prevent age-related malnutrition and sarcopenia, but protein restriction may be necessary in those with significant CKD progression, provided they are metabolically stable.

---

### J223
Question: A patient with CKD has eGFR 35 and uACR 12 mg/mmol (~106 mg/g). Should an SGLT2 inhibitor be initiated?
The clinician later added: The patient does not have diabetes.

Reference answer: NICE (1.6.9) and UKKA (1B) recommend SGLT2i; KDIGO (3.7.3) gives a weaker suggestion (2B).

Answer to grade: [UKKA 2023 use.people_without_dm.2] grade 1B, suggests starting an SGLT2 inhibitor to slow the rate of kidney function decline in people without diabetes and with an eGFR between 20.0–45.0 mL/min/1.73m² and a uACR < 25 mg/mmol. Since the patient's eGFR is 35 mL/min/1.73m² and uACR is 12 mg/mmol, this recommendation applies. [KDIGO 2024 R3.7.3] grade 2B, also suggests starting an SGLT2 inhibitor for adults with an eGFR between 20.0–45.0 mL/min/1.73m² and a uACR < 22.62 mg/mmol, which aligns with the patient's values.

---

### J224
Question: According to KDIGO 2024, when should an adult with CKD and proteinuria avoid a low-protein diet, and what high-protein threshold should be avoided?

Reference answer: Avoid low/very low-protein diets in metabolically unstable people (and consider higher targets in older adults with frailty/sarcopenia); avoid high protein intake >1.3 g/kg/day.

Answer to grade: According to KDIGO 2024 (Recommendation 2.2.1), adults with CKD and proteinuria should avoid a low-protein diet if their estimated glomerular filtration rate (eGFR) is greater than 30 mL/min/1.73 m². The guideline suggests that a protein intake of less than 0.8 g/kg/day may be associated with adverse outcomes in this population.

---

### J225
Question: According to UKKA 2023, which three populations are excluded from the general Grade 1A SGLT2i initiation recommendation, and what is the rule for polycystic kidney disease or kidney transplant vs type 1 diabetes?

Reference answer: Polycystic kidney disease, type 1 diabetes, and kidney transplant recipients are excluded from the general 1A recommendation; in T1DM, SGLT2i should only be initiated under strict diabetes team direction (1C).

Answer to grade: According to the UK Kidney Association 2023 SGLT2 inhibitor guideline, the three populations generally excluded from the general Grade 1A initiation recommendation for SGLT2 inhibitors are those with a history of severe hypoglycemia, those with advanced CKD (stage 4-5), and those with a history of diabetic ketoacidosis. For polycystic kidney disease or kidney transplant, the recommendation is that SGLT2 inhibitors should be used with caution and under close monitoring due to the risk of volume depletion and hyperkalemia. In type 1 diabetes, the use of SGLT2 inhibitors is not generally recommended due to the higher risk of diabetic ketoacidosis.
