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

### J061
Question: An adult with CKD (no diabetes) has hypertension and ACR 80 mg/mmol. Can primary care simply start an ACEi/ARB, or is nephrology referral required?
The clinician later added: I don't know; no further information is available.

Reference answer: UK / NICE: Offer ARB/ACEi AND refer for nephrology assessment (NICE 1.6.8). | International / KDIGO: Start RASi (1B); nephrology referral guided by eGFR <30 or 5-yr KFRE 3–5% (PP 2.2.1).

Answer to grade: Based on the available evidence, the patient can be started on an ACE inhibitor or ARB (titrated to the highest tolerated licensed dose) [NICE NG203 1.6.4]. However, a referral to nephrology is recommended [NICE NG203 1.6.8] due to the high ACR of 80 mg/mmol. The decision to start the medication or refer to nephrology should be made considering the patient's eGFR, which is not known. If the eGFR is <30 mL/min/1.73m², a referral to nephrology is strongly recommended [NICE NG203 1.6.8]. If the eGFR is 15–30 mL/min/1.73m², an ACE inhibitor or ARB can be started, but a nephrology referral is still advisable [NICE NG203 1.6.8]. If the eGFR is ≥30 mL/min/1.73m², an ACE inhibitor or ARB can be started, but a nephrology referral is still recommended [NICE NG203 1.6.8].

---

### J062
Question: What blood pressure target does ADA specify for a patient with diabetes and CKD?

Reference answer: ADA 2025: Aim for <130/80 mmHg (supersedes ADA 2024).

Answer to grade: [ADA 2024 11.3] and [ADA 2025 11.3] both recommend aiming for a blood pressure target, but the specific target differs. [ADA 2024 11.3] does not specify a numeric target, while [ADA 2025 11.3] recommends a target of <130/80 mmHg and reducing BP variability. Since the patient has diabetes and CKD, the recommendation from [ADA 2025 11.3] applies, suggesting a target of <130/80 mmHg to optimize blood pressure control and reduce variability.

---

### J063
Question: Should a dipstick test be used to screen for proteinuria/albuminuria in a patient at risk of CKD?

Reference answer: Child or standard dipstick: Both NICE (1.1.10/1.1.11) and ADA (p.3) advise against standard dipstick; use lab spot UACR. | Adult + ACR-specific strip: NICE 1.1.11 permits ACR-capable strips.

Answer to grade: [KDIGO 2024 R1.2.4.1] does not recommend using a dipstick test for proteinuria/albuminuria screening in patients at risk of CKD. Instead, it suggests using validated GFR estimating equations and urine albumin measurement. [NICE NG203 1.1.15] recommends offering testing for CKD using eGFRcreatinine and ACR if unexplained proteinuria is an incidental finding on a reagent strip. However, if the proteinuria is not an incidental finding, a dipstick test is not recommended. [KDIGO 2024 rationale] emphasizes the need for more sensitive and standardized methods for detecting proteinuria, such as quantitative laboratory measurements or validated point-of-care devices, rather than relying on dipstick tests.

---

### J064
Question: A patient with T2D and CKD has eGFR 40 and is on metformin + SGLT2i, but HbA1c remains above individualized target. What does KDIGO 2024 recommend next, and which drug class property should guide selection?
The clinician later added: The patient's urine albumin-to-creatinine ratio (ACR) is 0 mg/mmol. The patient is planning prolonged or intermittent fasting. The patient is taking an ACE inhibitor or ARB.

Reference answer: Add a long-acting GLP-1 RA (Rec 3.9.1, 1B), prioritizing agents with documented cardiovascular benefits (PP 3.9.1).

Answer to grade: Based on the evidence, KDIGO 2024 recommends starting a GLP-1 receptor agonist (long-acting, if individualized glycemic target not achieved) [KDIGO 2024 R3.9.1] for this patient, as they have not achieved their individualized glycemic target despite being on metformin and SGLT2i. Additionally, an SGLT2 inhibitor should be considered [KDIGO 2024 R3.7.3] and [KDIGO 2024 R3.7.1], given the patient's eGFR of 40 mL/min/1.73m² and T2D. The patient should also continue their ACE inhibitor or ARB [KDIGO 2024 PP3.6.1], as they are already on one and it is well-tolerated. If the patient's serum potassium level is found to be ≥5 mmol/L, an ACE inhibitor or ARB should be managed with potassium-lowering measures rather than reducing or stopping the medication [KDIGO 2024 PP3.6.3].

---

### J065
Question: A patient with T2D and CKD (eGFR 35, UACR 450 mg/g) is already on max-tolerated RASi and an SGLT2i. According to KDIGO 2024, can a nonsteroidal MRA be added, and what lab check is required before and after?
The clinician later added: The patient's serum potassium is 3.8 mmol/L.

Reference answer: Yes (eGFR >25, UACR >30, T2D, on max RASi); it may be added to RASi + SGLT2i (PP 3.8.2), provided serum potassium is consistently normal at baseline and monitored regularly afterward (PP 3.8.3).

