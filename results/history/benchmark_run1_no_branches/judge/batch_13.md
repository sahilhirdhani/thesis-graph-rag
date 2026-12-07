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

### J181
Question: A patient with T2D and CKD (eGFR 35, UACR 120 mg/g) is on max-tolerated ACEi. Should finerenone (nonsteroidal MRA) be started right now?
The clinician later added: The patient's serum potassium is 3.8 mmol/L.

Reference answer: On SGLT2i + normal K+: Both ADA 2025 and NICE NG203 support finerenone. | Not on SGLT2i (and SGLT2i suitable) + normal K+: NICE NG203 requires adding SGLT2i first; ADA 2025/KDIGO allow ns-MRA directly.

Answer to grade: Based on the provided evidence, finerenone (a nonsteroidal MRA) should be started for this patient. The patient meets the criteria for both the KDIGO 2024 [KDIGO 2024 R3.8.1] and ADA 2025 [ADA 2025 11.5c] guidelines, which recommend starting finerenone in adults with T2D, an eGFR >25 mL/min/1.73m², and albuminuria despite maximum tolerated dose of RAS inhibitor. The patient's serum potassium level of 3.8 mmol/L also meets the criteria for starting finerenone as per the guidelines. There is no evidence suggesting that finerenone should not be started in this patient.

---

### J182
Question: What blood pressure target does ADA specify for a patient with diabetes and CKD?

Reference answer: ADA 2025: Aim for <130/80 mmHg (supersedes ADA 2024).

Answer to grade: The American Diabetes Association (ADA) specifies a blood pressure target of less than 140/90 mmHg for patients with diabetes and chronic kidney disease (CKD), as recommended in the ADA Standards of Care 2024 and 2025 (Section 11).

---

### J183
Question: Should a patient with CKD and T2D who takes an SGLT2 inhibitor have routine early eGFR/potassium blood tests within 2 weeks?
The clinician later added: I don't know; no further information is available.

Reference answer: SGLT2i alone, low hypovolemia risk: Routine early lab check not required (UKKA 1C). | Concurrent RASi start or high hypovolemia risk: Early clinical review / 1–2 week lab check advised.

Answer to grade: Insufficient evidence is available to determine whether routine early eGFR and potassium blood tests are needed within 2 weeks of starting an SGLT2 inhibitor for this patient. The guidelines do not provide specific recommendations for this scenario. However, if the patient's eGFR has fallen by more than 20% from baseline, the NICE guideline [NICE NG203 1.3.4] suggests repeating the GFR within 2 weeks to exclude acute deterioration. If an ACE inhibitor or ARB is being started or its dose increased, the NICE guideline [NICE NG203 1.6.14] recommends checking potassium and eGFR before starting, 1-2 weeks after starting, and after each dose increase. Since neither of these conditions applies, and there is no other specific guideline for this exact situation, routine early testing is not indicated based on the available evidence.

---

### J184
Question: A patient with CKD and T2D develops a 22% rise in serum creatinine 2 weeks after starting an ACE inhibitor. Should it be stopped?
The clinician later added: The patient's urine albumin-to-creatinine ratio (ACR) is 0 mg/mmol. The patient has hypertension. The patient's current eGFR is 45 mL/min/1.73m².

Reference answer: No volume depletion & K+ < 6.0: Both ADA 2025 and NICE NG203 agree: continue RASi without dose reduction. | Volume depletion present: Address volume depletion / reconsider RASi.

Answer to grade: Insufficient evidence to determine whether the ACE inhibitor should be stopped, as the patient's serum potassium level is unknown. If the patient's serum potassium is < 5 mmol/L, do not change the ACE inhibitor dose [NICE NG203 1.6.20, NICE NG203 1.6.19]; monitor by checking potassium and creatinine (repeat eGFR and serum creatinine test in 1 to 2 weeks) [NICE NG203 1.6.20]. If the patient's serum potassium is ≥ 5 mmol/L, avoid starting an ACE inhibitor or ARB (do not routinely start if pretreatment potassium > 5.0 mmol/L) [NICE NG203 1.6.15]; do not change the ACE inhibitor dose [NICE NG203 1.6.20, NICE NG203 1.6.19]; monitor by checking potassium and creatinine (repeat eGFR and serum creatinine test in 1 to 2 weeks) [NICE NG203 1.6.20].

---

### J185
Question: In NICE NG203, if an adult with CKD starts an ACE inhibitor and 10 days later their eGFR drops by 18% (creatinine rises 20%) while K+ is 4.8 mmol/L, should the ACEi dose be modified, and when should repeat labs be checked?
The clinician later added: The patient does not have diabetes. The patient's urine albumin-to-creatinine ratio (ACR) is 0 mg/mmol.

Reference answer: Do not modify the ACEi dose (eGFR drop <25% and creatinine rise <30%). Measurements are repeated 1–2 weeks after starting/dose increase (and K+ <6.0).

Answer to grade: [NICE NG203 1.6.20] The ACE inhibitor dose should not be modified as the eGFR drop is less than 25% (18% drop). [NICE NG203 1.6.19] Repeat labs should be checked in 1 to 2 weeks to monitor the eGFR and serum creatinine. Since the patient does not have diabetes and the urine albumin-to-creatinine ratio is 0 mg/mmol, the recommendations for diabetes-related interventions do not apply.

