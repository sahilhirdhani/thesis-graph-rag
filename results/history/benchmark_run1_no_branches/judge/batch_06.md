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

### J076
Question: A patient with T2D and CKD (eGFR 35, UACR 450 mg/g) is already on max-tolerated RASi and an SGLT2i. According to KDIGO 2024, can a nonsteroidal MRA be added, and what lab check is required before and after?

Reference answer: Yes (eGFR >25, UACR >30, T2D, on max RASi); it may be added to RASi + SGLT2i (PP 3.8.2), provided serum potassium is consistently normal at baseline and monitored regularly afterward (PP 3.8.3).

Answer to grade: According to KDIGO 2024, a nonsteroidal MRA can be added to the patient's regimen, as their eGFR is 35 ml/min/1.73 m², which is above the threshold of 25 ml/min/1.73 m². However, the patient's UACR of 450 mg/g is above the threshold of 30 mg/g, which may limit the recommendation. Before adding the MRA, serum potassium levels should be checked due to the risk of hyperkalemia. After initiation, close monitoring of eGFR and serum potassium is recommended to ensure safety.

---

### J077
Question: According to KDIGO 2024, what weekly duration of moderate-intensity physical activity is recommended for adults with CKD?

Reference answer: At least 150 minutes per week of moderate-intensity physical activity, compatible with cardiovascular and physical tolerance (1D).

Answer to grade: According to KDIGO 2024, adults with CKD are recommended to undertake moderate-intensity physical activity for a cumulative duration of at least 150 minutes per week.

---

### J078
Question: An adult with CKD and hypertension asks what systolic blood pressure target to aim for.
The clinician later added: The patient is managed in the US (ADA practice). The patient's urine albumin-to-creatinine ratio (ACR) is 84 mg/mmol. The patient is not frail.

Reference answer: ACR < 70, no frailty: NICE targets <140 mmHg (120–139); KDIGO suggests <120 mmHg (explain evidence/benefit-risk difference). | ACR >= 70, no frailty: NICE targets <130 mmHg (120–129); KDIGO suggests <120 mmHg. | Frail / high fall risk: Both NICE (p.31) and KDIGO (PP 3.4.1) favor less intensive BP targets.

Answer to grade: [ADA 2024 11.3] and [ADA 2025 11.3] both recommend aiming for a blood pressure target in patients with CKD, with [ADA 2025 11.3] specifying a target of <130/80 mmHg. Since the patient's urine albumin-to-creatinine ratio (ACR) is 84 mg/mmol, which is moderately increased, and the patient is not frail, the recommendation from [ADA 2025 11.3] applies, suggesting a target of <130/80 mmHg. If the patient's ACR were higher, the recommendation might differ, but with the current ACR, the focus is on reducing blood pressure variability and aiming for <130/80 mmHg.

---

### J079
Question: A sexually active woman of childbearing potential with diabetes, hypertension, and CKD is being prescribed an ACE inhibitor. Is this appropriate?
The clinician later added: The patient is pregnant. The patient's serum potassium is 5.5 mmol/L. The patient does not have symptomatic hypotension.

Reference answer: Pregnant or no reliable contraception: Avoid ACEi/ARB; switch to pregnancy-safe antihypertensive (ADA 11.6). | Not pregnant + reliable contraception: ACEi/ARB appropriate per ADA 11.4a & NICE 1.6.4.

Answer to grade: The recommendation to continue an ACE inhibitor does not apply to this patient due to her pregnancy. The guidelines advise avoiding ACE inhibitors and ARBs in pregnant, sexually active individuals of childbearing potential who are not using reliable contraception. Given the patient's serum potassium level of 5.5 mmol/L, the guideline on managing hyperkalemia with potassium-lowering measures rather than reducing or stopping RASi also applies. However, the exact course of action depends on the patient's urine albumin-to-creatinine ratio (ACR) and the percentage increase in serum creatinine from baseline, which are unknown. If the ACR is less than 3 mg/mmol and the serum creatinine has not increased by more than 30% from baseline, the ACE inhibitor may be continued with potassium-lowering measures. If the ACR is 3 mg/mmol or higher, the ACE inhibitor should be continued or considered based on the patient's creatinine rise percentage.

---

### J080
Question: Should a patient with CKD and eGFR 55 mL/min/1.73m2 be started on a statin?

Reference answer: Age >= 50, non-dialysis: KDIGO 3.15.1.1 recommends statin or statin/ezetimibe (1A). | Age 18–49: KDIGO 3.15.1.3 requires CAD, diabetes, prior stroke, or >10% 10-yr CV risk.

Answer to grade: Insufficient evidence is provided to determine whether a patient with CKD and eGFR 55 mL/min/1.73m2 should be started on a statin. The guidelines suggest statin treatment for those with eGFR <60 mL/min/1.73m2, but do not specify the exact threshold for this age group. Additionally, the guidelines recommend statin treatment for those aged 50 and above with eGFR <60 mL/min/1.73m2, but do not provide a specific recommendation for the 50-year-old threshold.

