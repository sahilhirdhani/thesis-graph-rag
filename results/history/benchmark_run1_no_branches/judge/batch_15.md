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

### J211
Question: A patient with CKD has eGFR 52 mL/min/1.73m2. Should they be started on an SGLT2 inhibitor?
The clinician later added: The patient does not have diabetes.

Reference answer: T2D present: ADA 2025, NICE NG203, KDIGO 2024, and UKKA all support SGLT2i. | No diabetes & ACR < 22.6 mg/mmol: NICE NG203 (1.6.9) does NOT cover initiation here (and UKKA 1A requires ACR >=25 or symptomatic HF).

Answer to grade: Since the patient does not have diabetes, the recommendation to start an SGLT2 inhibitor does not apply [UKKA 2023 use.people_without_dm.1, UKKA 2023 use.people_without_dm.2, UKKA 2023 use.people_without_dm.3, UKKA 2023 use.people_with_type_2_dm.1, UKKA 2023 use.people_with_type_2_dm.2, UKKA 2023 use.people_with_type_2_dm.3, UKKA 2023 use.people_with_type_2_dm.4, KDIGO 2024 R3.7.1, ADA 2025 11.5a]. However, if the patient were to develop diabetes in the future, the recommendation from UKKA 2023 [UKKA 2023 use.people_without_dm.1] would apply, suggesting that an SGLT2 inhibitor could be considered if the patient's eGFR remains above 20 mL/min/1.73 m².

---

### J212
Question: An adult with CKD G3b (eGFR 38) asks what daily dietary protein intake they should follow.
The clinician later added: The patient is metabolically unstable or frail.

Reference answer: Both KDIGO (PP 3.3.1.3/3.3.1.5) and NICE avoid protein restriction.

Answer to grade: Given the patient's CKD G3b and metabolically unstable or frail condition, the dietary protein intake recommendation is as follows: [KDIGO 2024 R3.3.1.1] suggests maintaining a protein intake of 0.8 g/kg body weight/day. However, [KDIGO 2024 PP3.3.1.3] advises against low- or very low-protein diets. Therefore, the patient should aim for a moderate protein intake of 0.8 g/kg/day, as recommended by the KDIGO guidelines, unless the patient is at risk of kidney failure, in which case a very low-protein diet may be considered under close supervision. The ADA 2025 guideline recommends 0.8 g/kg/day, but this is overridden by the KDIGO recommendation due to the patient's metabolic instability.

---

### J213
Question: A patient with CKD and diabetes is on a maximum-tolerated ACE inhibitor. Should an ARB be added for additional albuminuria reduction?
The clinician later added: The patient does not have diabetes. The patient's serum potassium is 5.5 mmol/L. The patient does not have symptomatic hypotension.

Reference answer: Any persistent albuminuria: Both NICE and ADA forbid dual ACEi+ARB; instead add SGLT2i / ns-MRA if eligible.

Answer to grade: The recommendation to add an ARB for additional albuminuria reduction does not apply to this patient due to the absence of diabetes. The patient is already on a maximum-tolerated ACE inhibitor, and there is no information about the rise in serum creatinine or the patient's potassium level. Given the patient's current status, the guidelines suggest continuing the ACE inhibitor unless there is a significant increase in serum creatinine or other indications for change. If the serum creatinine were to rise by more than 30% within 4 weeks, the guidelines would recommend continuing the ACE inhibitor while managing hyperkalemia. However, without this information, the current guideline for this patient is to continue the ACE inhibitor and monitor albuminuria and eGFR.

---

### J214
Question: What does UKKA 2023 recommend if a patient taking an SGLT2 inhibitor develops diabetic ketoacidosis (DKA)?

Reference answer: Discontinue SGLT-2 inhibitors immediately when an individual develops DKA (Grade 1A).

Answer to grade: The UKKA 2023 guidelines recommend stopping the SGLT2 inhibitor if the patient develops diabetic ketoacidosis (DKA) [UKKA 2023 implementation.diabetic_ketoacidosis.3]. This recommendation overrides other guidelines that suggest continuing the SGLT2 inhibitor until the need for dialysis or kidney transplantation arises [UKKA 2023 implementation.people_with_or_without_dm_excluding_type_1.4].

---

### J215
Question: A patient with T2D and CKD starts an SGLT2 inhibitor while taking gliclazide (sulfonylurea), with HbA1c 52 mmol/mol and eGFR 55. According to UKKA 2023, what medication adjustment is needed, and does renal function need early re-checking?

Reference answer: Consider reducing the gliclazide dose by 50% (since HbA1c <58 and eGFR >45) to prevent hypoglycemia, and routine early eGFR/K+ reassessment is not required.

Answer to grade: According to the UKKA 2023 guidelines, the dose of gliclazide should be reduced by 50% when starting an SGLT2 inhibitor, as the patient meets the criteria of having an HbA1c < 58.0 mmol/mol and an eGFR > 45.0 mL/min/1.73m². Renal function should be re-checked early to monitor for any changes, as the guidelines recommend considering dose adjustments based on ongoing kidney function.

---