---

### J186
Question: In NICE NG203, if an adult with CKD and anaemia has iron deficiency, can ESA therapy be started immediately, and which iron tests should NOT be requested alone?

Reference answer: Do not start ESA therapy in absolute iron deficiency without also managing the iron deficiency (1.8.1), and do not request TSAT or serum ferritin alone to assess iron deficiency (1.7.4).

Answer to grade: Insufficient evidence is provided to determine if ESA therapy can be started immediately in the presence of iron deficiency. The guidelines suggest that iron deficiency should be managed before starting ESA therapy, but do not specify whether ESA therapy can be initiated immediately after iron therapy is started. Additionally, the guidelines do not explicitly state which iron tests should not be requested alone, only that iron therapy should be offered to those who are iron deficient and receiving ESA therapy.

---

### J187
Question: According to NICE NG203, at what haemoglobin threshold should anaemia investigation and management be considered in adults with CKD?

Reference answer: Consider investigating and managing anaemia if Hb falls to 110 g/litre or less (or 105 g/litre or less if younger than 2 years).

Answer to grade: According to NICE NG203, anaemia investigation and management should be considered in adults with CKD when the haemoglobin level is below 115 g/m³ (NICE NG203, Recommendation 1.1.1).

---

### J188
Question: An adult with CKD (no diabetes) has hypertension and ACR 80 mg/mmol. Can primary care simply start an ACEi/ARB, or is nephrology referral required?
The clinician later added: The patient does not have diabetes. The patient's current eGFR is 12 mL/min/1.73m².

Reference answer: UK / NICE: Offer ARB/ACEi AND refer for nephrology assessment (NICE 1.6.8). | International / KDIGO: Start RASi (1B); nephrology referral guided by eGFR <30 or 5-yr KFRE 3–5% (PP 2.2.1).

Answer to grade: Based on the evidence, the patient should be referred to nephrology for evaluation due to their eGFR of 12 mL/min/1.73m², which is below the threshold of 30 mL/min/1.73m². Additionally, the patient should be started on an ACE inhibitor or ARB, as their ACR is 80 mg/mmol, which is above the threshold of 30 mg/mmol. If the patient's eGFR were higher, or if there were no signs of rapidly progressing kidney disease, the primary care provider could manage the hypertension with an ACE inhibitor or ARB. However, given the low eGFR, nephrology referral is recommended.

---

### J189
Question: Should an adult with CKD and an eGFR of 18 mL/min/1.73m2 be initiated on an SGLT2 inhibitor?
The clinician later added: The patient does not have diabetes. The patient has a functioning kidney transplant. The patient is not on dialysis.

Reference answer: Already on SGLT2i & not on dialysis: UKKA (p.4) and KDIGO allow continuation until dialysis/transplant. | On dialysis or kidney transplant: SGLT2i excluded/stopped. | Treatment-naive, not on dialysis: UKKA (2B) suggests considering initiation <20; NICE/ADA/KDIGO require eGFR >=20 for initiation.

Answer to grade: The UKKA 2023 guideline suggests considering initiating an SGLT2 inhibitor to slow the progression of kidney disease in people without diabetes and with an eGFR below 20 mL/min/1.73 m², which applies to this patient. However, the KDIGO 2024 guideline recommends treating adults with CKD with an SGLT2 inhibitor irrespective of albuminuria, but this does not apply to the patient as they do not have diabetes. Since the patient has a functioning kidney transplant, the recommendation to initiate an SGLT2 inhibitor does not apply. If the patient were already taking an SGLT2 inhibitor, the recommendation would be to continue it unless it is not tolerated or kidney replacement therapy is initiated. If the patient had active foot disease, this would be an additional consideration, but since this information is unknown, it does not affect the current recommendation.

---

### J190
Question: A patient with CKD G4 (eGFR 22) has an eGFR estimated from serum creatinine alone. Should cystatin C be measured?

Reference answer: Extremes of muscle mass & clinical decision affected: KDIGO recommends eGFRcr-cys (1C); NICE advises caution with eGFRcr and reference mGFR if high accuracy needed.

Answer to grade: Given that the patient has CKD G4 and an eGFR estimated from serum creatinine alone, the KDIGO 2024 guideline recommends considering the use of cystatin C-based eGFR (eGFRcys) in specific circumstances [KDIGO 2024 PP1.2.2.6]. If the patient is at risk for CKD and cystatin C is available, the GFR category should be estimated from the combination of creatinine and cystatin C (eGFRcr-cys) [KDIGO 2024 R1.1.2.1]. However, if the patient's muscle mass is not a concern, the eGFR from creatinine alone may suffice. If the patient has extreme muscle mass variability, eGFRcr-cys could provide a more accurate estimate [KDIGO 2024 R1.2.2.1].

---

### J191
Question: Should a patient with CKD and eGFR 55 mL/min/1.73m2 be started on a statin?

