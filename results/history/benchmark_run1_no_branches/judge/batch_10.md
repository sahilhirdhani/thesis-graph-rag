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

### J136
Question: How should an SGLT2 inhibitor be used in a patient with CKD who has polycystic kidney disease (ADPKD)?
The clinician later added: The patient's current eGFR is 108 mL/min/1.73m². The patient does not have diabetes. The patient is admitted with acute decompensated heart failure.

Reference answer: ADPKD without HF: Excluded from UKKA 1A trial-based recommendation; evidence uncertainty in ADPKD. | ADPKD + symptomatic HF: HF indication applies separately.

Answer to grade: The SGLT2 inhibitor should be started in this patient with chronic kidney disease (CKD) and polycystic kidney disease (ADPKD) who is admitted with acute decompensated heart failure, as per the UKKA 2023 guideline [UKKA 2023 implementation.acute_decompensated_heart_failure.1]. This recommendation applies because the patient's eGFR is 108 mL/min/1.73m² and they are experiencing acute decompensated heart failure. The UKKA guideline does not apply to patients with polycystic kidney disease, but since the patient has ADPKD, this recommendation does not apply. The NICE NG203 and ADA 2025 guidelines do not apply due to the patient's eGFR being above their threshold. If the patient were already taking an SGLT2 inhibitor, it would be continued until the need for dialysis or kidney transplantation arises, as per the UKKA 2023 guideline [UKKA 2023 implementation.people_with_or_without_dm_excluding_type_1.4].

---

### J137
Question: A sexually active woman of childbearing potential with diabetes, hypertension, and CKD is being prescribed an ACE inhibitor. Is this appropriate?
The clinician later added: The patient is pregnant. The patient's serum potassium is 4 mmol/L. The patient does not have symptomatic hypotension.

Reference answer: Pregnant or no reliable contraception: Avoid ACEi/ARB; switch to pregnancy-safe antihypertensive (ADA 11.6). | Not pregnant + reliable contraception: ACEi/ARB appropriate per ADA 11.4a & NICE 1.6.4.

Answer to grade: The recommendation to continue or offer an ACE inhibitor or ARB does not apply to this patient due to her pregnancy status. The ADA 2025 guidelines specifically advise avoiding ACE inhibitors or ARBs in pregnant, sexually active individuals of childbearing potential who are not using reliable contraception and, if used, should be switched prior to conception. Since the patient is pregnant, the use of an ACE inhibitor is not appropriate.

---

### J138
Question: A patient with CKD has eGFR 52 mL/min/1.73m2. Should they be started on an SGLT2 inhibitor?

Reference answer: T2D present: ADA 2025, NICE NG203, KDIGO 2024, and UKKA all support SGLT2i. | No diabetes & ACR < 22.6 mg/mmol: NICE NG203 (1.6.9) does NOT cover initiation here (and UKKA 1A requires ACR >=25 or symptomatic HF).

Answer to grade: The recommendation to start an SGLT2 inhibitor for this patient with CKD and an eGFR of 52 mL/min/1.73m² depends on whether the patient has type 2 diabetes (T2) and a urinary albumin-to-creatinine ratio (uACR) of 25 mg/mmol or more. [ADA 2025 11.5a] and [KDIGO 2024 R3.7.1] both recommend starting an SGLT2 inhibitor if the patient has type 2 diabetes and an eGFR ≥20 mL/min/1.73m², but this recommendation applies only if the uACR is 25 mg/mmol or more. [UKKA 2023 use.people_with_type_2_dm.1] and [UKKA 2023 use.people_without_dm.1] also recommend starting an SGLT2 inhibitor, but these recommendations apply only if the patient has type 2 diabetes and a uACR of 25 mg/mmol or more, or if the patient does not have diabetes and has a uACR of 25 mg/mmol or more. If the patient does not have type 2 diabetes or the uACR is less than 25 mg/mmol, then the recommendation does not apply. [UKKA 2023 use.people_without_dm.3] and [UKKA 2023 use.people_without_dm.2] suggest initiating SGLT2 inhibition to slow the progression of kidney disease, but these recommendations apply only if the eGFR is between 20.0–45.0 mL/min/1.73m², which does not apply to this patient.

---

### J139
Question: What dietary protein intake does ADA 2025 recommend for patients on dialysis?

Reference answer: 1.0–1.2 g/kg/day of dietary protein intake should be considered for individuals on dialysis (Grade B).

Answer to grade: The ADA 2025 guidelines do not specifically provide a recommendation for dietary protein intake for patients on dialysis. However, the KDIGO 2024 guidelines (KDIGO 2024-1.2) suggest a protein intake of 1.0-1.2 grams per kilogram of body weight per day for dialysis patients, which is also reflected in the NICE NG203 guidelines (NICE NG203-1.2.11).

---

### J140
Question: An adult with CKD (no diabetes) has hypertension and ACR 80 mg/mmol. Can primary care simply start an ACEi/ARB, or is nephrology referral required?
The clinician later added: The patient does not have diabetes. The patient's current eGFR is 45 mL/min/1.73m².