### J216
Question: In NICE NG203, if an adult with CKD starts an ACE inhibitor and 10 days later their eGFR drops by 18% (creatinine rises 20%) while K+ is 4.8 mmol/L, should the ACEi dose be modified, and when should repeat labs be checked?
The clinician later added: The patient has type 1 diabetes. The patient's urine albumin-to-creatinine ratio (ACR) is 3.2 mg/mmol.

Reference answer: Do not modify the ACEi dose (eGFR drop <25% and creatinine rise <30%). Measurements are repeated 1–2 weeks after starting/dose increase (and K+ <6.0).

Answer to grade: [NICE NG203 1.6.20] The ACE inhibitor dose should not be modified as the eGFR drop is less than 25% (18% drop). [NICE NG203 1.6.7] The patient should be started on an ACE inhibitor, as they have type 1 diabetes and a urine albumin-to-creatinine ratio (uACR) of 3.2 mg/mmol, which is above the threshold of 3 mg/mmol. [NICE NG203 1.3.4] Repeat eGFR and serum creatinine tests should be performed in 1 to 2 weeks to monitor the patient's kidney function. If the patient's eGFR continues to decline or if the serum creatinine increases significantly, further action may be required.

---

### J217
Question: An adult with CKD and hypertension asks what systolic blood pressure target to aim for.
The clinician later added: Please answer according to international (KDIGO) practice. The patient's urine albumin-to-creatinine ratio (ACR) is 56 mg/mmol. The patient is frail.

Reference answer: ACR < 70, no frailty: NICE targets <140 mmHg (120–139); KDIGO suggests <120 mmHg (explain evidence/benefit-risk difference). | ACR >= 70, no frailty: NICE targets <130 mmHg (120–129); KDIGO suggests <120 mmHg. | Frail / high fall risk: Both NICE (p.31) and KDIGO (PP 3.4.1) favor less intensive BP targets.

Answer to grade: According to international (KDIGO) practice, the blood pressure target for this patient should be less intensive due to frailty [KDIGO 2024 PP3.4.1]. The target systolic blood pressure (SBP) should be <120 mmHg when tolerated, as tolerated [KDIGO 2024 R3.4.1]. However, given the patient's frailty, the therapy should be less intensive. If the patient has symptomatic hypotension, the target may need to be adjusted further.

---

### J218
Question: A patient with CKD G3a and T2D has eGFR 48 and UACR 350 mg/g. How many times per year should eGFR and UACR be monitored?
The clinician later added: The patient has never had acute kidney injury.

Reference answer: Stable G3a A3: ADA Fig 11.1 recommends 3 visits/year; NICE tailors frequency by GFR/ACR table.

Answer to grade: [ADA 2025 11.1b] recommends monitoring eGFR and UACR 1–4 times per year depending on CKD stage. Since the patient has CKD G3a, monitoring 1–4 times per year is appropriate. [KDIGO 2024 PP2.1.1] also suggests monitoring eGFR and UACR at least annually, which aligns with the ADA recommendation. The patient's history of acute kidney injury is not relevant here, as none has occurred. If the patient's CKD stage were to change, the monitoring frequency would adjust accordingly. If the patient's diabetes type were known, the monitoring frequency might be more frequent, but since it is not, the ADA recommendation of 1–4 times per year remains applicable.

---

### J219
Question: How should an SGLT2 inhibitor be used in a patient with CKD who has polycystic kidney disease (ADPKD)?

Reference answer: ADPKD without HF: Excluded from UKKA 1A trial-based recommendation; evidence uncertainty in ADPKD. | ADPKD + symptomatic HF: HF indication applies separately.

Answer to grade: Insufficient evidence from the provided guidelines specifically addresses the use of SGLT2 inhibitors in patients with chronic kidney disease (CKD) due to polycystic kidney disease (ADPKD). However, SGLT2 inhibitors are generally recommended for patients with type 2 diabetes and CKD stages 3b-5 to reduce the risk of cardiovascular events and slow the progression of kidney disease, according to the ADA Standards of Care 2024 (Section 11). The UK Kidney Association 2023 SGLT2 inhibitor guideline also supports their use in CKD, but does not provide specific recommendations for ADPKD.

---

### J220
Question: According to ADA 2025, how often should UACR and eGFR be assessed in a patient with type 2 diabetes for screening?

Reference answer: Assess spot UACR and eGFR in all people with type 2 diabetes regardless of treatment (annual screening; Grade B).

Answer to grade: According to the ADA Standards of Care 2025 (Section 11), UACR and eGFR should be assessed annually in patients with type 2 diabetes for screening, unless the patient has already been diagnosed with chronic kidney disease, in which case the frequency may be more frequent based on the stage of CKD.

---

### J221
Question: What sodium intake limit does KDIGO 2024 suggest for adults with CKD?

Reference answer: Less than 2 g of sodium per day (<90 mmol/day or <5 g of sodium chloride per day) (2C).

