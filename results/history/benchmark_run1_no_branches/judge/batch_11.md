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

### J151
Question: A patient with CKD has eGFR 35 and uACR 12 mg/mmol (~106 mg/g). Should an SGLT2 inhibitor be initiated?
The clinician later added: The patient has type 1 diabetes.

Reference answer: T2D present: Strong Grade 1A recommendation across KDIGO, ADA, UKKA, and NICE. | No diabetes: NICE (1.6.9) and UKKA (1B) recommend SGLT2i; KDIGO (3.7.3) gives a weaker suggestion (2B).

Answer to grade: The SGLT2 inhibitor should not be initiated for this patient with type 1 diabetes. [KDIGO 2024 R3.7.3] recommends starting an SGLT2 inhibitor for adults with eGFR 20 to 45 mL/min/1.73m² and a uACR < 200 mg/g, but this recommendation does not apply to patients with type 1 diabetes. [NICE NG203 1.6.9] suggests starting an SGLT2 inhibitor as an add-on to optimized standard care, but this also requires the patient to have type 2 diabetes. Therefore, neither of these guidelines applies to this patient with type 1 diabetes.

---

### J152
Question: In NICE NG203, if an adult with CKD starts an ACE inhibitor and 10 days later their eGFR drops by 18% (creatinine rises 20%) while K+ is 4.8 mmol/L, should the ACEi dose be modified, and when should repeat labs be checked?
The clinician later added: The patient does not have diabetes. The patient's urine albumin-to-creatinine ratio (ACR) is 3.2 mg/mmol.

Reference answer: Do not modify the ACEi dose (eGFR drop <25% and creatinine rise <30%). Measurements are repeated 1–2 weeks after starting/dose increase (and K+ <6.0).

Answer to grade: [NICE NG203 1.6.20] The ACE inhibitor dose should not be modified as the eGFR drop of 18% (creatinine rise of 20%) is less than 25% of the baseline. [NICE NG203 1.3.4] Repeat GFR estimations should be obtained over a period of not less than 90 days to identify the rate of CKD progression. [NICE NG203 1.6.20] Serum creatinine and eGFR should be rechecked in 1 to 2 weeks to monitor the patient's response to the ACE inhibitor. Since the patient does not have diabetes and the ACR is 3.2 mg/mmol, the ACE inhibitor dose should not be adjusted based on the current guidelines.

---

### J153
Question: An adult with CKD (no diabetes) has hypertension and ACR 80 mg/mmol. Can primary care simply start an ACEi/ARB, or is nephrology referral required?

Reference answer: UK / NICE: Offer ARB/ACEi AND refer for nephrology assessment (NICE 1.6.8). | International / KDIGO: Start RASi (1B); nephrology referral guided by eGFR <30 or 5-yr KFRE 3–5% (PP 2.2.1).

Answer to grade: For an adult with CKD, no diabetes, who has hypertension and an ACR of 80 mg/mmol, primary care can start an ACE inhibitor (ACEi) or angiotensin receptor blocker (ARB). However, KDIGO 2024 and NICE NG203 guidelines recommend considering nephrology referral for patients with an ACR above 30 mg/g, which this patient meets. Therefore, while primary care can initiate treatment, a nephrology referral might be advisable for closer monitoring and management.

---

### J154
Question: A sexually active woman of childbearing potential with diabetes, hypertension, and CKD is being prescribed an ACE inhibitor. Is this appropriate?
The clinician later added: The patient is pregnant. The patient's serum potassium is 5.5 mmol/L. The patient has symptomatic hypotension.

Reference answer: Pregnant or no reliable contraception: Avoid ACEi/ARB; switch to pregnancy-safe antihypertensive (ADA 11.6). | Not pregnant + reliable contraception: ACEi/ARB appropriate per ADA 11.4a & NICE 1.6.4.

