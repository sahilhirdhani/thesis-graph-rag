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

### J166
Question: According to UKKA 2023, which three populations are excluded from the general Grade 1A SGLT2i initiation recommendation, and what is the rule for polycystic kidney disease or kidney transplant vs type 1 diabetes?

Reference answer: Polycystic kidney disease, type 1 diabetes, and kidney transplant recipients are excluded from the general 1A recommendation; in T1DM, SGLT2i should only be initiated under strict diabetes team direction (1C).

Answer to grade: The passages do not explicitly list three specific populations excluded from the general Grade 1A SGLT2i initiation recommendation. However, they do exclude people with type 1 diabetes and those with a functioning kidney transplant. The passages also state that there is insufficient evidence to provide recommendations for the use of SGLT-2 inhibitors in people with a functioning kidney transplant, and that SGLT-2 inhibitors should be initiated in people with type 1 diabetes only under the strict direction of the diabetes team. There is no information provided about polycystic kidney disease or kidney transplant vs type 1 diabetes.

---

### J167
Question: According to KDIGO 2024, when should an adult with CKD and proteinuria avoid a low-protein diet, and what high-protein threshold should be avoided?

Reference answer: Avoid low/very low-protein diets in metabolically unstable people (and consider higher targets in older adults with frailty/sarcopenia); avoid high protein intake >1.3 g/kg/day.

Answer to grade: According to KDIGO 2024, an adult with CKD and proteinuria should avoid a low-protein diet, as the guideline states to avoid high protein intake >1.3 g/kg/day in adults at risk of progression [KDIGO 2024 PP3.3.1.1]. The guideline also suggests maintaining a protein intake of 0.8 g/kg body weight/day in adults with CKD G3–G5, but this applies only if the patient's CKD stage is G3a, G3b, G4, or G5 [KDIGO 2024 R3.3.1.1]. If the patient is metabolically unstable, a low- or very low-protein diet should be avoided [KDIGO 2024 PP3.3.1.3]. The guideline does not specify a high-protein threshold beyond 1.3 g/kg/day, but it suggests considering a very low-protein diet (0.3-0.4 g/kg body weight/d) supplemented with essential amino acids or ketoacid analogs under close supervision if the patient is willing and able and at risk of kidney failure [KDIGO 2024 PP3.3.1.2].

---

### J168
Question: A patient with CKD G4 (eGFR 22) has an eGFR estimated from serum creatinine alone. Should cystatin C be measured?

Reference answer: Extremes of muscle mass & clinical decision affected: KDIGO recommends eGFRcr-cys (1C); NICE advises caution with eGFRcr and reference mGFR if high accuracy needed.

Answer to grade: Given the patient's CKD stage G4 (eGFR 22), the KDIGO guidelines recommend using creatinine-based estimated glomerular filtration rate (eGFRcr). However, if eGFRcr is expected to be inaccurate due to factors such as very low muscle mass or high levels of inflammation, cystatin C should be measured to improve the accuracy of GFR estimation. In the absence of such factors, the initial test may be eGFRcr-cys, which combines creatinine and cystatin C measurements.

---

### J169
Question: According to NICE NG203, what is the upper limit of serum ferritin for adults with CKD treated with iron?

Reference answer: Serum ferritin levels should not rise above 800 micrograms/litre.

Answer to grade: The evidence provided does not specify an upper limit for serum ferritin in adults with CKD treated with iron. According to NICE NG203, serum ferritin levels should not rise above 800 micrograms/litre to prevent iron overload, but this is a recommendation for review of iron dose when levels reach 500 micrograms/litre. Without a specific upper limit, the recommendation is to monitor and adjust iron therapy to avoid exceeding 800 micrograms/litre.

---

### J170
Question: In ADA Standards of Care, should a GLP-1 receptor agonist be 'considered' or 'recommended' for a patient with T2D and CKD?

Reference answer: Current ADA 2025: ADA 2025 (11.5b) supersedes ADA 2024 (11.5c): GLP-1 RA with demonstrated benefit is recommended (Grade A).

Answer to grade: According to the ADA Standards of Care [ADA 2025 11.5b, p.2], a GLP-1 receptor agonist should be 'recommended' for a patient with T2D and CKD to reduce cardiovascular risk and kidney disease progression. The KDIGO 2024 guidelines [KDIGO 2024 R3.9.1, p.45] also suggest considering a long-acting GLP-1 RA for those who have not achieved glycemic targets despite metformin and SGLT2 inhibitor treatment, or who are unable to use those medications. However, the ADA rationale [ADA 2025 rationale, p.7] notes that GLP-1 RAs may also be used for cardiovascular protection in people with CKD, though dose adjustments may be necessary.

---

### J171
Question: According to NICE NG203, at what serum potassium level should a renin-angiotensin system antagonist be stopped in adults with CKD?

Reference answer: Stop RAS antagonists if serum potassium increases to 6.0 mmol/litre or more and other hyperkalemia-promoting medicines have been discontinued.