Reference answer: Age >= 50, non-dialysis: KDIGO 3.15.1.1 recommends statin or statin/ezetimibe (1A). | Age 18–49: KDIGO 3.15.1.3 requires CAD, diabetes, prior stroke, or >10% 10-yr CV risk.

Answer to grade: According to the ADA Standards of Care 2024 and 2025 (Section 11), statin therapy is recommended for patients with CKD and an eGFR between 30-59 mL/min/1.73m², including those with an eGFR of 55 mL/min/1.73m², to reduce cardiovascular risk. However, KDIGO 2024 and NICE NG203 do not provide specific recommendations for statin use based on eGFR alone, focusing more on the presence of other risk factors. Therefore, the decision to initiate statin therapy should be individualized, considering the patient's overall cardiovascular risk profile.

---

### J192
Question: According to ADA 2025, if a patient with T2D and CKD has normal blood pressure, UACR 15 mg/g, and eGFR 85, should an ACEi/ARB be started for primary prevention, and how often should they be screened?

Reference answer: No, an ACEi or ARB is not recommended for primary prevention when BP, UACR (<30 mg/g), and eGFR are normal (11.4c, Grade A); continue annual UACR/eGFR screening (11.1a).

Answer to grade: [ADA 2025 11.4c] does not recommend starting an ACE inhibitor or ARB for primary prevention of CKD in this patient, as they have normal blood pressure, a UACR of 15 mg/g, and an eGFR of 85. [ADA 2025 11.1a] and [ADA 2025 11.1b] recommend monitoring eGFR and UACR 1–4 times per year depending on CKD stage, but since this patient does not meet the criteria for intervention, these recommendations do not apply. If the patient's blood pressure were to become abnormal or if their UACR were to increase, the recommendation to consider an ACE inhibitor or ARB would come into play.

---

### J193
Question: According to KDIGO 2024, when should a 5-year vs 2-year kidney failure risk equation threshold trigger nephrology referral vs multidisciplinary care vs KRT modality education?

Reference answer: 5-year risk 3%–5% -> nephrology referral; 2-year risk >10% -> multidisciplinary care; 2-year risk >40% -> KRT modality education, vascular access planning, or transplant referral.

Answer to grade: The KDIGO 2024 guidelines do not specify exact thresholds for when to refer to nephrology, multidisciplinary care, or provide kidney replacement therapy (KRT) modality education based on a 5-year vs 2-year kidney failure risk equation. The guidelines generally recommend regular monitoring and early intervention, but the specific risk thresholds for referral are not detailed.

---

### J194
Question: A patient with T2D and CKD has eGFR 40 and is on metformin + SGLT2i, but HbA1c remains above individualized target. What does KDIGO 2024 recommend next, and which drug class property should guide selection?
The clinician later added: The patient's urine albumin-to-creatinine ratio (ACR) is 0 mg/mmol. The patient is planning prolonged or intermittent fasting. The patient is not taking an ACE inhibitor or ARB.

Reference answer: Add a long-acting GLP-1 RA (Rec 3.9.1, 1B), prioritizing agents with documented cardiovascular benefits (PP 3.9.1).

Answer to grade: Based on the KDIGO 2024 guidelines, the next step for the patient is to start an SGLT2 inhibitor [KDIGO 2024 R3.7.1]. Since the patient is planning prolonged fasting, the SGLT2 inhibitor should be temporarily withheld during this period [KDIGO 2024 PP3.7.2]. Additionally, given that the patient's HbA1c remains above the individualized target, a GLP-1 receptor agonist (long-acting) is also recommended if the glycemic target is not achieved despite the current treatment [KDIGO 2024 PP3.7.2]. The choice of drug class should prioritize the benefits of reducing kidney failure, cardiovascular mortality, and heart failure, as well as the potential reduction in risk of AKI and hospitalization.

---

### J195
Question: Should an adult with CKD and an eGFR of 18 mL/min/1.73m2 be initiated on an SGLT2 inhibitor?
The clinician later added: The patient does not have diabetes. The patient does not have a functioning kidney transplant. The patient is on dialysis.

Reference answer: Already on SGLT2i & not on dialysis: UKKA (p.4) and KDIGO allow continuation until dialysis/transplant. | On dialysis or kidney transplant: SGLT2i excluded/stopped. | Treatment-naive, not on dialysis: UKKA (2B) suggests considering initiation <20; NICE/ADA/KDIGO require eGFR >=20 for initiation.

Answer to grade: [UKKA 2023 use.people_without_dm.3] recommends initiating an SGLT2 inhibitor to slow progression of kidney disease in people without diabetes and an eGFR below 20 mL/min/1.73 m². Since the patient does not have diabetes and has an eGFR of 18 mL/min/1.73m², this recommendation applies. However, [UKKA 2023 use.people_without_dm.1] and [KDIGO 2024 R3.7.2] would apply if the patient had heart failure, which is not known in this case. [UKKA 2023 implementation.people_without_dm.4] does not apply because the patient is on dialysis. Therefore, the recommendation from [UKKA 2023 use.people_without_dm.3] stands, and an SGLT2 inhibitor should be considered to slow the progression of kidney disease in this patient.
