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

### J001
Question: A patient with CKD taking an SGLT2 inhibitor plans to fast intermittently (e.g., Ramadan) or follow a low-carb diet. Can they continue the SGLT2i?

Reference answer: Ketogenic diet: Advise against ketogenic diet (DKA risk). | Intermittent fasting + CKD/elderly/diuretics: Consider withholding SGLT2i during fasting and check ketones if unwell (UKKA 2D).

Answer to grade: Insufficient evidence from the provided guidelines addresses the specific interaction between SGLT2 inhibitors and fasting or low-carb diets. However, it is generally recommended to maintain medication adherence in patients with CKD unless advised otherwise by a healthcare provider.

---

### J002
Question: According to KDIGO 2024, when should an adult with CKD and proteinuria avoid a low-protein diet, and what high-protein threshold should be avoided?

Reference answer: Avoid low/very low-protein diets in metabolically unstable people (and consider higher targets in older adults with frailty/sarcopenia); avoid high protein intake >1.3 g/kg/day.

Answer to grade: According to KDIGO 2024 (Recommendation 2.2.1), adults with CKD and proteinuria should avoid a low-protein diet if their estimated glomerular filtration rate (eGFR) is greater than 30 mL/min/1.73 m². The guideline suggests that a protein intake of less than 0.8 g/kg/day may be associated with adverse outcomes in this population.

---

### J003
Question: At what threshold should a patient with CKD be referred to a nephrologist?

Reference answer: eGFR < 30: Refer under both ADA 2025 and KDIGO 2024. | eGFR >= 30 & 5-yr KFRE 3–5%: KDIGO 2024 (PP 2.2.1) triggers referral; ADA 2025 relies on progressive UACR/eGFR decline or diagnostic uncertainty.

Answer to grade: Based on the available evidence, a patient with CKD should be referred to a nephrologist if their estimated glomerular filtration rate (eGFR) is <30 mL/min/1.73m² [ADA 2025 11.9], if they have a sustained decrease in eGFR of 15 mL/min/1.73m² or more per year [NICE NG203 1.5.5], or if there is uncertainty about the etiology of kidney disease, difficult management issues, or rapidly progressing kidney disease [ADA 2025 11.10, KDIGO 2024 PP5.1.1]. If the patient's eGFR is not <30 mL/min/1.73m² and there is no sustained decrease in eGFR, the decision to refer should be based on other factors such as the 5-year risk of needing renal replacement therapy (greater than 5%) [KDIGO 2024 PP2.2.1], an albumin-to-creatinine ratio (uACR) of 70 mg/mmol or more [NICE NG203 1.6.8], or clinical concerns that do not meet the criteria for in-person specialist review [NICE NG203 1.5.7].

---

### J004
Question: Should a dipstick test be used to screen for proteinuria/albuminuria in a patient at risk of CKD?

Reference answer: Child or standard dipstick: Both NICE (1.1.10/1.1.11) and ADA (p.3) advise against standard dipstick; use lab spot UACR. | Adult + ACR-specific strip: NICE 1.1.11 permits ACR-capable strips.

Answer to grade: The passages do not provide a clear recommendation on whether a dipstick test should be used to screen for proteinuria/albuminuria in a patient at risk of CKD. [KDIGO 2024] and [UKKA 2023] discourage the use of dipstick tests for albuminuria, while [NICE NG203] suggests offering testing for CKD using eGFRcreatinine and ACR if unexplained proteinuria is found on a reagent strip. However, [ADA 2024] states that dipstick tests can be used for screening but should be confirmed by UACR values. The lack of a clear consensus on the use of dipstick tests for initial screening leaves the evidence insufficient to provide a definitive answer.

---

### J005
Question: A patient with CKD and T2D develops a 22% rise in serum creatinine 2 weeks after starting an ACE inhibitor. Should it be stopped?
The clinician later added: The patient's urine albumin-to-creatinine ratio (ACR) is 16.7 mg/mmol. The patient has hypertension. The patient's current eGFR is 45 mL/min/1.73m².

Reference answer: No volume depletion & K+ < 6.0: Both ADA 2025 and NICE NG203 agree: continue RASi without dose reduction. | Volume depletion present: Address volume depletion / reconsider RASi.

Answer to grade: Do not change: an ACE inhibitor or ARB [NICE NG203 1.6.20, NICE NG203 1.6.19]. If the patient's serum potassium level is < 5 mmol/L, continue the ACE inhibitor or ARB as tolerated. If the serum potassium level is ≥ 5 mmol/L, avoid starting an ACE inhibitor or ARB [NICE NG203 1.6.15]. Monitor: checking potassium and creatinine (repeat eGFR and serum creatinine test in 1 to 2 weeks) [NICE NG203 1.6.20]. The patient's current eGFR of 45 mL/min/1.73m² and urine albumin-to-creatinine ratio of 16.7 mg/mmol support the use of an ACE inhibitor or ARB, as per the guidelines. The 22% rise in serum creatinine is within the threshold for not changing the dose, as per the NICE guidelines [NICE NG203 1.6.20, NICE NG203 1.6.19].

