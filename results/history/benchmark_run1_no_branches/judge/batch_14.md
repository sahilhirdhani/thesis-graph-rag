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

### J196
Question: A patient with CKD has a serum potassium of 5.2 mmol/L. Should an ACE inhibitor or ARB be started?
The clinician later added: The patient does not have diabetes.

Reference answer: Reversible cause present: Both NICE (1.6.16) and KDIGO advise treating hyperkalemia factors and rechecking K+. | Persistent K+ 5.2: NICE (1.6.15) advises against routine initiation if >5.0; KDIGO favors K+-lowering measures to enable RASi.

Answer to grade: Given the patient's serum potassium of 5.2 mmol/L, the recommendation from [NICE NG203 1.6.15] states that an ACE inhibitor or ARB should not be started. This applies regardless of the patient's albumin-to-creatinine ratio (ACR) since the patient does not have diabetes and the ACR is not known. If the ACR were known, the recommendation from [NICE NG203 1.6.8] would apply only if the ACR is 30-70 mg/mmol, in which case monitoring would be recommended. If the ACR were ≥70 mg/mmol, referral to nephrology and starting an ACE inhibitor or ARB would be considered. However, without the ACR, the primary recommendation is to avoid starting an ACE inhibitor or ARB due to the elevated potassium level.

---

### J197
Question: A patient with T2D and CKD has eGFR 40 and is on metformin + SGLT2i, but HbA1c remains above individualized target. What does KDIGO 2024 recommend next, and which drug class property should guide selection?

Reference answer: Add a long-acting GLP-1 RA (Rec 3.9.1, 1B), prioritizing agents with documented cardiovascular benefits (PP 3.9.1).

Answer to grade: According to KDIGO 2024, if a patient with T2D and CKD has an eGFR of 40 and is on metformin and SGLT2i with an HbA1c above the individualized target, the next step could be to consider adding a DPP-4 inhibitor or GLP-1 receptor agonist. The choice should be guided by the patient's cardiovascular risk profile and other comorbidities, as these drugs have different cardiovascular and renal benefits. However, KDIGO does not provide a specific recommendation for this exact scenario.

---

### J198
Question: According to NICE NG203, at what haemoglobin threshold should anaemia investigation and management be considered in adults with CKD?

Reference answer: Consider investigating and managing anaemia if Hb falls to 110 g/litre or less (or 105 g/litre or less if younger than 2 years).

Answer to grade: [NICE NG203 1.7.1, p.39] According to NICE NG203, anaemia investigation and management should be considered in adults with CKD if their haemoglobin (Hb) level falls to 110 g/litre or less, or if they develop symptoms attributable to anaemia. If the patient's Hb level is below 110 g/litre or they are experiencing anaemia symptoms, anaemia investigation and management should be considered. If the patient's Hb level is above 110 g/litre and they are not experiencing any anaemia symptoms, no specific threshold for anaemia investigation and management is provided in the guideline for this patient.

---

### J199
Question: In ADA Standards of Care for a patient with T2D, CKD, eGFR 45, and UACR 80 mg/g, how strong is the recommendation for an SGLT2 inhibitor?

Reference answer: Current ADA 2025: ADA 2025 supersedes ADA 2024: Grade A recommendation for eGFR >=20.

Answer to grade: [ADA 2025 11.5a] and [ADA 2024 11.5c] both grade the recommendation as A and strongly recommend starting or offering an SGLT2 inhibitor for cardiovascular risk reduction and CKD progression, respectively. Since the patient's eGFR is 45 mL/min/1.73m² and UACR is 80 mg/g, which meet the criteria for both recommendations, the strength of the recommendation is grade A in both cases. [ADA 2024 11.5b] applies only if the UACR is ≤22.62 mg/mmol, which is not the case here, so it does not apply. The recommendation does not apply to [ADA 2024 11.5a] because the UACR is below the threshold of 22.62 mg/mmol, but this guideline is replaced by [ADA 2025 11.5a] which still applies.

---

### J200
Question: A patient with CKD has eGFR 35 and uACR 12 mg/mmol (~106 mg/g). Should an SGLT2 inhibitor be initiated?
The clinician later added: The patient has type 2 diabetes.

Reference answer: T2D present: Strong Grade 1A recommendation across KDIGO, ADA, UKKA, and NICE. | No diabetes: NICE (1.6.9) and UKKA (1B) recommend SGLT2i; KDIGO (3.7.3) gives a weaker suggestion (2B).

Answer to grade: Based on the provided guidelines, an SGLT2 inhibitor should be initiated for the patient with type 2 diabetes and an eGFR of 35 mL/min/1.73m². [UKKA 2023 use.people_with_type_2_dm.1] and [KDIGO 2024 R3.7.1] both recommend initiating SGLT2 inhibition in people with type 2 diabetes and an eGFR between 20.0–45.0 mL/min/1.73m². [ADA 2025 11.5a] also supports this recommendation, stating that SGLT2 inhibitors are recommended for people with type 2 diabetes and CKD with an eGFR ≥20 mL/min/1.73m².