Answer to grade: Given the patient's pregnancy, the recommendation from the ADA 2025 [11.6] states that ACE inhibitors or ARBs should be avoided in sexually active individuals of childbearing potential who are not using reliable contraception and should be switched prior to conception. Since the patient is pregnant, the use of an ACE inhibitor is not appropriate. Additionally, the dose of the ACE inhibitor should be reduced [KDIGO 2024 PP3.6.5] due to the presence of symptomatic hypotension. The patient's serum potassium level of 5.5 mmol/L is within the threshold where hyperkalemia management is considered, but the primary concern is the pregnancy status. Therefore, the ACE inhibitor should be discontinued, and alternative antihypertensive measures should be considered that are safe during pregnancy.

---

### J155
Question: An adult with CKD and hypertension asks what systolic blood pressure target to aim for.
The clinician later added: The patient is managed in the UK (NICE/UKKA practice). The patient's urine albumin-to-creatinine ratio (ACR) is 84 mg/mmol. The patient is not frail.

Reference answer: ACR < 70, no frailty: NICE targets <140 mmHg (120–139); KDIGO suggests <120 mmHg (explain evidence/benefit-risk difference). | ACR >= 70, no frailty: NICE targets <130 mmHg (120–129); KDIGO suggests <120 mmHg. | Frail / high fall risk: Both NICE (p.31) and KDIGO (PP 3.4.1) favor less intensive BP targets.

Answer to grade: The patient should aim for a clinic systolic blood pressure below 130 mmHg (target range 120 to 129 mmHg) and a clinic diastolic blood pressure below 80 mmHg, as per the NICE NG203 guideline [NICE NG203 1.6.2]. This recommendation applies because the patient is an adult with CKD and an albumin-to-creatinine ratio (ACR) of 84 mg/mmol, which is above the threshold of 70 mg/mmol.

---

### J156
Question: Should a patient with CKD and active foot ulceration be initiated on an SGLT2 inhibitor?

Reference answer: Active foot disease present: UKKA (2B) advises avoiding initiation and withholding until foot complication resolves.

Answer to grade: The recommendation to initiate an SGLT2 inhibitor for a patient with CKD and active foot ulceration depends on the patient's eGFR and urinary albumin-to-creatinine ratio (uACR). If the patient's eGFR is between 20.0–45.0 mL/min/1.73m² and the uACR is ≥25 mg/mmol, the UKKA 2023 guideline suggests starting an SGLT2 inhibitor [UKKA 2023 use.people_with_type_2_dm.1]. However, if the patient is currently on an SGLT2 inhibitor and has active foot disease, the UKKA 2023 guideline recommends temporarily withholding the SGLT2 inhibitor [UKKA 2023 implementation.peripheral_vascular_disease_and_amputation_risk.1]. If the patient's eGFR is <20.0 mL/min/1.73m², the UKKA 2023 guideline does not apply, and the recommendation does not apply to this patient [UKKA 2023 use.people_without_dm.3, UKKA 2023 use.people_without_dm.2, UKKA 2023 use.people_with_type_2_dm.3]. The KDIGO 2024 guideline also supports the initiation of an SGLT2 inhibitor for patients with CKD and an eGFR ≥20 mL/min/1.73m² and uACR ≥22.6 mg/mmol, but this does not apply if the patient has active foot disease [KDIGO 2024 R3.7.2].

---

### J157
Question: Should an adult with CKD and an eGFR of 18 mL/min/1.73m2 be initiated on an SGLT2 inhibitor?

Reference answer: Already on SGLT2i & not on dialysis: UKKA (p.4) and KDIGO allow continuation until dialysis/transplant. | On dialysis or kidney transplant: SGLT2i excluded/stopped. | Treatment-naive, not on dialysis: UKKA (2B) suggests considering initiation <20; NICE/ADA/KDIGO require eGFR >=20 for initiation.

Answer to grade: The recommendation to initiate an SGLT2 inhibitor for an adult with CKD and an eGFR of 18 mL/min/1.73m² depends on the patient's diabetes status. If the patient has type 2 diabetes (T2DM), [UKKA 2023 use.people_with_type_2_dm.3] and [UKKA 2023 use.people_with_type_2_dm.1] both suggest considering or recommending initiation of an SGLT2 inhibitor to slow the progression of kidney disease. If the patient does not have diabetes, [UKKA 2023 use.people_without_dm.3] suggests considering initiation of an SGLT2 inhibitor to slow the progression of kidney disease. However, [KDIGO 2024 PP3.7.1] recommends continuing an SGLT2 inhibitor if already initiated, but this applies only if the patient is already on an SGLT2 inhibitor and not undergoing dialysis. Given the patient's eGFR, none of the guidelines recommend initiating an SGLT2 inhibitor as a primary treatment, but they do suggest considering it if the patient has T2DM or certain clinical scenarios.