Reference answer: UK / NICE: Offer ARB/ACEi AND refer for nephrology assessment (NICE 1.6.8). | International / KDIGO: Start RASi (1B); nephrology referral guided by eGFR <30 or 5-yr KFRE 3–5% (PP 2.2.1).

Answer to grade: [NICE NG203 2021] recommends starting an ACE inhibitor or ARB for this patient, as they have hypertension and an ACR of 80 mg/mmol, which falls into ACR category A3. [KDIGO 2024] also supports starting an ACE inhibitor or ARB for similar conditions. However, [NICE NG203 2021] also recommends referring to nephrology if the ACR is 70 mg/mmol or more, which applies to this patient. Therefore, while primary care can start an ACE inhibitor or ARB, a nephrology referral is recommended for closer monitoring and management.

---

### J141
Question: In NICE NG203, if an adult with CKD starts an ACE inhibitor and 10 days later their eGFR drops by 18% (creatinine rises 20%) while K+ is 4.8 mmol/L, should the ACEi dose be modified, and when should repeat labs be checked?

Reference answer: Do not modify the ACEi dose (eGFR drop <25% and creatinine rise <30%). Measurements are repeated 1–2 weeks after starting/dose increase (and K+ <6.0).

Answer to grade: [NICE NG203 1.6.20] The ACEi dose should not be modified as the eGFR drop is less than 25%. [NICE NG203 1.6.19] Repeat labs should be checked in 1 to 2 weeks to monitor the eGFR and serum creatinine. If the patient's eGFR continues to decline or serum creatinine increases further, further action may be needed.

---

### J142
Question: A patient with T2D and CKD has eGFR 40 and is on metformin + SGLT2i, but HbA1c remains above individualized target. What does KDIGO 2024 recommend next, and which drug class property should guide selection?
The clinician later added: The patient's urine albumin-to-creatinine ratio (ACR) is 0 mg/mmol. The patient is not planning prolonged or intermittent fasting. The patient is not taking an ACE inhibitor or ARB.

Reference answer: Add a long-acting GLP-1 RA (Rec 3.9.1, 1B), prioritizing agents with documented cardiovascular benefits (PP 3.9.1).

Answer to grade: [KDIGO 2024 R3.7.1] recommends starting an SGLT2 inhibitor, as the patient has T2D, CKD, and an eGFR of 40 mL/min/1.73m². [KDIGO 2024 R3.9.1] suggests starting a GLP-1 receptor agonist if the individualized glycemic target is not achieved despite metformin and SGLT2i use. Since the patient's ACR is 0 mg/mmol, neither finerenone [KDIGO 2024 PP3.8.2] nor [KDIGO 2024 PP3.8.4] apply. If the patient has hypertension, [KDIGO 2024 R3.6.3] would recommend an ACE inhibitor or ARB, but this is unknown. The property of the drug class to guide selection is the potential benefits on kidney function and cardiovascular outcomes, with SGLT2 inhibitors being prioritized for this patient.

---

### J143
Question: Should a dipstick test be used to screen for proteinuria/albuminuria in a patient at risk of CKD?

Reference answer: Child or standard dipstick: Both NICE (1.1.10/1.1.11) and ADA (p.3) advise against standard dipstick; use lab spot UACR. | Adult + ACR-specific strip: NICE 1.1.11 permits ACR-capable strips.

Answer to grade: [KDIGO 2024 R1.2.4.1] does not recommend using a dipstick test for proteinuria/albuminuria screening in patients at risk of CKD. Instead, it suggests using validated GFR estimating equations and urine albumin measurement. [NICE NG203 1.1.15] recommends offering testing for CKD using eGFRcreatinine and ACR if unexplained proteinuria is an incidental finding on a reagent strip. However, if the proteinuria is not an incidental finding, a dipstick test is not recommended. [KDIGO 2024 rationale] emphasizes the need for more sensitive and standardized methods for detecting proteinuria, such as quantitative laboratory measurements or validated point-of-care devices, rather than relying on dipstick tests.

---

### J144
Question: Should a patient with CKD and T2D who takes an SGLT2 inhibitor have routine early eGFR/potassium blood tests within 2 weeks?
The clinician later added: The eGFR has fallen by 16% from baseline.

Reference answer: SGLT2i alone, low hypovolemia risk: Routine early lab check not required (UKKA 1C). | Concurrent RASi start or high hypovolemia risk: Early clinical review / 1–2 week lab check advised.

Answer to grade: The patient should have a creatinine-based eGFR test within 2 weeks to exclude acute deterioration, as per [NICE NG203 1.3.4]. This recommendation applies because the eGFR has fallen by 16% from baseline, which is a new finding of reduced GFR. If an ACE inhibitor or ARB is started or its dose increased, the patient should also have routine early eGFR and potassium blood tests within 2 weeks, as per [NICE NG203 1.6.14]. However, since this information is not available, the recommendation to monitor eGFR and potassium specifically due to starting or increasing an RAS antagonist does not apply. The patient's SGLT2 inhibitor use does not require routine early eGFR or potassium checks, as per the UKKA 2023 implementation guidelines.

---