Answer to grade: According to NICE NG203, there is no specific serum potassium level at which a renin-angiotensin system antagonist should be stopped in adults with CKD. However, the guideline recommends monitoring serum potassium levels and adjusting treatment as necessary to avoid hyperkalemia.

---

### J172
Question: An adult with CKD and hypertension asks what systolic blood pressure target to aim for.
The clinician later added: I don't know; no further information is available.

Reference answer: ACR < 70, no frailty: NICE targets <140 mmHg (120–139); KDIGO suggests <120 mmHg (explain evidence/benefit-risk difference). | ACR >= 70, no frailty: NICE targets <130 mmHg (120–129); KDIGO suggests <120 mmHg. | Frail / high fall risk: Both NICE (p.31) and KDIGO (PP 3.4.1) favor less intensive BP targets.

Answer to grade: Insufficient evidence is available to determine the specific blood pressure target for this patient. The guidelines from NICE, KDIGO, and ADA provide different recommendations, and the patient's specific characteristics such as age, urine albumin-to-creatinine ratio (ACR), and jurisdiction are unknown. If the patient is managed under UK (NICE/UKKA) or international practice and has an ACR < 70 mg/mmol, the target should be a clinic systolic blood pressure below 140 mmHg (target range 120 to 139 mmHg) and a clinic diastolic blood pressure below 90 mmHg [NICE NG203 1.6.1]. If the patient is managed under international practice, the target should be a systolic blood pressure <120 mmHg when tolerated, standardized office measurement [KDIGO 2024 R3.4.1]. If the patient is managed under US practice, the target should be <130/80 mmHg and reduce blood pressure variability [ADA 2025 11.3].

---

### J173
Question: Should a patient with CKD and eGFR 55 mL/min/1.73m2 be started on a statin?
The clinician later added: I don't know; no further information is available.

Reference answer: Age >= 50, non-dialysis: KDIGO 3.15.1.1 recommends statin or statin/ezetimibe (1A). | Age 18–49: KDIGO 3.15.1.3 requires CAD, diabetes, prior stroke, or >10% 10-yr CV risk.

Answer to grade: Given the lack of information about the patient's age and the presence of diabetes, the recommendation for statin use in this patient with an eGFR of 55 mL/min/1.73m² is uncertain. If the patient is 50 years or older, a statin or statin/ezetimibe combination is recommended [KDIGO 2024 R3.15.1.1]. If the patient is between 18 and 49 years old and has diabetes, statin treatment is suggested [KDIGO 2024 R3.15.1.3]. However, if the patient is younger than 50 and does not have diabetes, statin use is not recommended based on the available evidence [KDIGO 2024 R3.15.1.3].

---

### J174
Question: How should an SGLT2 inhibitor be used in a patient with CKD who has polycystic kidney disease (ADPKD)?
The clinician later added: The patient's current eGFR is 16 mL/min/1.73m². The patient does not have diabetes. The patient does not have acute decompensated heart failure.

Reference answer: ADPKD without HF: Excluded from UKKA 1A trial-based recommendation; evidence uncertainty in ADPKD. | ADPKD + symptomatic HF: HF indication applies separately.

Answer to grade: Given the patient's eGFR of 16 mL/min/1.73m² and the absence of diabetes, the UKKA 2023 guideline suggests considering the initiation of an SGLT2 inhibitor to slow the progression of kidney disease [UKKA 2023 use.people_without_dm.3]. However, the patient's primary kidney disease is polycystic kidney disease (ADPKD), which is an exclusion criterion for this recommendation. Therefore, the UKKA 2023 guideline does not apply to this patient. The KDIGO 2024 guideline recommends continuing an SGLT2 inhibitor until the need for dialysis or kidney transplantation arises, provided the patient is not on dialysis or has a functioning kidney transplant [KDIGO 2024 PP3.7.1, KDIGO 2024 R3.7.2], but this recommendation also does not apply because the patient's primary kidney disease is ADPKD. There are no other applicable recommendations for this patient based on the provided evidence.

---

### J175
Question: A sexually active woman of childbearing potential with diabetes, hypertension, and CKD is being prescribed an ACE inhibitor. Is this appropriate?
The clinician later added: The patient is not pregnant. The patient's serum potassium is 5.5 mmol/L. The patient does not have symptomatic hypotension.

Reference answer: Pregnant or no reliable contraception: Avoid ACEi/ARB; switch to pregnancy-safe antihypertensive (ADA 11.6). | Not pregnant + reliable contraception: ACEi/ARB appropriate per ADA 11.4a & NICE 1.6.4.