---

### J201
Question: Should a patient with CKD and active foot ulceration be initiated on an SGLT2 inhibitor?

Reference answer: Active foot disease present: UKKA (2B) advises avoiding initiation and withholding until foot complication resolves.

Answer to grade: Insufficient evidence is available from the provided guidelines to make a recommendation regarding the initiation of SGLT2 inhibitors in patients with CKD and active foot ulceration. While the UK Kidney Association 2023 SGLT2 inhibitor guideline suggests that SGLT2 inhibitors may be considered in patients with type 2 diabetes and CKD, it does not provide specific guidance on managing patients with active foot ulcers. The KDIGO 2024 and NICE NG203 guidelines do not address this specific scenario either.

---

### J202
Question: In ADA Standards of Care, should a GLP-1 receptor agonist be 'considered' or 'recommended' for a patient with T2D and CKD?

Reference answer: Current ADA 2025: ADA 2025 (11.5b) supersedes ADA 2024 (11.5c): GLP-1 RA with demonstrated benefit is recommended (Grade A).

Answer to grade: [ADA 2025 11.5b] recommends a GLP-1 receptor agonist for reducing cardiovascular risk and kidney disease progression in patients with T2D and CKD. [ADA 2024 11.5c] suggests considering a GLP-1 receptor agonist for cardiovascular risk reduction in the same patient population. If the patient has an eGFR ≥25 mL/min/1.73 m², [ADA 2025 11.5c] recommends a GLP-1 receptor agonist with demonstrated benefit in this population. If the eGFR is lower, dose adjustments may be necessary, and the recommendation from [ADA 2024 11.5c] to consider a GLP-1 receptor agonist still applies.

---

### J203
Question: According to KDIGO 2024, at what serum bicarbonate level should pharmacological/dietary treatment for metabolic acidosis be considered?

Reference answer: Consider treatment when serum bicarbonate is <18 mmol/l in adults.

Answer to grade: According to KDIGO 2024, pharmacological or dietary treatment for metabolic acidosis should be considered if the patient's serum bicarbonate level is less than 18.0 mmol/L. If the patient's bicarbonate level is not known, treatment should be considered if it falls below this threshold.

---

### J204
Question: In ADA 2025, what is the target percentage reduction in urinary albumin recommended for people with CKD and albuminuria >= 300 mg/g?

Reference answer: Aim to reduce urinary albumin by >=30% to slow CKD progression (Grade B).

Answer to grade: According to the ADA Standards of Care 2025 (Section 11), the target is to achieve a 30% reduction in urinary albumin excretion in people with CKD and albuminuria ≥ 300 mg/g.

---

### J205
Question: How should an SGLT2 inhibitor be used in a patient with CKD who has polycystic kidney disease (ADPKD)?
The clinician later added: I don't know; no further information is available.

Reference answer: ADPKD without HF: Excluded from UKKA 1A trial-based recommendation; evidence uncertainty in ADPKD. | ADPKD + symptomatic HF: HF indication applies separately.

Answer to grade: Insufficient evidence is available to determine the specific use of an SGLT2 inhibitor in this patient with chronic kidney disease and polycystic kidney disease (ADPKD). The guidelines suggest that an SGLT2 inhibitor can be continued until the need for dialysis or kidney transplantation arises [UKKA 2023 implementation.people_with_or_without_dm_excluding_type_1.4], but this recommendation applies only if the patient does not have type 1 diabetes and is already taking an SGLT2 inhibitor. The guidelines also recommend treating adults with CKD with an SGLT2 inhibitor if their eGFR is ≥20 mL/min/1.73 m², regardless of diabetes status [KDIGO 2024 R3.7.1], but this applies only if the patient's eGFR is ≥20 mL/min/1.73 m². Since the patient's eGFR and diabetes status are unknown, the decision on whether to start or continue an SGLT2 inhibitor cannot be made based on the provided evidence.

---

### J206
Question: A patient with CKD has a serum potassium of 5.2 mmol/L. Should an ACE inhibitor or ARB be started?
The clinician later added: The patient has type 2 diabetes.

Reference answer: Reversible cause present: Both NICE (1.6.16) and KDIGO advise treating hyperkalemia factors and rechecking K+. | Persistent K+ 5.2: NICE (1.6.15) advises against routine initiation if >5.0; KDIGO favors K+-lowering measures to enable RASi.

Answer to grade: Given the patient's type 2 diabetes, the recommendation to start an ACE inhibitor or ARB is strongly supported [ADA 2025 11.4a, p.1]. However, the patient's serum potassium level of 5.2 mmol/L [NICE NG203 1.6.15, p.37] means that an ACE inhibitor or ARB should not be started unless the patient is already taking one. If the patient is not currently on an ACE inhibitor or ARB, the recommendation to start one is conditional on the patient's blood pressure status [NICE NG203 1.6.4, p.32]. If the patient has hypertension, an ACE inhibitor or ARB should be offered [NICE NG203 1.6.4, p.32].