### J145
Question: According to ADA 2025, how often should UACR and eGFR be assessed in a patient with type 2 diabetes for screening?

Reference answer: Assess spot UACR and eGFR in all people with type 2 diabetes regardless of treatment (annual screening; Grade B).

Answer to grade: [ADA 2025 11.1a] According to the ADA 2025 guidelines, UACR and eGFR should be assessed in all people with type 2 diabetes regardless of treatment. [ADA 2025 11.1b] For individuals with established chronic kidney disease, monitoring should occur 1 to 4 times per year depending on the stage of kidney disease. If the patient has established chronic kidney disease, the frequency of assessment should be 1 to 4 times per year. If the patient does not have established chronic kidney disease, the assessment should be performed at the initial screening and may be repeated based on clinical judgment.

---

### J146
Question: According to NICE NG203, at what serum potassium level should a renin-angiotensin system antagonist be stopped in adults with CKD?

Reference answer: Stop RAS antagonists if serum potassium increases to 6.0 mmol/litre or more and other hyperkalemia-promoting medicines have been discontinued.

Answer to grade: [NICE NG203 1.6.15 2021, p.37] According to NICE NG203, a renin-angiotensin system antagonist should not be started in adults with CKD if their pretreatment serum potassium concentration is greater than 5.0 mmol/litre. [NICE NG203 1.6.18 2014, p.37] If the serum potassium concentration increases to 6.0 mmol/litre or more and other medicines known to promote hyperkalaemia have been discontinued, renin-angiotensin system antagonists should be stopped.

---

### J147
Question: What does UKKA 2023 recommend if a patient taking an SGLT2 inhibitor develops diabetic ketoacidosis (DKA)?

Reference answer: Discontinue SGLT-2 inhibitors immediately when an individual develops DKA (Grade 1A).

Answer to grade: The UKKA 2023 guidelines recommend stopping the SGLT2 inhibitor if the patient develops diabetic ketoacidosis (DKA) [UKKA 2023 implementation.diabetic_ketoacidosis.3]. This recommendation overrides other guidelines that suggest continuing or temporarily withholding the SGLT2 inhibitor under different circumstances. If the patient's DKA is due to dehydration or an infection, the benefits of re-introducing the SGLT2 inhibitor should be discussed with the patient and clinical team [UKKA 2023 implementation.diabetic_ketoacidosis.4].

---

### J148
Question: A patient with CKD and T2D develops a 22% rise in serum creatinine 2 weeks after starting an ACE inhibitor. Should it be stopped?

Reference answer: No volume depletion & K+ < 6.0: Both ADA 2025 and NICE NG203 agree: continue RASi without dose reduction. | Volume depletion present: Address volume depletion / reconsider RASi.

Answer to grade: Based on the guidelines provided, the ACE inhibitor should not be stopped in this case. The rise in serum creatinine by 22% is less than the 30% threshold mentioned in both the KDIGO and NICE guidelines. Additionally, the ADA guidelines support the continued use of ACE inhibitors and ARBs for increases in serum creatinine up to 30% in the absence of volume depletion. Therefore, the ACE inhibitor can be continued, and the patient should be monitored closely.

---

### J149
Question: In NICE NG203, if an adult with CKD starts an ACE inhibitor and 10 days later their eGFR drops by 18% (creatinine rises 20%) while K+ is 4.8 mmol/L, should the ACEi dose be modified, and when should repeat labs be checked?

Reference answer: Do not modify the ACEi dose (eGFR drop <25% and creatinine rise <30%). Measurements are repeated 1–2 weeks after starting/dose increase (and K+ <6.0).

Answer to grade: According to NICE NG203, if an adult with CKD experiences a significant drop in eGFR (18%) and an increase in creatinine (20%) after starting an ACE inhibitor, the dose should be modified. The guideline recommends checking repeat labs in 2-4 weeks to monitor the patient's response and adjust the treatment as necessary.

---

### J150
Question: When starting an ACEi or ARB in a patient with diabetes and CKD, how soon should serum creatinine and potassium be monitored?
The clinician later added: The eGFR has fallen by 22.5% from baseline. The patient's urine albumin-to-creatinine ratio (ACR) is 4.4 mg/mmol.

Reference answer: ADA 2025: 7–14 days after initiation/dose change (supersedes ADA 2024). | NICE NG203: 1–2 weeks after starting/dose increase (p.37, 1.6.14). | KDIGO 2024: 2–4 weeks after initiation/dose increase (p.44, PP 3.6.2).

Answer to grade: Based on the evidence, the patient's eGFR has fallen by 22.5% from baseline, which is less than the 25% threshold recommended by [NICE NG203 1.6.20]. Therefore, there is no immediate need to monitor serum creatinine and potassium levels after starting an ACEi or ARB. However, if the patient's eGFR were to drop by more than 25%, [NICE NG203 1.6.20] recommends repeating the eGFR and serum creatinine test in 1 to 2 weeks. Additionally, since the patient has a urine albumin-to-creatinine ratio (uACR) of 4.4 mg/mmol, which is above the threshold of 3.39 mg/mmol, [ADA 2025 11.5c] suggests monitoring potassium levels.
