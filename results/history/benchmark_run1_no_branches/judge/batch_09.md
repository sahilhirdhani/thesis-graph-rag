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

### J121
Question: A patient with CKD has eGFR 35 and uACR 12 mg/mmol (~106 mg/g). Should an SGLT2 inhibitor be initiated?

Reference answer: T2D present: Strong Grade 1A recommendation across KDIGO, ADA, UKKA, and NICE. | No diabetes: NICE (1.6.9) and UKKA (1B) recommend SGLT2i; KDIGO (3.7.3) gives a weaker suggestion (2B).

Answer to grade: Based on the evidence, an SGLT2 inhibitor should be initiated for this patient with CKD and an eGFR of 35 mL/min/1.73m² and a uACR of 12 mg/mmol. The KDIGO 2024 guideline [KDIGO 2024 R3.7.3] recommends starting an SGLT2 inhibitor for adults with an eGFR between 20.0–45.0 mL/min/1.73m² and a uACR < 22.62 mg/mmol, which applies to this patient. Additionally, the UKKA 2023 guideline [UKKA 2023 use.people_without_dm.2] suggests initiating an SGLT2 inhibitor to slow the rate of kidney function decline in people with an eGFR between 20.0–45.0 mL/min/1.73m² and a uACR < 25 mg/mmol, which also applies to this patient if they do not have diabetes. The ADA 2025 guideline [ADA 2025 11.5a] also supports the initiation of an SGLT2 inhibitor for people with type 2 diabetes and CKD, but the patient's diabetes status is unknown. If the patient does not have diabetes, the UKKA 2023 guideline [UKKA 2023 use.people_without_dm.2] would apply, and the SGLT2 inhibitor should be initiated. If the patient has type 2 diabetes, the ADA 2025 guideline [ADA 2025 11.5a] would apply, and the SGLT2 inhibitor should also be initiated.

---

### J122
Question: In ADA 2025, what is the target percentage reduction in urinary albumin recommended for people with CKD and albuminuria >= 300 mg/g?

Reference answer: Aim to reduce urinary albumin by >=30% to slow CKD progression (Grade B).

Answer to grade: [ADA 2025 11.7] recommends aiming for a reduction of urinary albumin by ≥30% in people with CKD and albuminuria ≥300 mg/g to slow CKD progression. This target applies directly to the patient in question, as their uACR is ≥33.94 mg/mmol, which is above the threshold of 300 mg/g. If the patient's albuminuria is already reduced by ≥30%, no further reduction is specifically recommended by this guideline.

---

### J123
Question: Should a patient with CKD and T2D who takes an SGLT2 inhibitor have routine early eGFR/potassium blood tests within 2 weeks?
The clinician later added: The eGFR has fallen by 36% from baseline.

Reference answer: SGLT2i alone, low hypovolemia risk: Routine early lab check not required (UKKA 1C). | Concurrent RASi start or high hypovolemia risk: Early clinical review / 1–2 week lab check advised.

Answer to grade: [KDIGO 2024 R1.4.1] suggests using point-of-care testing for creatinine where access to a laboratory is limited or POCT facilitates the clinical pathway. [NICE NG203 1.3.4] recommends repeating the GFR within 2 weeks to exclude causes of acute deterioration, such as starting renin–angiotensin system antagonist therapy. Given that the eGFR has fallen by 36% from baseline, this recommendation applies. [UKKA 2023 implementation.acute_kidney_injury_hypovolaemia_and_potassium.2] advises interpreting a decline in eGFR with caution within the first few weeks post-initiation of an SGLT2 inhibitor, so a routine early eGFR test is not necessary if the patient has just started an SGLT2 inhibitor. If the patient has not recently started an SGLT2 inhibitor, a routine early eGFR test is recommended to monitor for acute deterioration.

---

### J124
Question: Should an adult with CKD and an eGFR of 18 mL/min/1.73m2 be initiated on an SGLT2 inhibitor?
The clinician later added: The patient has type 2 diabetes. The patient has a functioning kidney transplant. The patient is on dialysis.

Reference answer: Already on SGLT2i & not on dialysis: UKKA (p.4) and KDIGO allow continuation until dialysis/transplant. | On dialysis or kidney transplant: SGLT2i excluded/stopped. | Treatment-naive, not on dialysis: UKKA (2B) suggests considering initiation <20; NICE/ADA/KDIGO require eGFR >=20 for initiation.

Answer to grade: The patient with type 2 diabetes, a functioning kidney transplant, and on dialysis should not be initiated on an SGLT2 inhibitor. The UKKA 2023 and KDIGO 2024 guidelines recommend SGLT2 inhibitors for patients with CKD and type 2 diabetes, but both do not apply to this patient due to the presence of dialysis. The NICE NG203 and UKKA 2023 guidelines also do not apply because they require an eGFR of 20 mL/min/1.73m² or higher, which the patient does not meet, and the patient has a kidney transplant and is on dialysis.

---