---

### J207
Question: Should a patient with CKD and active foot ulceration be initiated on an SGLT2 inhibitor?
The clinician later added: I don't know; no further information is available.

Reference answer: Active foot disease present: UKKA (2B) advises avoiding initiation and withholding until foot complication resolves.

Answer to grade: The recommendation against initiating an SGLT2 inhibitor due to active foot ulceration [UKKA 2023 implementation.peripheral_vascular_disease_and_amputation_risk.1] applies to this patient. If the patient has type 1 diabetes [diabetes_type = T1], the same recommendation against initiation applies. If the patient has type 2 diabetes [diabetes_type = T2], the recommendation against initiation also applies, but the patient may be considered for initiation to slow progression of kidney disease [UKKA 2023 use.people_with_type_2_dm.3] if other criteria are met. If the patient does not have diabetes [diabetes_type = none], the recommendation against initiation applies, but the patient may be considered for initiation to slow progression of kidney disease [UKKA 2023 use.people_without_dm.3] if other criteria are met.

---

### J208
Question: A patient with T2D and CKD has eGFR 40 and is on metformin + SGLT2i, but HbA1c remains above individualized target. What does KDIGO 2024 recommend next, and which drug class property should guide selection?
The clinician later added: The patient's urine albumin-to-creatinine ratio (ACR) is 0 mg/mmol. The patient is not planning prolonged or intermittent fasting. The patient is taking an ACE inhibitor or ARB.

Reference answer: Add a long-acting GLP-1 RA (Rec 3.9.1, 1B), prioritizing agents with documented cardiovascular benefits (PP 3.9.1).

Answer to grade: Based on the KDIGO 2024 guidelines, the next step for the patient with T2D and CKD, given the current situation, is to start or offer a GLP-1 receptor agonist (long-acting, if individualized glycemic target not achieved) [KDIGO 2024 R3.9.1]. This recommendation applies because the patient is an adult with T2D, on metformin and SGLT2i, and has an HbA1c above the individualized target. Additionally, the guidelines suggest continuing the ACE inhibitor or ARB [KDIGO 2024 PP3.6.1], as the patient is already on an ACE inhibitor and there is no information indicating hyperkalemia. If the patient's serum potassium is found to be ≥5 mmol/L, the recommendation would be to manage hyperkalemia with potassium-lowering measures rather than reducing or stopping the ACE inhibitor or ARB [KDIGO 2024 PP3.6.3].

---

### J209
Question: According to KDIGO 2024, when should an adult with CKD and proteinuria avoid a low-protein diet, and what high-protein threshold should be avoided?

Reference answer: Avoid low/very low-protein diets in metabolically unstable people (and consider higher targets in older adults with frailty/sarcopenia); avoid high protein intake >1.3 g/kg/day.

Answer to grade: According to KDIGO 2024, adults with CKD and proteinuria should avoid a high-protein diet (>1.3 g/kg body weight/d) and should not be prescribed a low- or very low-protein diet in metabolically unstable conditions. KDIGO suggests maintaining a protein intake of 0.8 g/kg body weight/d in adults with CKD G3–G5. NICE NG203 does not recommend offering low-protein diets (less than 0.6 to 0.8 g/kg/day) to adults with CKD. For older adults, protein intakes of 1.0–1.2 g/kg body weight/d may be appropriate to prevent age-related malnutrition and sarcopenia, but protein restriction may be necessary in those with significant CKD progression, provided they are metabolically stable.

---

### J210
Question: When starting an ACEi or ARB in a patient with diabetes and CKD, how soon should serum creatinine and potassium be monitored?
The clinician later added: The eGFR has fallen by 22.5% from baseline. The patient's urine albumin-to-creatinine ratio (ACR) is 2 mg/mmol.

Reference answer: ADA 2025: 7–14 days after initiation/dose change (supersedes ADA 2024). | NICE NG203: 1–2 weeks after starting/dose increase (p.37, 1.6.14). | KDIGO 2024: 2–4 weeks after initiation/dose increase (p.44, PP 3.6.2).

Answer to grade: Based on the provided guidelines, the patient should have their serum creatinine and potassium monitored within 1 to 2 weeks after starting an ACEi or ARB, as per [NICE NG203 1.3.6]. This recommendation applies because the eGFR has fallen by 22.5% from baseline, which is less than 25%, and the patient's urine albumin-to-creatinine ratio (ACR) is 2 mg/mmol, which does not meet the threshold for the [ADA 2025 11.5c] recommendation. If the eGFR decline is more than 20%, [KDIGO 2024 R1.4.1] suggests using point-of-care testing for creatinine where appropriate, but this does not apply to the current case. The guidelines also recommend repeating the GFR within 2 weeks in adults with a new finding of reduced GFR to exclude acute deterioration, which is relevant here [NICE NG203 1.3.4].
