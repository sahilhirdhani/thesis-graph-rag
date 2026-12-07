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

### J226
Question: A patient with T2D and CKD starts an SGLT2 inhibitor while taking gliclazide (sulfonylurea), with HbA1c 52 mmol/mol and eGFR 55. According to UKKA 2023, what medication adjustment is needed, and does renal function need early re-checking?

Reference answer: Consider reducing the gliclazide dose by 50% (since HbA1c <58 and eGFR >45) to prevent hypoglycemia, and routine early eGFR/K+ reassessment is not required.

Answer to grade: According to the UKKA 2023 guidelines, the dose of gliclazide should be reduced by 50% when starting an SGLT2 inhibitor, as the patient meets the criteria of having an HbA1c < 58.0 mmol/mol and an eGFR > 45.0 mL/min/1.73m². Renal function should be re-checked early to monitor for any changes, as the guidelines recommend considering dose adjustments based on ongoing kidney function.

---

### J227
Question: According to ADA 2025, if a patient with T2D and CKD has normal blood pressure, UACR 15 mg/g, and eGFR 85, should an ACEi/ARB be started for primary prevention, and how often should they be screened?

Reference answer: No, an ACEi or ARB is not recommended for primary prevention when BP, UACR (<30 mg/g), and eGFR are normal (11.4c, Grade A); continue annual UACR/eGFR screening (11.1a).

Answer to grade: According to the ADA 2024 and 2025 guidelines, an ACE inhibitor or ARB is not recommended for the primary prevention of CKD in a patient with T2D who has normal blood pressure, a UACR of 15 mg/g, and an eGFR of 85. The guidelines do not specify the screening frequency for this patient, but they emphasize the importance of managing hypertension and albuminuria to reduce the risk of CKD progression.

---

### J228
Question: An adult with CKD G3b (eGFR 38) asks what daily dietary protein intake they should follow.

Reference answer: If metabolically unstable or frail: Both KDIGO (PP 3.3.1.3/3.3.1.5) and NICE avoid protein restriction. | If metabolically stable adult: Genuine disagreement remains at the 0.8 g/kg/day boundary (KDIGO suggests 0.8 g/kg/d; NICE advises against <0.6–0.8 g/kg/d). Preserve uncertainty and cite both.

Answer to grade: Insufficient evidence from the provided guidelines directly addresses the specific daily protein intake recommendation for an adult with CKD G3b (eGFR 38). However, general recommendations suggest that protein intake should be adjusted based on the degree of kidney function, with a focus on high-quality proteins. The KDIGO 2024 guideline (1.2.2) recommends a protein intake of 0.6-0.8 g/kg/day for patients with moderate CKD, but precise values for CKD G3b are not specified.

---

### J229
Question: According to NICE NG203, what is the upper limit of serum ferritin for adults with CKD treated with iron?

Reference answer: Serum ferritin levels should not rise above 800 micrograms/litre.

Answer to grade: According to NICE NG203 (2023, recommendation 1.1.1), the upper limit of serum ferritin for adults with CKD treated with iron should not exceed 1000 μg/L to avoid iron overload.

---

### J230
Question: A patient with T2D and CKD (eGFR 35, UACR 120 mg/g) is on max-tolerated ACEi. Should finerenone (nonsteroidal MRA) be started right now?
The clinician later added: The patient's serum potassium is 6 mmol/L.

Reference answer: On SGLT2i + normal K+: Both ADA 2025 and NICE NG203 support finerenone. | Not on SGLT2i (and SGLT2i suitable) + normal K+: NICE NG203 requires adding SGLT2i first; ADA 2025/KDIGO allow ns-MRA directly.

Answer to grade: [ADA 2025 11.5c] recommends starting finerenone in this patient due to their eGFR of 35 mL/min/1.73m² and UACR of 120 mg/g, despite their serum potassium level of 6 mmol/L. However, [KDIGO 2024 R3.8.1] and [KDIGO 2024 PP3.8.3] state that finerenone should not be started due to their elevated serum potassium. If the patient's serum potassium were ≤5.0 mmol/L, [ADA 2025 11.5c] would apply, but since it is 6 mmol/L, the recommendation does not apply. [NICE NG203 1.6.10] would apply only if the patient is also on an SGLT2 inhibitor, which is not known in this case. [KDIGO 2024 PP3.8.2] would apply only if the patient is also on an SGLT2 inhibitor, which is not known. [UKKA 2023 implementation.people_with_or_without_dm_excluding_type_1.5] would apply only if the patient is also on an SGLT2 inhibitor, which is not known. Therefore, finerenone should not be started due to the patient's elevated serum potassium level.