### J125
Question: In NICE NG203, if an adult with CKD starts an ACE inhibitor and 10 days later their eGFR drops by 18% (creatinine rises 20%) while K+ is 4.8 mmol/L, should the ACEi dose be modified, and when should repeat labs be checked?
The clinician later added: The patient does not have diabetes. The patient's urine albumin-to-creatinine ratio (ACR) is 31.9 mg/mmol.

Reference answer: Do not modify the ACEi dose (eGFR drop <25% and creatinine rise <30%). Measurements are repeated 1–2 weeks after starting/dose increase (and K+ <6.0).

Answer to grade: [NICE NG203 1.6.20] The ACE inhibitor dose should not be modified as the eGFR drop is less than 25% (18% drop). [NICE NG203 1.6.8] Repeat labs should be checked in 1 to 2 weeks to monitor the eGFR and serum creatinine. [NICE NG203 1.3.4] Given the new finding of reduced GFR, a minimum of 3 GFR estimations should be obtained over a period of not less than 90 days to identify the rate of CKD progression. If the patient has hypertension: [NICE NG203 1.6.19] The ACE inhibitor dose should not be modified as the eGFR drop is less than 25%. Repeat labs should be checked in 1 to 2 weeks.

---

### J126
Question: An adult with CKD and hypertension asks what systolic blood pressure target to aim for.
The clinician later added: The patient is managed in the UK (NICE/UKKA practice). The patient's urine albumin-to-creatinine ratio (ACR) is 84 mg/mmol. The patient is frail.

Reference answer: ACR < 70, no frailty: NICE targets <140 mmHg (120–139); KDIGO suggests <120 mmHg (explain evidence/benefit-risk difference). | ACR >= 70, no frailty: NICE targets <130 mmHg (120–129); KDIGO suggests <120 mmHg. | Frail / high fall risk: Both NICE (p.31) and KDIGO (PP 3.4.1) favor less intensive BP targets.

Answer to grade: The patient should aim for a clinic systolic blood pressure below 130 mmHg (target range 120 to 129 mmHg) and a clinic diastolic blood pressure below 80 mmHg, as per the NICE NG203 2021 guideline [NICE NG203 1.6.2]. This recommendation applies because the patient has an ACR of 84 mg/mmol, which is above the threshold of 70 mg/mmol. If the patient were not frail, the recommendation would still hold. The guideline does not apply to the patient's frailty status, as it is not a factor in the blood pressure target for this specific condition.

---

### J127
Question: Should a patient with CKD and eGFR 55 mL/min/1.73m2 be started on a statin?
The clinician later added: The patient is 14.4 years old. The patient has type 1 diabetes.

Reference answer: Age >= 50, non-dialysis: KDIGO 3.15.1.1 recommends statin or statin/ezetimibe (1A). | Age 18–49: KDIGO 3.15.1.3 requires CAD, diabetes, prior stroke, or >10% 10-yr CV risk.

Answer to grade: The recommendations do not apply to this patient due to their young age. The guidelines suggest statin treatment for adults aged 18-49 years with certain risk factors, but the patient is only 14.4 years old. For a 14.4-year-old with type 1 diabetes, the guidelines do not provide specific recommendations for statin use.

---

### J128
Question: According to NICE NG203, at what haemoglobin threshold should anaemia investigation and management be considered in adults with CKD?

Reference answer: Consider investigating and managing anaemia if Hb falls to 110 g/litre or less (or 105 g/litre or less if younger than 2 years).

Answer to grade: According to NICE NG203, anaemia investigation and management should be considered in adults with CKD if their haemoglobin level falls to 110 g/litre or less, or if they develop symptoms attributable to anaemia. The guideline does not provide a specific haemoglobin threshold for anaemia investigation and management in adults with CKD, but it does recommend considering investigation and management at this haemoglobin level.

---

### J129
Question: An adult with CKD (no diabetes) has hypertension and ACR 80 mg/mmol. Can primary care simply start an ACEi/ARB, or is nephrology referral required?

Reference answer: UK / NICE: Offer ARB/ACEi AND refer for nephrology assessment (NICE 1.6.8). | International / KDIGO: Start RASi (1B); nephrology referral guided by eGFR <30 or 5-yr KFRE 3–5% (PP 2.2.1).

Answer to grade: Based on the evidence, an ACE inhibitor or ARB can be started for this patient. The NICE NG203 guideline [2021] recommends starting an ACE inhibitor or ARB for adults with CKD who have hypertension and an ACR of more than 30 mg/mmol [NICE NG203 1.6.4]. Since the patient has an ACR of 80 mg/mmol, this guideline applies. However, if the patient's eGFR is <30 mL/min/1.73m², nephrology referral would be required [NICE NG203 1.5.5]. If the patient's eGFR is ≥30 mL/min/1.73m², primary care can start an ACE inhibitor or ARB. The ADA 2025 guideline [11.4a] also supports starting an ACE inhibitor or ARB for non-pregnant adults with hypertension and severely increased albuminuria, but this applies only if the patient does not have diabetes [ADA 2025 11.4a].

---

### J130
Question: When starting an ACEi or ARB in a patient with diabetes and CKD, how soon should serum creatinine and potassium be monitored?