---

### J081
Question: A patient with T2D and CKD starts an SGLT2 inhibitor while taking gliclazide (sulfonylurea), with HbA1c 52 mmol/mol and eGFR 55. According to UKKA 2023, what medication adjustment is needed, and does renal function need early re-checking?

Reference answer: Consider reducing the gliclazide dose by 50% (since HbA1c <58 and eGFR >45) to prevent hypoglycemia, and routine early eGFR/K+ reassessment is not required.

Answer to grade: According to the UKKA 2023, initiating an SGLT2 inhibitor in a patient with T2D and CKD is recommended when the eGFR is 20-45 mL/min/1.73 m², which includes the patient's eGFR of 55 mL/min/1.73 m². However, the ADA guidelines do not specify a need for medication adjustment when starting an SGLT2 inhibitor in this eGFR range. Renal function does not need early re-checking according to KDIGO 2024, as SGLT2i can cause a reversible dip in eGFR without increasing the risk of AKI.

---

### J082
Question: Should an adult with CKD and an eGFR of 18 mL/min/1.73m2 be initiated on an SGLT2 inhibitor?
The clinician later added: The patient does not have diabetes. The patient does not have a functioning kidney transplant. The patient is not on dialysis.

Reference answer: Already on SGLT2i & not on dialysis: UKKA (p.4) and KDIGO allow continuation until dialysis/transplant. | On dialysis or kidney transplant: SGLT2i excluded/stopped. | Treatment-naive, not on dialysis: UKKA (2B) suggests considering initiation <20; NICE/ADA/KDIGO require eGFR >=20 for initiation.

Answer to grade: The recommendation to initiate an SGLT2 inhibitor does not apply to this patient due to their eGFR of 18 mL/min/1.73m², which is below the threshold of 20 mL/min/1.73m² required by most guidelines. However, the UKKA 2023 guideline suggests considering initiating an SGLT2 inhibitor to slow the progression of kidney disease in people with an eGFR below 20 mL/min/1.73m², although this is a grade 2B recommendation. The KDIGO 2024 guideline also supports continuing an SGLT2 inhibitor in this patient if they are already on it, but this is contingent on the patient being on the medication. If the patient were to start an SGLT2 inhibitor, they could potentially continue it until the need for dialysis or kidney transplantation arises, according to the UKKA 2023 guideline, which is a grade 1A recommendation.

---

### J083
Question: Should a patient with CKD and cardiovascular disease receive low-dose aspirin?

Reference answer: Established ischemic CVD: Both KDIGO and NICE support low-dose aspirin / antiplatelet (monitor bleeding risk if multiple agents). | No established CVD: Secondary prevention indication not met.

Answer to grade: The guidelines provide strong recommendations for the use of low-dose aspirin in patients with CKD and established ischemic cardiovascular disease for secondary prevention. However, there is insufficient evidence to support the use of low-dose aspirin in patients with CKD without prior ischemic cardiovascular disease for primary prevention. The guidelines suggest that the balance of benefits and risks is uncertain in this population, and large RCTs are ongoing.

---

### J084
Question: In NICE NG203, if an adult with CKD starts an ACE inhibitor and 10 days later their eGFR drops by 18% (creatinine rises 20%) while K+ is 4.8 mmol/L, should the ACEi dose be modified, and when should repeat labs be checked?
The clinician later added: The patient does not have diabetes. The patient's urine albumin-to-creatinine ratio (ACR) is 84 mg/mmol.

Reference answer: Do not modify the ACEi dose (eGFR drop <25% and creatinine rise <30%). Measurements are repeated 1–2 weeks after starting/dose increase (and K+ <6.0).

Answer to grade: [NICE NG203 1.6.20] The ACE inhibitor dose should not be modified as the eGFR drop is less than 25% (18% drop). [NICE NG203 1.6.4] If the patient had hypertension, an ACE inhibitor or ARB would be considered, but this is not applicable here. [NICE NG203 1.6.19] Repeat labs should be checked in 1 to 2 weeks. If the patient has a further eGFR drop of 25% or more or a creatinine increase of 30% or more, the dose may need to be adjusted.

---

### J085
Question: According to NICE NG203, at what serum potassium level should a renin-angiotensin system antagonist be stopped in adults with CKD?

Reference answer: Stop RAS antagonists if serum potassium increases to 6.0 mmol/litre or more and other hyperkalemia-promoting medicines have been discontinued.

Answer to grade: According to NICE NG203, a renin-angiotensin system antagonist should be stopped in adults with CKD if the serum potassium concentration increases to 6.0 mmol/litre or more.

---

### J086
Question: A patient with CKD has a serum potassium of 5.2 mmol/L. Should an ACE inhibitor or ARB be started?
The clinician later added: The patient has type 1 diabetes.