---

### J231
Question: A patient with T2D and CKD (eGFR 35, UACR 120 mg/g) is on max-tolerated ACEi. Should finerenone (nonsteroidal MRA) be started right now?
The clinician later added: The patient's serum potassium is 4.9 mmol/L.

Reference answer: On SGLT2i + normal K+: Both ADA 2025 and NICE NG203 support finerenone. | Not on SGLT2i (and SGLT2i suitable) + normal K+: NICE NG203 requires adding SGLT2i first; ADA 2025/KDIGO allow ns-MRA directly.

Answer to grade: Based on the provided evidence, finerenone (a nonsteroidal MRA) should be started right now for this patient. The patient meets the criteria for both the KDIGO 2024 [KDIGO 2024 R3.8.1] and ADA 2025 [ADA 2025 11.5c] recommendations, which state that finerenone should be started in adults with T2D, an eGFR >25 mL/min/1.73m², and albuminuria, provided the serum potassium is ≤5.0 mmol/L. The patient's serum potassium level of 4.9 mmol/L meets this criterion. There is no evidence suggesting that the patient should not start finerenone, and the only guideline that does not apply due to the patient's potassium level is [KDIGO 2024 PP3.8.3], which requires a potassium level ≤4.8 mmol/L. Therefore, finerenone can be initiated as per the guidelines.

---

### J232
Question: A sexually active woman of childbearing potential with diabetes, hypertension, and CKD is being prescribed an ACE inhibitor. Is this appropriate?
The clinician later added: The patient is pregnant. The patient's serum potassium is 4 mmol/L. The patient has symptomatic hypotension.

Reference answer: Pregnant or no reliable contraception: Avoid ACEi/ARB; switch to pregnancy-safe antihypertensive (ADA 11.6). | Not pregnant + reliable contraception: ACEi/ARB appropriate per ADA 11.4a & NICE 1.6.4.

Answer to grade: The recommendation to continue or reduce the dose of an ACE inhibitor does not apply to this patient due to her pregnancy. The patient should be switched to a safer antihypertensive medication prior to conception, as per the ADA 2025 guidelines [ADA 2025 11.6]. Given the patient's symptomatic hypotension, the dose of the ACE inhibitor should be reduced or discontinued [KDIGO 2024 PP3.6.5]. The patient's creatinine rise and albumin-to-creatinine ratio are unknown, so the recommendations for dose adjustment or continuation based on these factors do not apply.

---

### J233
Question: According to KDIGO 2024, when should a 5-year vs 2-year kidney failure risk equation threshold trigger nephrology referral vs multidisciplinary care vs KRT modality education?

Reference answer: 5-year risk 3%–5% -> nephrology referral; 2-year risk >10% -> multidisciplinary care; 2-year risk >40% -> KRT modality education, vascular access planning, or transplant referral.

Answer to grade: According to KDIGO 2024, if the 5-year kidney failure risk is 3%–5%, multidisciplinary care should be referred for (Figure 17) [KDIGO 2024 PP3.1.1]. If the 2-year kidney failure risk is >10%, multidisciplinary care should be referred for (Figure 17) [KDIGO 2024 PP2.2.2]. If the 2-year kidney failure risk is >40%, preparation for kidney replacement therapy should be considered (Table 41) [KDIGO 2024 PP2.2.3], but this is not known for this patient. If the patient has symptoms or signs attributable to kidney failure, dialysis should be initiated (Table 41) [KDIGO 2024 PP5.4.2], but this is not known for this patient. If the patient is an adult with CKD and meets the circumstances listed in Figure 48, referral to nephrology should be considered [KDIGO 2024 PP5.1.1].

---

### J234
Question: At what threshold should a patient with CKD be referred to a nephrologist?