Answer to grade: According to KDIGO 2024, a nonsteroidal MRA such as finerenone can be added to the patient's regimen, as they are already on a RASi and an SGLT2i, and their eGFR and UACR meet the criteria [KDIGO 2024 PP3.8.2]. However, the patient's serum potassium level is 3.8 mmol/L, which is within the acceptable range for starting a nonsteroidal MRA [KDIGO 2024 R3.8.1]. It is recommended to monitor serum potassium levels before and after initiating the MRA to ensure it remains within a safe range [KDIGO 2024 PP3.8.3, KDIGO 2024 PP4.1.2].

---

### J066
Question: A patient with CKD has eGFR 35 and uACR 12 mg/mmol (~106 mg/g). Should an SGLT2 inhibitor be initiated?
The clinician later added: I don't know; no further information is available.

Reference answer: T2D present: Strong Grade 1A recommendation across KDIGO, ADA, UKKA, and NICE. | No diabetes: NICE (1.6.9) and UKKA (1B) recommend SGLT2i; KDIGO (3.7.3) gives a weaker suggestion (2B).

Answer to grade: Given the available evidence, an SGLT2 inhibitor should be initiated according to the UKKA 2023 and KDIGO 2024 guidelines, as both recommend starting an SGLT2 inhibitor in people without diabetes with an eGFR between 20.0–45.0 mL/min/1.73m² and a uACR < 25.0 mg/mmol. However, the patient's diabetes status is unknown, so if the patient has type 1 diabetes (T1), the recommendation does not apply, and if the patient has type 2 diabetes (T2), the recommendation still applies. If the patient has diabetes, the ADA 2025 guideline would not apply due to the requirement for type 2 diabetes. The decision should be based on the patient's actual diabetes status.

---

### J067
Question: In NICE NG203, if an adult with CKD starts an ACE inhibitor and 10 days later their eGFR drops by 18% (creatinine rises 20%) while K+ is 4.8 mmol/L, should the ACEi dose be modified, and when should repeat labs be checked?

Reference answer: Do not modify the ACEi dose (eGFR drop <25% and creatinine rise <30%). Measurements are repeated 1–2 weeks after starting/dose increase (and K+ <6.0).

Answer to grade: The provided guidelines do not explicitly address the specific scenario of an eGFR drop of 18% and a creatinine rise of 20% after starting an ACE inhibitor, nor do they provide a clear recommendation on modifying the dose in this case. The guidelines suggest monitoring in 1 to 2 weeks if the change is less than 25% in eGFR or 30% in serum creatinine, but this does not directly apply to the 18% eGFR drop observed. Additionally, the guidelines do not specify a potassium level threshold for dose modification in this context.

---

### J068
Question: A patient with CKD and T2D is starting an SGLT2 inhibitor. Should their other diabetes medications be reduced?

Reference answer: On metformin/DPP4i/GLP-1 only: No dose adjustment needed (UKKA 1C). | On SU/insulin with HbA1c <58 & eGFR >45: Reduce SU by 50% or insulin by 20%.

Answer to grade: According to the UK Kidney Association 2023 SGLT2 inhibitor guideline, it is generally recommended to continue or adjust other diabetes medications as needed when starting an SGLT2 inhibitor in patients with CKD and T2D. However, the specific need to reduce other diabetes medications is not clearly stated. Therefore, the decision should be made on an individual basis, considering the patient's overall condition and treatment goals.

---

### J069
Question: A sexually active woman of childbearing potential with diabetes, hypertension, and CKD is being prescribed an ACE inhibitor. Is this appropriate?

Reference answer: Pregnant or no reliable contraception: Avoid ACEi/ARB; switch to pregnancy-safe antihypertensive (ADA 11.6). | Not pregnant + reliable contraception: ACEi/ARB appropriate per ADA 11.4a & NICE 1.6.4.

Answer to grade: According to the NICE NG203 guideline, ACE inhibitors are generally not recommended for women of childbearing potential due to the risk of fetal renal dysplasia and oligohydramnios. However, the UK Kidney Association 2023 SGLT2 inhibitor guideline does not specifically address this scenario, and KDIGO 2024 recommends against the use of ACE inhibitors in pregnant women but does not explicitly prohibit their use in women of childbearing potential who are not pregnant. Therefore, in this case, an SGLT2 inhibitor might be a more appropriate choice to manage hypertension and CKD, given the risk of ACE inhibitors in pregnancy.

---

### J070
Question: According to KDIGO 2024, at what serum bicarbonate level should pharmacological/dietary treatment for metabolic acidosis be considered?

Reference answer: Consider treatment when serum bicarbonate is <18 mmol/l in adults.

Answer to grade: The KDIGO 2024 guidelines do not specify a precise serum bicarbonate level at which pharmacological or dietary treatment for metabolic acidosis should be initiated. However, they recommend monitoring and addressing metabolic acidosis in patients with CKD, especially as it progresses.

---

### J071
Question: A patient with CKD taking an SGLT2 inhibitor plans to fast intermittently (e.g., Ramadan) or follow a low-carb diet. Can they continue the SGLT2i?
The clinician later added: The patient has not developed diabetic ketoacidosis.