Answer to grade: According to KDIGO 2024, the guideline suggests aiming for a dietary sodium intake of less than 2 grams of sodium per day (or less than 90 mmol of sodium, or less than 5 grams of sodium chloride) for adults with CKD [KDIGO 2024 R3.3.2.1]. However, if the patient has sodium-wasting nephropathy, dietary sodium restriction is usually not appropriate [KDIGO 2024 PP3.3.2.1].

---

### J222
Question: A patient with CKD and T2D develops a 22% rise in serum creatinine 2 weeks after starting an ACE inhibitor. Should it be stopped?
The clinician later added: The patient's urine albumin-to-creatinine ratio (ACR) is 0 mg/mmol. The patient has hypertension. The patient's current eGFR is 22.5 mL/min/1.73m².

Reference answer: No volume depletion & K+ < 6.0: Both ADA 2025 and NICE NG203 agree: continue RASi without dose reduction. | Volume depletion present: Address volume depletion / reconsider RASi.

Answer to grade: Insufficient evidence to definitively determine whether the ACE inhibitor should be stopped, as the patient's serum potassium level and whether the patient is currently taking an ACE inhibitor or ARB are unknown. If the patient's serum potassium is <5 mmol/L and the patient is not currently taking an ACE inhibitor or ARB, the recommendation is to not change the dose [NICE NG203 1.6.20, NICE NG203 1.6.19]. If the patient's serum potassium is ≥5 mmol/L or the patient is currently taking an ACE inhibitor or ARB, the recommendation is to avoid starting an ACE inhibitor or ARB [NICE NG203 1.6.15]. However, in both cases, it is recommended to monitor the patient's potassium and creatinine levels, and to investigate other causes of kidney function deterioration if necessary [NICE NG203 1.6.21].

---

### J223
Question: How should an SGLT2 inhibitor be used in a patient with CKD who has polycystic kidney disease (ADPKD)?
The clinician later added: The patient's current eGFR is 16 mL/min/1.73m². The patient does not have diabetes. The patient is admitted with acute decompensated heart failure.

Reference answer: ADPKD without HF: Excluded from UKKA 1A trial-based recommendation; evidence uncertainty in ADPKD. | ADPKD + symptomatic HF: HF indication applies separately.

Answer to grade: The SGLT2 inhibitor should be started in this patient with chronic kidney disease and polycystic kidney disease (ADPKD) due to their eGFR of 16 mL/min/1.73m², as per the UKKA 2023 guideline [UKKA 2023 use.people_without_dm.3]. The patient does not have diabetes, and is admitted with acute decompensated heart failure, which does not affect the recommendation. The patient's ADPKD does not preclude the use of SGLT2 inhibitors according to the UKKA 2023 guideline. The patient is not on dialysis or a functioning kidney transplant, so the continuation of SGLT2 inhibitors can be considered until these conditions arise [UKKA 2023 implementation.people_with_or_without_dm_excluding_type_1.4, KDIGO 2024 PP3.7.1].

---

### J224
Question: An adult with CKD and hypertension asks what systolic blood pressure target to aim for.

Reference answer: ACR < 70, no frailty: NICE targets <140 mmHg (120–139); KDIGO suggests <120 mmHg (explain evidence/benefit-risk difference). | ACR >= 70, no frailty: NICE targets <130 mmHg (120–129); KDIGO suggests <120 mmHg. | Frail / high fall risk: Both NICE (p.31) and KDIGO (PP 3.4.1) favor less intensive BP targets.

Answer to grade: The recommended systolic blood pressure target for this adult with CKD and hypertension is <120 mmHg when tolerated, as per the KDIGO 2024 guidelines [KDIGO 2024 R3.4.1]. This recommendation is based on the rationale that aiming for an SBP <120 mm Hg can achieve an SBP <130 mm Hg, which is associated with reduced cardiovascular risk. However, the ADA 2025 guidelines [ADA 2025 11.3] suggest a target of <130/80 mmHg, which may be more appropriate if the patient does not tolerate the lower target. The choice between these targets depends on whether the patient can tolerate the lower target without adverse effects. If the patient's urine albumin-to-creatinine ratio (uACR) is known, the NICE NG203 guidelines [NICE NG203 1.6.1 and 1.6.2] provide different targets based on the uACR value, but since this is not known, both targets are relevant depending on the uACR. If the patient has symptoms of hypotension or is frail, less intensive BP-lowering therapy may be considered [KDIGO 2024 PP3.4.1].

---

### J225
Question: A patient with CKD and T2D is starting an SGLT2 inhibitor. Should their other diabetes medications be reduced?
The clinician later added: I don't know; no further information is available.

Reference answer: On metformin/DPP4i/GLP-1 only: No dose adjustment needed (UKKA 1C). | On SU/insulin with HbA1c <58 & eGFR >45: Reduce SU by 50% or insulin by 20%.

Answer to grade: Based on the available evidence, there is no need to reduce the patient's other diabetes medications when starting an SGLT2 inhibitor, as the patient is not currently taking insulin, sulfonylureas, or meglitinides, and their eGFR is below the threshold required for dose reduction recommendations. However, if the patient were taking insulin, a sulfonylurea, or a meglitinide, the dose of these medications should be considered for reduction to mitigate the risk of hypoglycaemia, depending on their eGFR.