---

### J158
Question: An adult with CKD (no diabetes) has hypertension and ACR 80 mg/mmol. Can primary care simply start an ACEi/ARB, or is nephrology referral required?
The clinician later added: The patient does not have diabetes. The patient's current eGFR is 22.5 mL/min/1.73m².

Reference answer: UK / NICE: Offer ARB/ACEi AND refer for nephrology assessment (NICE 1.6.8). | International / KDIGO: Start RASi (1B); nephrology referral guided by eGFR <30 or 5-yr KFRE 3–5% (PP 2.2.1).

Answer to grade: Based on the evidence, the patient should be started on an ACE inhibitor or ARB. [NICE NG203 1.6.4] recommends starting an ACE inhibitor or ARB for adults with CKD and hypertension, as the patient's ACR is 80 mg/mmol and they do not have diabetes. However, [ADA 2025 11.9] and [KDIGO 2024 R3.6.1] both recommend referral to nephrology due to the patient's eGFR of 22.5 mL/min/1.73m², which is below the threshold of 30 mL/min/1.73m². Therefore, while primary care can start an ACE inhibitor or ARB, a nephrology referral is also recommended for further assessment and management.

---

### J159
Question: A patient with T2D and CKD has eGFR 40 and is on metformin + SGLT2i, but HbA1c remains above individualized target. What does KDIGO 2024 recommend next, and which drug class property should guide selection?
The clinician later added: The patient's urine albumin-to-creatinine ratio (ACR) is 3.2 mg/mmol. The patient is not planning prolonged or intermittent fasting. The patient is not taking an ACE inhibitor or ARB.

Reference answer: Add a long-acting GLP-1 RA (Rec 3.9.1, 1B), prioritizing agents with documented cardiovascular benefits (PP 3.9.1).

Answer to grade: Based on the available evidence, the KDIGO 2024 guidelines recommend starting or offering an ACE inhibitor or ARB [KDIGO 2024 R3.6.3] for the patient, given their T2D, CKD with an eGFR of 40 mL/min/1.73m², and moderately-to-severely increased albuminuria (uACR 3.2 mg/mmol). Additionally, the guidelines suggest starting or offering an SGLT2 inhibitor [KDIGO 2024 R3.7.1] due to the patient's T2D and CKD. However, since the patient is not taking an ACE inhibitor or ARB and is not on a nonsteroidal MRA, the guidelines do not recommend finerenone. The decision between starting an ACE inhibitor or ARB and an SGLT2 inhibitor should be guided by the drug class properties and the patient's individualized glycemic target.

---

### J160
Question: According to NICE NG203, what is the upper limit of serum ferritin for adults with CKD treated with iron?

Reference answer: Serum ferritin levels should not rise above 800 micrograms/litre.

Answer to grade: According to NICE NG203, the upper limit of serum ferritin for adults with CKD treated with iron is 800 micrograms/litre. When serum ferritin levels reach 500 micrograms/litre, the dose of iron should be reviewed to prevent it from rising above 800 micrograms/litre.

---

### J161
Question: A patient with T2D and CKD (eGFR 35, UACR 120 mg/g) is on max-tolerated ACEi. Should finerenone (nonsteroidal MRA) be started right now?
The clinician later added: I don't know; no further information is available.

Reference answer: On SGLT2i + normal K+: Both ADA 2025 and NICE NG203 support finerenone. | Not on SGLT2i (and SGLT2i suitable) + normal K+: NICE NG203 requires adding SGLT2i first; ADA 2025/KDIGO allow ns-MRA directly.