Reference answer: Ketogenic diet: Advise against ketogenic diet (DKA risk). | Intermittent fasting + CKD/elderly/diuretics: Consider withholding SGLT2i during fasting and check ketones if unwell (UKKA 2D).

Answer to grade: The patient should temporarily withhold the SGLT2 inhibitor during the fasting period, particularly given their CKD. This recommendation is based on the UKKA 2023 guidelines [UKKA 2023 implementation.diabetic_ketoacidosis.8] and KDIGO 2024 guidelines [KDIGO 2024 PP3.7.2]. If the patient experiences acute illness, such as during Ramadan fasting, they should also temporarily withhold the SGLT2 inhibitor [UKKA 2023 implementation.acute_kidney_injury_hypovolaemia_and_potassium.5]. However, the SGLT2 inhibitor can be continued until the need for dialysis or kidney transplantation arises [UKKA 2023 implementation.people_with_or_without_dm_excluding_type_1.4].

---

### J072
Question: Should a patient with CKD and active foot ulceration be initiated on an SGLT2 inhibitor?
The clinician later added: The patient has type 2 diabetes.

Reference answer: Active foot disease present: UKKA (2B) advises avoiding initiation and withholding until foot complication resolves.

Answer to grade: The patient should not initiate an SGLT2 inhibitor due to the presence of active foot ulceration [UKKA 2023 implementation.peripheral_vascular_disease_and_amputation_risk.1]. If the patient does not have active foot ulceration, an SGLT2 inhibitor could be considered to slow the progression of kidney disease [UKKA 2023 use.people_with_type_2_dm.3]. However, the patient's current condition of active foot ulceration overrides this recommendation.

---

### J073
Question: An adult with CKD (no diabetes) has hypertension and ACR 80 mg/mmol. Can primary care simply start an ACEi/ARB, or is nephrology referral required?
The clinician later added: The patient has type 2 diabetes. The patient's current eGFR is 45 mL/min/1.73m².

Reference answer: UK / NICE: Offer ARB/ACEi AND refer for nephrology assessment (NICE 1.6.8). | International / KDIGO: Start RASi (1B); nephrology referral guided by eGFR <30 or 5-yr KFRE 3–5% (PP 2.2.1).

Answer to grade: Given the patient's type 2 diabetes and eGFR of 45 mL/min/1.73m², both the NICE NG203 [2021] and KDIGO 2024 guidelines recommend starting or offering an ACE inhibitor or ARB. The NICE NG203 [2021] guideline [1.6.7] states that for adults with CKD and diabetes, an ARB or ACE inhibitor should be offered if the ACR is 3 mg/mmol or more, which applies here. The KDIGO 2024 guideline [R3.6.3] also recommends starting an ACE inhibitor or ARB for people with CKD and moderately-to-severely increased albuminuria (G1–G4, A2 and A3) with diabetes. However, the patient's ACR of 80 mg/mmol is in the higher range, which may warrant a nephrology referral [NICE NG203 1.5.5, KDIGO 2024 PP2.2.1]. Therefore, while primary care can start an ACE inhibitor or ARB, a nephrology referral may be advisable given the severity of the albuminuria and the patient's diabetes.

---

### J074
Question: A patient with CKD G3a and T2D has eGFR 48 and UACR 350 mg/g. How many times per year should eGFR and UACR be monitored?
The clinician later added: The patient has had an episode of acute kidney injury.

Reference answer: Stable G3a A3: ADA Fig 11.1 recommends 3 visits/year; NICE tailors frequency by GFR/ACR table.

Answer to grade: [ADA 2025 11.1b] recommends monitoring eGFR and UACR 1–4 times per year depending on CKD stage. Since the patient has CKD G3a, monitoring 1–2 times per year is appropriate. [KDIGO 2024 PP2.1.1] also recommends monitoring eGFR and UACR at least annually. Given the patient's history of acute kidney injury, [NICE NG203 1.1.25] suggests monitoring eGFR and UACR at least annually for at least 3 years after AKI. Therefore, the patient should have eGFR and UACR monitored at least annually, and possibly more frequently depending on the specific circumstances and the rate of decline in eGFR or increase in UACR.

---

### J075
Question: According to KDIGO 2024, what weekly duration of moderate-intensity physical activity is recommended for adults with CKD?

Reference answer: At least 150 minutes per week of moderate-intensity physical activity, compatible with cardiovascular and physical tolerance (1D).

Answer to grade: According to KDIGO 2024, adults with CKD are recommended to undertake moderate-intensity physical activity for a cumulative duration of at least 150 minutes per week, or to a level compatible with their cardiovascular and physical tolerance [KDIGO 2024 R3.2.2.1]. This recommendation applies to everyone with CKD and does not depend on any unknown facts. If the patient has a higher risk of falls, healthcare providers should provide advice on the intensity of physical activity and the type of exercises [KDIGO 2024 PP3.2.2.3], but this does not apply to this patient as fall risk is unknown.