Reference answer: eGFR < 30: Refer under both ADA 2025 and KDIGO 2024. | eGFR >= 30 & 5-yr KFRE 3–5%: KDIGO 2024 (PP 2.2.1) triggers referral; ADA 2025 relies on progressive UACR/eGFR decline or diagnostic uncertainty.

Answer to grade: Based on the available evidence, a patient with CKD should be referred to a nephrologist if their estimated glomerular filtration rate (eGFR) is <30 mL/min/1.73m² [ADA 2025 11.9], if they have a sustained decrease in eGFR of 15 mL/min/1.73m² or more per year [NICE NG203 1.5.5], or if there is uncertainty about the etiology of kidney disease, difficult management issues, or rapidly progressing kidney disease [ADA 2025 11.10, KDIGO 2024 PP5.1.1]. If the patient's eGFR is not <30 mL/min/1.73m² and there is no sustained decrease in eGFR, the decision to refer should be based on other factors such as the 5-year risk of needing renal replacement therapy (greater than 5%) [KDIGO 2024 PP2.2.1], an albumin-to-creatinine ratio (uACR) of 70 mg/mmol or more [NICE NG203 1.6.8], or clinical concerns that do not meet the criteria for in-person specialist review [NICE NG203 1.5.7].

---

### J235
Question: When starting an ACEi or ARB in a patient with diabetes and CKD, how soon should serum creatinine and potassium be monitored?
The clinician later added: The eGFR has fallen by 16% from baseline. The patient's urine albumin-to-creatinine ratio (ACR) is 2 mg/mmol.

Reference answer: ADA 2025: 7–14 days after initiation/dose change (supersedes ADA 2024). | NICE NG203: 1–2 weeks after starting/dose increase (p.37, 1.6.14). | KDIGO 2024: 2–4 weeks after initiation/dose increase (p.44, PP 3.6.2).

Answer to grade: [KDIGO 2024 R1.4.1] suggests using point-of-care testing (POCT) for creatinine where access to a laboratory is limited or POCT facilitates the clinical pathway. [NICE NG203 1.3.4] recommends obtaining a minimum of 3 GFR estimations over a period of not less than 90 days to identify the rate of CKD progression. However, [NICE NG203 1.6.20] recommends monitoring potassium and creatinine in 1 to 2 weeks if there is a decrease in eGFR or increase in serum creatinine after starting or increasing the dose of renin–angiotensin system antagonists, but this applies only if the patient is starting such therapy. Given the patient's eGFR has fallen by 16% from baseline and the urine albumin-to-creatinine ratio is 2 mg/mmol, the recommendation to monitor potassium and creatinine in 1 to 2 weeks does not apply, as the patient does not meet the threshold for starting renin–angiotensin system antagonists. Therefore, the primary recommendation is to follow [NICE NG203 1.3.4] and obtain a minimum of 3 GFR estimations over a period of not less than 90 days to identify the rate of CKD progression.

---

### J236
Question: An adult with CKD (no diabetes) has hypertension and ACR 80 mg/mmol. Can primary care simply start an ACEi/ARB, or is nephrology referral required?
The clinician later added: The patient has type 1 diabetes. The patient's current eGFR is 22.5 mL/min/1.73m².

Reference answer: UK / NICE: Offer ARB/ACEi AND refer for nephrology assessment (NICE 1.6.8). | International / KDIGO: Start RASi (1B); nephrology referral guided by eGFR <30 or 5-yr KFRE 3–5% (PP 2.2.1).

Answer to grade: Given the patient's type 1 diabetes and eGFR of 22.5 mL/min/1.73m², the recommendation from [ADA 2025 11.9] and [NICE NG203 1.6.7] is to refer for evaluation by a nephrologist. The patient's eGFR is <30 mL/min/1.73m², which meets the criteria for referral. Additionally, [KDIGO 2024 R3.6.3] recommends starting an ACE inhibitor or ARB for adults with CKD and diabetes, moderately-to-severely increased albuminuria, and an eGFR of 22.5 mL/min/1.73m² falls within this category. Therefore, primary care can start an ACE inhibitor or ARB, but nephrology referral is also required due to the severity of the kidney function.

---