Reference answer: ADA 2025: 7–14 days after initiation/dose change (supersedes ADA 2024). | NICE NG203: 1–2 weeks after starting/dose increase (p.37, 1.6.14). | KDIGO 2024: 2–4 weeks after initiation/dose increase (p.44, PP 3.6.2).

Answer to grade: According to the KDIGO 2024 guideline (2.2.2), it is recommended to monitor serum creatinine and potassium levels within 2-4 weeks after starting an ACEi or ARB in patients with diabetes and CKD to detect any potential acute kidney injury or electrolyte imbalances.

---

### J131
Question: In NICE NG203, if an adult with CKD and anaemia has iron deficiency, can ESA therapy be started immediately, and which iron tests should NOT be requested alone?

Reference answer: Do not start ESA therapy in absolute iron deficiency without also managing the iron deficiency (1.8.1), and do not request TSAT or serum ferritin alone to assess iron deficiency (1.7.4).

Answer to grade: According to NICE NG203 (2023), ESA therapy can be started in adults with CKD and anaemia, provided iron deficiency is present. However, NICE recommends against requesting ferritin levels alone to diagnose iron deficiency, as this test can be unreliable without a transferrin saturation test. Instead, a combination of tests, including serum ferritin and transferrin saturation, should be used.

---

### J132
Question: According to NICE NG203, what is the upper limit of serum ferritin for adults with CKD treated with iron?

Reference answer: Serum ferritin levels should not rise above 800 micrograms/litre.

Answer to grade: The evidence provided does not specify an upper limit for serum ferritin in adults with CKD treated with iron. According to NICE NG203, serum ferritin levels should not rise above 800 micrograms/litre to prevent iron overload, but this is a recommendation for review of iron dose when levels reach 500 micrograms/litre. Without a specific upper limit, the recommendation is to monitor and adjust iron therapy to avoid exceeding 800 micrograms/litre.

---

### J133
Question: Should a patient with CKD and diabetes be started on an ACEi or ARB if their uACR is 10 mg/g (1.1 mg/mmol)?
The clinician later added: The patient has hypertension. The patient's current eGFR is 72 mL/min/1.73m².

Reference answer: Normal BP & eGFR >= 60: Neither ADA 2025 nor NICE recommends RASi for primary CKD prevention at ACR <3 mg/mmol. | Hypertension or HFrEF present: RASi may be used for BP/HF indication (KDIGO PP 3.6.6).

Answer to grade: Given the patient's hypertension and eGFR of 72 mL/min/1.73m², the recommendation from the KDIGO 2024 guidelines [KDIGO 2024 PP3.6.6] applies, suggesting that an ACE inhibitor or ARB should be considered for starting. However, since the patient's uACR is 1.1 mg/g (1.1 mg/mmol), which is below the threshold for the ADA 2025 [ADA 2025 11.4a] and NICE NG203 [NICE NG203 1.6.7] guidelines, these specific recommendations do not apply. Therefore, the clinician should consider starting an ACE inhibitor or ARB for the patient's hypertension, as long as there are no other contraindications or specific patient factors that would override this recommendation.

---

### J134
Question: A patient with T2D and CKD has eGFR 40 and is on metformin + SGLT2i, but HbA1c remains above individualized target. What does KDIGO 2024 recommend next, and which drug class property should guide selection?
The clinician later added: I don't know; no further information is available.

Reference answer: Add a long-acting GLP-1 RA (Rec 3.9.1, 1B), prioritizing agents with documented cardiovascular benefits (PP 3.9.1).

Answer to grade: Based on the available evidence, the KDIGO 2024 guideline recommends starting or offering an SGLT2 inhibitor [KDIGO 2024 R3.7.1] for this patient with T2D and CKD, given their eGFR of 40 mL/min/1.73m². Additionally, if the individualized glycemic target is not achieved, a GLP-1 receptor agonist (long-acting) should be considered [KDIGO 2024 R3.9.1]. The decision on whether to start an ACE inhibitor or ARB depends on the patient's albumin-to-creatinine ratio (ACR), which is unknown. If the ACR is A2 or A3, an ACE inhibitor or ARB could be started [KDIGO 2024 R3.6.3], but this cannot be determined without further information.

---

### J135
Question: At what threshold should a patient with CKD be referred to a nephrologist?

Reference answer: eGFR < 30: Refer under both ADA 2025 and KDIGO 2024. | eGFR >= 30 & 5-yr KFRE 3–5%: KDIGO 2024 (PP 2.2.1) triggers referral; ADA 2025 relies on progressive UACR/eGFR decline or diagnostic uncertainty.

Answer to grade: According to the American Diabetes Association guidelines [ADA 2025 11.9, ADA 2024 11.8], a patient with CKD should be referred to a nephrologist if they have an eGFR <30 mL/min/1.73 m². The National Guideline Clearinghouse for Kidney Disease (KDIGO) suggests using a 5-year kidney failure risk threshold of 3%–5% in addition to eGFR or urine ACR, and other clinical considerations [KDIGO 2024 PP2.2.1].