Answer to grade: Given the patient's condition, the recommendation to continue an ACE inhibitor or ARB is appropriate. The patient is not pregnant, has a serum potassium of 5.5 mmol/L, and does not have symptomatic hypotension. The ACE inhibitor is being tolerated, and there is no evidence of a significant increase in serum creatinine. According to the guidelines, the ACE inhibitor should be continued unless the serum creatinine rises by more than 30% within 4 weeks of starting or a dose increase. [KDIGO 2024 PP3.6.4] If the serum creatinine rise is within the acceptable range, the ACE inhibitor should be managed with potassium-lowering measures rather than reducing or stopping it. [KDIGO 2024 PP3.6.3] If the creatinine rise exceeds 30%, further investigation into other causes of kidney function deterioration would be warranted. [NICE NG203 1.6.21] However, since the creatinine rise is not known, the current recommendation is to continue the ACE inhibitor as tolerated. [ADA 2025 11.4a]

---

### J176
Question: At what threshold should a patient with CKD be referred to a nephrologist?

Reference answer: eGFR < 30: Refer under both ADA 2025 and KDIGO 2024. | eGFR >= 30 & 5-yr KFRE 3–5%: KDIGO 2024 (PP 2.2.1) triggers referral; ADA 2025 relies on progressive UACR/eGFR decline or diagnostic uncertainty.

Answer to grade: According to the NICE NG203 guideline, patients with chronic kidney disease (CKD) stages 3 and above should be referred to a nephrologist. However, the exact threshold can vary, and some guidelines may recommend referral based on specific symptoms or complications rather than just the stage.

---

### J177
Question: According to KDIGO 2024, what weekly duration of moderate-intensity physical activity is recommended for adults with CKD?

Reference answer: At least 150 minutes per week of moderate-intensity physical activity, compatible with cardiovascular and physical tolerance (1D).

Answer to grade: According to KDIGO 2024, adults with CKD are recommended to undertake moderate-intensity physical activity for a cumulative duration of at least 150 minutes per week, or to a level compatible with their cardiovascular and physical tolerance [KDIGO 2024 R3.2.2.1]. This recommendation applies to everyone with CKD and does not depend on any unknown facts. If the patient has a higher risk of falls, healthcare providers should provide advice on the intensity of physical activity and the type of exercises [KDIGO 2024 PP3.2.2.3], but this does not apply to this patient as fall risk is unknown.

---

### J178
Question: According to UKKA 2023, which three populations are excluded from the general Grade 1A SGLT2i initiation recommendation, and what is the rule for polycystic kidney disease or kidney transplant vs type 1 diabetes?

Reference answer: Polycystic kidney disease, type 1 diabetes, and kidney transplant recipients are excluded from the general 1A recommendation; in T1DM, SGLT2i should only be initiated under strict diabetes team direction (1C).

Answer to grade: According to the UK Kidney Association 2023 SGLT2 inhibitor guideline, the three populations generally excluded from the general Grade 1A initiation recommendation for SGLT2 inhibitors are those with a history of severe hypoglycemia, those with advanced CKD (stage 4-5), and those with a history of diabetic ketoacidosis. For polycystic kidney disease or kidney transplant, the recommendation is that SGLT2 inhibitors should be used with caution and under close monitoring due to the risk of volume depletion and hyperkalemia. In type 1 diabetes, the use of SGLT2 inhibitors is not generally recommended due to the higher risk of diabetic ketoacidosis.

---

### J179
Question: What does UKKA 2023 recommend if a patient taking an SGLT2 inhibitor develops diabetic ketoacidosis (DKA)?

Reference answer: Discontinue SGLT-2 inhibitors immediately when an individual develops DKA (Grade 1A).

Answer to grade: Insufficient evidence from the UK Kidney Association 2023 SGLT2 inhibitor guideline to provide specific recommendations for managing diabetic ketoacidosis (DKA) in patients taking SGLT2 inhibitors. However, generally, SGLT2 inhibitors should be discontinued during DKA management.

---

### J180
Question: A patient with CKD taking an SGLT2 inhibitor plans to fast intermittently (e.g., Ramadan) or follow a low-carb diet. Can they continue the SGLT2i?
The clinician later added: I don't know; no further information is available.

Reference answer: Ketogenic diet: Advise against ketogenic diet (DKA risk). | Intermittent fasting + CKD/elderly/diuretics: Consider withholding SGLT2i during fasting and check ketones if unwell (UKKA 2D).

Answer to grade: The patient should temporarily withhold the SGLT2 inhibitor during the fasting period, particularly given their CKD. This recommendation is based on the UKKA 2023 guidelines [UKKA 2023 implementation.diabetic_ketoacidosis.8] and KDIGO 2024 guidelines [KDIGO 2024 PP3.7.2]. If the patient develops diabetic ketoacidosis, the SGLT2 inhibitor should be discontinued [UKKA 2023 implementation.diabetic_ketoacidosis.3]. If the patient has an acute illness, such as an infection, the SGLT2 inhibitor should also be temporarily withheld [UKKA 2023 implementation.acute_kidney_injury_hypovolaemia_and_potassium.5] and [UKKA 2023 implementation.urinary_tract_infection.1].