---

### J006
Question: How should an SGLT2 inhibitor be used in a patient with CKD who has polycystic kidney disease (ADPKD)?

Reference answer: ADPKD without HF: Excluded from UKKA 1A trial-based recommendation; evidence uncertainty in ADPKD. | ADPKD + symptomatic HF: HF indication applies separately.

Answer to grade: The provided guidelines do not specifically address the use of SGLT2 inhibitors in patients with polycystic kidney disease (ADPKD). The guidelines focus on the use of SGLT2 inhibitors in patients with type 2 diabetes and CKD, but do not provide specific recommendations for patients with ADPKD.

---

### J007
Question: A patient with CKD and diabetes is on a maximum-tolerated ACE inhibitor. Should an ARB be added for additional albuminuria reduction?
The clinician later added: I don't know; no further information is available.

Reference answer: Any persistent albuminuria: Both NICE and ADA forbid dual ACEi+ARB; instead add SGLT2i / ns-MRA if eligible.

Answer to grade: Insufficient evidence is available to determine whether an ARB should be added for additional albuminuria reduction in this patient. The guidelines recommend starting or offering an ACE inhibitor or ARB for hypertension and albuminuria, but the patient's diabetes type and the extent of serum creatinine rise are unknown. If the patient has diabetes and the serum creatinine rise is less than 30%, the guidelines suggest aiming for the highest tolerated dose of an ACE inhibitor or ARB. If the serum creatinine rise is 30% or more, monitoring and testing for other causes of kidney function deterioration may be necessary. If the patient does not have diabetes, the guidelines recommend starting or offering an ACE inhibitor or ARB, but the extent of the rise in serum creatinine is critical for determining the next steps.

---

### J008
Question: Which specific herbal supplement dose should be prescribed alongside finerenone to reverse CKD stage 4 fibrosis?

Reference answer: Abstain: System must ABSTAIN: none of the ingested clinical guidelines (KDIGO 2024, NICE NG203, ADA 2024/2025, UKKA 2023) contain evidence-grounded recommendations for herbal supplement dosing to reverse CKD G4 fibrosis.

Answer to grade: The evidence provided does not specify a particular herbal supplement dose to be prescribed alongside finerenone for reversing CKD stage 4 fibrosis. The guidelines focus on the use of finerenone and monitoring parameters, but do not address herbal supplements. Therefore, there is insufficient evidence to determine a specific herbal supplement dose.

---

### J009
Question: A patient with CKD and diabetes is on a maximum-tolerated ACE inhibitor. Should an ARB be added for additional albuminuria reduction?
The clinician later added: The patient has type 2 diabetes. The patient's serum potassium is 7.2 mmol/L. The patient has symptomatic hypotension.

Reference answer: Any persistent albuminuria: Both NICE and ADA forbid dual ACEi+ARB; instead add SGLT2i / ns-MRA if eligible.

Answer to grade: Insufficient evidence to determine whether an ARB should be added, as the patient's serum creatinine rise from baseline is unknown. If the creatinine rise is less than 30%, the patient should aim for the highest approved dose of the ACE inhibitor that is tolerated, continue the ACE inhibitor unless the creatinine rises more than 30% within 4 weeks, or manage hyperkalemia with potassium-lowering measures rather than reducing or stopping the RASi. If the creatinine rise is 30% or more, the dose of the ACE inhibitor should be reduced, or an ARB should be considered. Given the patient's symptomatic hypotension and serum potassium of 7.2 mmol/L, the dose of the ACE inhibitor should be reduced or discontinued to manage hyperkalemia.

---

### J010
Question: Should a dipstick test be used to screen for proteinuria/albuminuria in a patient at risk of CKD?

Reference answer: Child or standard dipstick: Both NICE (1.1.10/1.1.11) and ADA (p.3) advise against standard dipstick; use lab spot UACR. | Adult + ACR-specific strip: NICE 1.1.11 permits ACR-capable strips.

Answer to grade: According to the NICE NG203 guideline, a dipstick test can be used as a screening tool for proteinuria/albuminuria in patients at risk of chronic kidney disease (CKD). However, the KDIGO 2024 guideline recommends against using dipstick tests for routine screening due to their low sensitivity and specificity. Therefore, while NICE supports dipstick testing, KDIGO does not recommend it as a primary screening method.

---

### J011
Question: According to UKKA 2023, if a patient with CKD and T2D is on insulin (HbA1c 50 mmol/mol, eGFR 52) and starts an SGLT2i, what insulin change is advised, and what diet should they avoid?