Reference answer: Reversible cause present: Both NICE (1.6.16) and KDIGO advise treating hyperkalemia factors and rechecking K+. | Persistent K+ 5.2: NICE (1.6.15) advises against routine initiation if >5.0; KDIGO favors K+-lowering measures to enable RASi.

Answer to grade: Given the patient's type 1 diabetes, the recommendation from the ADA 2025 [11.4a] and NICE NG203 [1.6.15] applies. The ADA 2025 [11.4a] recommends starting an ACE inhibitor or ARB, while NICE NG203 [1.6.15] advises against starting an ACE inhibitor or ARB if the pretreatment potassium is >5.0 mmol/L. Since the patient's serum potassium is 5.2 mmol/L, NICE NG203's recommendation [1.6.15] takes precedence and an ACE inhibitor or ARB should not be started. If the patient's hypertension status or albuminuria levels were known, additional recommendations from other guidelines might apply. If the patient were already taking an ACE inhibitor or ARB, the recommendation from NICE NG203 [1.6.15] would still hold.

---

### J087
Question: In NICE NG203, if an adult with CKD starts an ACE inhibitor and 10 days later their eGFR drops by 18% (creatinine rises 20%) while K+ is 4.8 mmol/L, should the ACEi dose be modified, and when should repeat labs be checked?
The clinician later added: The patient has type 2 diabetes. The patient's urine albumin-to-creatinine ratio (ACR) is 31.9 mg/mmol.

Reference answer: Do not modify the ACEi dose (eGFR drop <25% and creatinine rise <30%). Measurements are repeated 1–2 weeks after starting/dose increase (and K+ <6.0).

Answer to grade: [NICE NG203 1.6.20] The ACE inhibitor dose should not be modified as the eGFR drop is less than 25% (18% drop). [NICE NG203 1.3.4] Repeat GFR estimations should be obtained over a period of not less than 90 days to identify the rate of CKD progression. [NICE NG203 1.6.7] Given the patient's type 2 diabetes, an ACE inhibitor or ARB should be started or offered, as the ACR is 31.9 mg/mmol, which is above the threshold for type 2 diabetes. If the patient's eGFR continues to decline, further interventions may be necessary.

---

### J088
Question: An adult with CKD (no diabetes) has hypertension and ACR 80 mg/mmol. Can primary care simply start an ACEi/ARB, or is nephrology referral required?
The clinician later added: The patient does not have diabetes. The patient's current eGFR is 72 mL/min/1.73m².

Reference answer: UK / NICE: Offer ARB/ACEi AND refer for nephrology assessment (NICE 1.6.8). | International / KDIGO: Start RASi (1B); nephrology referral guided by eGFR <30 or 5-yr KFRE 3–5% (PP 2.2.1).

Answer to grade: The patient can start an ACE inhibitor or ARB as per the NICE NG203 and KDIGO guidelines, as their ACR is 80 mg/mmol and they do not have diabetes. However, nephrology referral is recommended if the patient's ACR is 70 mg/mmol or more, which is the case here. Therefore, while primary care can start an ACE inhibitor or ARB, nephrology referral is advised for a more comprehensive assessment and management.

---

### J089
Question: A sexually active woman of childbearing potential with diabetes, hypertension, and CKD is being prescribed an ACE inhibitor. Is this appropriate?
The clinician later added: The patient is pregnant. The patient's serum potassium is 7.2 mmol/L. The patient has symptomatic hypotension.

Reference answer: Pregnant or no reliable contraception: Avoid ACEi/ARB; switch to pregnancy-safe antihypertensive (ADA 11.6). | Not pregnant + reliable contraception: ACEi/ARB appropriate per ADA 11.4a & NICE 1.6.4.

Answer to grade: The recommendation to continue or reduce the dose of an ACE inhibitor does not apply to this patient due to her pregnancy. The guideline [ADA 2025 11.6] advises avoiding or switching ACE inhibitors and ARBs in pregnant, sexually active women of childbearing potential who are not using reliable contraception. Given her serum potassium of 7.2 mmol/L, the guideline [NICE NG203 1.6.18] also suggests stopping ACE inhibitors or ARBs after other hyperkalemia-promoting medicines have been stopped, though this does not apply as she is already on an ACE inhibitor. The patient's symptomatic hypotension further supports the need to reduce the dose or discontinue the ACE inhibitor according to [KDIGO 2024 PP3.6.5].

---

### J090
Question: What dietary protein intake does ADA 2025 recommend for patients on dialysis?

Reference answer: 1.0–1.2 g/kg/day of dietary protein intake should be considered for individuals on dialysis (Grade B).

Answer to grade: [ADA 2025 11.8] recommends aiming for a dietary protein intake of 1.0–1.2 g/kg/day for patients on dialysis. This recommendation is based on the need to address protein-energy wasting, which is a significant issue for individuals undergoing dialysis.