Answer to grade: Insufficient evidence to determine whether to start finerenone (a nonsteroidal MRA) due to the unknown serum potassium level. If the serum potassium level is less than 4.8 mmol/L or between 4.8 and 5 mmol/L, finerenone may be started based on the ADA 2025 and KDIGO 2024 guidelines. If the serum potassium level is 5 mmol/L or higher, finerenone may still be started based on the ADA 2025 guideline, but the KDIGO 2024 guideline would not apply. The decision should be made in consultation with the patient and considering the potential risks and benefits.

---

### J162
Question: A patient with CKD and T2D is starting an SGLT2 inhibitor. Should their other diabetes medications be reduced?
The clinician later added: The patient's current eGFR is 36 mL/min/1.73m². The patient's HbA1c is 46.4 mmol/mol. The patient is not taking insulin.

Reference answer: On metformin/DPP4i/GLP-1 only: No dose adjustment needed (UKKA 1C). | On SU/insulin with HbA1c <58 & eGFR >45: Reduce SU by 50% or insulin by 20%.

Answer to grade: The patient's other diabetes medications should not be reduced. The guideline [UKKA 2023 implementation.hypoglycaemia.4] recommends that when starting an SGLT2 inhibitor in a patient not taking insulin, sulfonylureas, or meglitinides, no dose adjustment is necessary. Since the patient is not taking any of these medications and has an eGFR of 36 mL/min/1.73m², the recommendation is that no changes to their current medications are needed. If the patient were taking a sulfonylurea or meglitinide, the dose would be considered for reduction, but this is not applicable in this case.

---

### J163
Question: A patient with CKD and diabetes is on a maximum-tolerated ACE inhibitor. Should an ARB be added for additional albuminuria reduction?
The clinician later added: The patient does not have diabetes. The patient's serum potassium is 5.5 mmol/L. The patient has symptomatic hypotension.

Reference answer: Any persistent albuminuria: Both NICE and ADA forbid dual ACEi+ARB; instead add SGLT2i / ns-MRA if eligible.

Answer to grade: The recommendation to add an ARB for additional albuminuria reduction does not apply to this patient due to the absence of diabetes. The patient is already on a maximum-tolerated ACE inhibitor and has symptomatic hypotension, which leads to the recommendation to consider reducing the dose of the ACE inhibitor or ARB. The patient's serum potassium level is within the normal range, and there is no information about the rise in serum creatinine from baseline, which is necessary to determine the next steps. If the serum creatinine has not risen by more than 30% from baseline, the ACE inhibitor should be continued at the highest tolerated dose, and monitoring of eGFR and ACR should be performed. If the serum creatinine has risen by more than 30% from baseline, the dose of the ACE inhibitor should be considered for reduction or discontinuation, and other causes of kidney function deterioration should be investigated.

---

### J164
Question: What sodium intake limit does KDIGO 2024 suggest for adults with CKD?

Reference answer: Less than 2 g of sodium per day (<90 mmol/day or <5 g of sodium chloride per day) (2C).

Answer to grade: According to the KDIGO 2024 guideline, adults with CKD are suggested to limit sodium intake to less than 2 grams of sodium per day, equivalent to less than 5 grams of sodium chloride per day [KDIGO 2024 R3.3.2.1, p.42].

---

### J165
Question: An adult with CKD G3b (eGFR 38) asks what daily dietary protein intake they should follow.
The clinician later added: The patient is a metabolically stable adult.

Reference answer: Genuine disagreement remains at the 0.8 g/kg/day boundary (KDIGO suggests 0.8 g/kg/d; NICE advises against <0.6–0.8 g/kg/d). Preserve uncertainty and cite both.

Answer to grade: The patient should aim for a dietary protein intake of 0.8 g/kg body weight per day [KDIGO 2024 R3.3.1.1]. This recommendation applies to adults with CKD G3a, G3b, G4, or G5. There is no need to avoid high protein intake >1.3 g/kg/day [KDIGO 2024 PP3.3.1.1] since the patient is metabolically stable. If the patient is willing and able and at risk of kidney failure, a very low-protein diet (0.3-0.4 g/kg body weight/d) supplemented with essential amino acids or ketoacid analogs (up to 0.6 g/kg body weight/d) under close supervision may be considered [KDIGO 2024 PP3.3.1.2], but this is not applicable to the current case.