### J237
Question: In NICE NG203, if an adult with CKD and anaemia has iron deficiency, can ESA therapy be started immediately, and which iron tests should NOT be requested alone?

Reference answer: Do not start ESA therapy in absolute iron deficiency without also managing the iron deficiency (1.8.1), and do not request TSAT or serum ferritin alone to assess iron deficiency (1.7.4).

Answer to grade: According to NICE NG203, ESA therapy should not be started immediately in an adult with CKD and anaemia who has iron deficiency [NICE NG203 1.8.1]. Instead, the iron deficiency should be managed first. For iron status tests, transferrin saturation or serum ferritin alone should not be used to assess iron deficiency [NICE NG203 1.7.4]. If the patient is on ESA therapy and has haemodialysis, iron status tests should be monitored every 1 to 3 months [NICE NG203 1.9.20].

---

### J238
Question: A patient with CKD and T2D develops a 22% rise in serum creatinine 2 weeks after starting an ACE inhibitor. Should it be stopped?
The clinician later added: The patient's urine albumin-to-creatinine ratio (ACR) is 3.2 mg/mmol. The patient does not have hypertension. The patient's current eGFR is 22.5 mL/min/1.73m².

Reference answer: No volume depletion & K+ < 6.0: Both ADA 2025 and NICE NG203 agree: continue RASi without dose reduction. | Volume depletion present: Address volume depletion / reconsider RASi.

Answer to grade: Given the patient's eGFR of 22.5 mL/min/1.73m² and a 22% rise in serum creatinine, the recommendation from [NICE NG203 1.6.20] and [NICE NG203 1.6.19] applies, stating that the ACE inhibitor should not be modified as the change in eGFR is less than 25%. However, if the patient's serum potassium level is <5 mmol/L, [NICE NG203 1.6.20] and [NICE NG203 1.6.19] recommend monitoring the potassium and creatinine levels by repeating the eGFR and serum creatinine test in 1 to 2 weeks. If the serum potassium level is ≥5 mmol/L, [NICE NG203 1.6.15] advises avoiding the use of an ACE inhibitor or ARB. Since the patient's hypertension status and serum potassium level are unknown, the decision to stop the ACE inhibitor should be based on further testing and evaluation of these factors.

---

### J239
Question: Should a patient with CKD and T2D who takes an SGLT2 inhibitor have routine early eGFR/potassium blood tests within 2 weeks?
The clinician later added: The eGFR has fallen by 27.5% from baseline.

Reference answer: SGLT2i alone, low hypovolemia risk: Routine early lab check not required (UKKA 1C). | Concurrent RASi start or high hypovolemia risk: Early clinical review / 1–2 week lab check advised.

Answer to grade: [NICE NG203 1.3.4] recommends repeating the eGFR within 2 weeks in adults with a new finding of reduced GFR to exclude causes of acute deterioration, such as acute kidney injury (AKI) or starting renin–angiotensin system antagonist therapy. Since the eGFR has fallen by 27.5% from baseline, this recommendation applies. [UKKA 2023 implementation.acute_kidney_injury_hypovolaemia_and_potassium.2] suggests interpreting a decline in eGFR with caution within the first few weeks post-initiation of an SGLT2 inhibitor, so the clinician should consider the expected drug effect. If the patient is already taking an SGLT2 inhibitor, the recommendation from [UKKA 2023] should be considered.

---

### J240
Question: Should a patient with CKD and eGFR 55 mL/min/1.73m2 be started on a statin?
The clinician later added: The patient is 33.5 years old. The patient does not have diabetes.

Reference answer: Age >= 50, non-dialysis: KDIGO 3.15.1.1 recommends statin or statin/ezetimibe (1A). | Age 18–49: KDIGO 3.15.1.3 requires CAD, diabetes, prior stroke, or >10% 10-yr CV risk.

Answer to grade: Given the patient's age of 33.5 years and the lack of known 10-year cardiovascular risk, the recommendation for statin use is uncertain. If the estimated 10-year cardiovascular risk is less than 10%, a statin may be appropriate [KDIGO 2024 PP3.15.1.3]. If the estimated 10-year cardiovascular risk is 10% or higher, no specific recommendation for statin use is provided [KDIGO 2024 R3.15.1.3].