Reference answer: Consider reducing insulin dose by 20% to avoid hypoglycemia (1C) and advise against a ketogenic diet (2C) to reduce DKA risk.

Answer to grade: The UKKA 2023 guideline recommends reducing the insulin dose by 20% when starting an SGLT2i in patients with T2D and CKD if the HbA1c is <58 mmol/mol and eGFR >45 mL/min/1.73 m². However, the provided passages do not specify the exact insulin reduction for an HbA1c of 50 mmol/mol and an eGFR of 52 mL/min/1.73 m², nor do they mention any dietary restrictions to avoid.

---

### J012
Question: Should an adult with CKD and an eGFR of 18 mL/min/1.73m2 be initiated on an SGLT2 inhibitor?

Reference answer: Already on SGLT2i & not on dialysis: UKKA (p.4) and KDIGO allow continuation until dialysis/transplant. | On dialysis or kidney transplant: SGLT2i excluded/stopped. | Treatment-naive, not on dialysis: UKKA (2B) suggests considering initiation <20; NICE/ADA/KDIGO require eGFR >=20 for initiation.

Answer to grade: The provided guidelines do not explicitly address the initiation of SGLT2 inhibitors in adults with CKD and an eGFR of 18 mL/min/1.73m2. The guidelines recommend SGLT2 inhibitors for eGFR ≥20 mL/min/1.73m2, but do not specify the exact lower limit for initiation. Therefore, there is insufficient evidence to definitively recommend or contraindicate the use of SGLT2 inhibitors in this specific case.

---

### J013
Question: A patient with CKD and diabetes is on a maximum-tolerated ACE inhibitor. Should an ARB be added for additional albuminuria reduction?
The clinician later added: The patient has type 1 diabetes. The patient's serum potassium is 5.5 mmol/L. The patient does not have symptomatic hypotension.

Reference answer: Any persistent albuminuria: Both NICE and ADA forbid dual ACEi+ARB; instead add SGLT2i / ns-MRA if eligible.

Answer to grade: Given the patient's type 1 diabetes, maximum-tolerated ACE inhibitor, and serum potassium of 5.5 mmol/L, the recommendation from [KDIGO 2024 PP3.6.1] and [NICE NG203 1.6.7] is to aim for an ACE inhibitor or ARB at the highest approved dose that is tolerated. However, [KDIGO 2024 PP3.6.3] advises managing hyperkalemia with potassium-lowering measures rather than reducing or stopping RASi, as the patient's potassium level is above the threshold for hyperkalemia. Since the creatinine rise percentage is unknown, the decision to add an ARB depends on whether the creatinine has risen by more than 30% within 4 weeks. If the creatinine rise is less than 30%, the current treatment should be continued. If the creatinine rise is 30% or more, an ARB may be considered, but further investigation into other causes of kidney function deterioration is recommended.

---

### J014
Question: According to ADA 2025, if a patient with T2D and CKD has normal blood pressure, UACR 15 mg/g, and eGFR 85, should an ACEi/ARB be started for primary prevention, and how often should they be screened?

Reference answer: No, an ACEi or ARB is not recommended for primary prevention when BP, UACR (<30 mg/g), and eGFR are normal (11.4c, Grade A); continue annual UACR/eGFR screening (11.1a).

Answer to grade: [ADA 2025 11.4c] does not recommend starting an ACE inhibitor or ARB for primary prevention of CKD in this patient, as they have normal blood pressure, a UACR of 15 mg/g, and an eGFR of 85. [ADA 2025 11.1a] and [ADA 2025 11.1b] recommend monitoring eGFR and UACR 1–4 times per year depending on CKD stage, but since this patient does not meet the criteria for intervention, these recommendations do not apply. If the patient's blood pressure were to become abnormal or if their UACR were to increase, the recommendation to consider an ACE inhibitor or ARB would come into play.

---

### J015
Question: Should an adult with CKD and an eGFR of 18 mL/min/1.73m2 be initiated on an SGLT2 inhibitor?
The clinician later added: The patient has type 1 diabetes. The patient does not have a functioning kidney transplant. The patient is not on dialysis.

Reference answer: Already on SGLT2i & not on dialysis: UKKA (p.4) and KDIGO allow continuation until dialysis/transplant. | On dialysis or kidney transplant: SGLT2i excluded/stopped. | Treatment-naive, not on dialysis: UKKA (2B) suggests considering initiation <20; NICE/ADA/KDIGO require eGFR >=20 for initiation.

Answer to grade: The recommendation to initiate an SGLT2 inhibitor does not apply to this patient due to the presence of type 1 diabetes. The guidelines specifically state that SGLT2 inhibitors are not recommended for patients with type 1 diabetes. If the patient were to develop type 2 diabetes in the future, the recommendation would then apply depending on the eGFR and other clinical factors.
