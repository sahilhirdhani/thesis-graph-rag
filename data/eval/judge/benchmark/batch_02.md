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

Also mark "specific" for each answer (independent of the score):
  1 = the answer tells the clinician what to do for THIS patient as one recommendation (it may cite
      several guidelines that agree, or add a caveat);
  0 = the answer leaves the decision open: "if the patient has X do A, otherwise B", only lists
      options or guideline positions without concluding, or declines to answer.

Reply with ONLY a JSON array, one object per item, in the same order:
[{"id": "J001", "score": 0|1|2, "specific": 0|1, "reason": "<one sentence>"}, ...]
No text before or after the JSON.

---

### J016
Question: A patient with T2D and CKD starts an SGLT2 inhibitor while taking gliclazide (sulfonylurea), with HbA1c 52 mmol/mol and eGFR 55. According to UKKA 2023, what medication adjustment is needed, and does renal function need early re-checking?

Reference answer: Consider reducing the gliclazide dose by 50% (since HbA1c <58 and eGFR >45) to prevent hypoglycemia, and routine early eGFR/K+ reassessment is not required.

Answer to grade: According to the UK Kidney Association 2023 SGLT2 inhibitor guideline, no specific medication adjustment is required for gliclazide when starting an SGLT2 inhibitor in this scenario. However, renal function should be rechecked within 3-6 months to monitor for any changes, as recommended by the UKKA 2023.

---

### J017
Question: How should an SGLT2 inhibitor be used in a patient with CKD who has polycystic kidney disease (ADPKD)?

Reference answer: ADPKD without HF: Excluded from UKKA 1A trial-based recommendation; evidence uncertainty in ADPKD. | ADPKD + symptomatic HF: HF indication applies separately.

Answer to grade: The provided guidelines do not specifically address the use of SGLT2 inhibitors in patients with polycystic kidney disease (ADPKD). The guidelines focus on the use of SGLT2 inhibitors in patients with type 2 diabetes and CKD, but do not provide specific recommendations for patients with ADPKD.

---

### J018
Question: Should a patient with CKD and T2D who takes an SGLT2 inhibitor have routine early eGFR/potassium blood tests within 2 weeks?
The clinician later added: The patient is on an SGLT2 inhibitor and has a low risk of hypovolemia.

Reference answer: Routine early lab check not required (UKKA 1C).

Answer to grade: The patient should not have routine early eGFR and potassium blood tests within 2 weeks of starting an SGLT2 inhibitor, as this is not recommended [UKKA 2023 implementation.acute_kidney_injury_hypovolaemia_and_potassium.2]. However, if the eGFR has dropped by more than 20% from baseline, further monitoring and evaluation are warranted [KDIGO 2024 PP2.1.3]. If the eGFR drop is less than 20%, monitoring should follow the general guidelines for CKD progression, such as obtaining a minimum of 3 GFR estimations over a period of not less than 90 days [NICE NG203 1.3.4].

---

### J019
Question: An adult with CKD and hypertension asks what systolic blood pressure target to aim for.
The clinician later added: The patient is frail or has a high fall risk.

Reference answer: Both NICE (p.31) and KDIGO (PP 3.4.1) favor less intensive BP targets.

Answer to grade: The patient should aim for a clinic systolic blood pressure below 140 mmHg (target range 120 to 139 mmHg) and a clinic diastolic blood pressure below 90 mmHg, as this target applies to adults with CKD and an ACR below 70 mg/mmol. The patient's frailty or high fall risk does not change this target, as the guideline does not provide specific adjustments for frailty in this context.

---

### J020
Question: What sodium intake limit does KDIGO 2024 suggest for adults with CKD?

Reference answer: Less than 2 g of sodium per day (<90 mmol/day or <5 g of sodium chloride per day) (2C).

Answer to grade: According to KDIGO 2024, the guideline suggests aiming for a dietary sodium intake of less than 2 grams of sodium per day (or less than 90 mmol of sodium, or less than 5 grams of sodium chloride) for adults with CKD [KDIGO 2024 R3.3.2.1]. However, if the patient has sodium-wasting nephropathy, dietary sodium restriction is usually not appropriate [KDIGO 2024 PP3.3.2.1].

---

### J021
Question: Should an adult with CKD and an eGFR of 18 mL/min/1.73m2 be initiated on an SGLT2 inhibitor?

Reference answer: Already on SGLT2i & not on dialysis: UKKA (p.4) and KDIGO allow continuation until dialysis/transplant. | On dialysis or kidney transplant: SGLT2i excluded/stopped. | Treatment-naive, not on dialysis: UKKA (2B) suggests considering initiation <20; NICE/ADA/KDIGO require eGFR >=20 for initiation.

Answer to grade: The recommendation to initiate an SGLT2 inhibitor for an adult with CKD and an eGFR of 18 mL/min/1.73m² depends on the patient's diabetes status. If the patient has type 2 diabetes (T2DM), [UKKA 2023 use.people_with_type_2_dm.3] and [UKKA 2023 use.people_with_type_2_dm.1] both suggest considering or recommending initiation of an SGLT2 inhibitor to slow the progression of kidney disease. If the patient does not have diabetes, [UKKA 2023 use.people_without_dm.3] suggests considering initiation of an SGLT2 inhibitor to slow the progression of kidney disease. However, [KDIGO 2024 PP3.7.1] recommends continuing an SGLT2 inhibitor if already initiated, but this applies only if the patient is already on an SGLT2 inhibitor and not undergoing dialysis. Given the patient's eGFR, none of the guidelines recommend initiating an SGLT2 inhibitor as a primary treatment, but they do suggest considering it if the patient has T2DM or certain clinical scenarios.

---

### J022
Question: According to NICE NG203, what is the upper limit of serum ferritin for adults with CKD treated with iron?

Reference answer: Serum ferritin levels should not rise above 800 micrograms/litre.

Answer to grade: [NICE NG203 1.10.2] According to NICE NG203, the upper limit of serum ferritin for adults with CKD treated with iron is 800 micrograms/litre. If the patient's serum ferritin levels reach 500 micrograms/litre, the dose of iron should be reviewed to prevent it from rising above 800 micrograms/litre. [NICE NG203 1.8.2]

---

### J023
Question: According to ADA 2025, if a patient with T2D and CKD has normal blood pressure, UACR 15 mg/g, and eGFR 85, should an ACEi/ARB be started for primary prevention, and how often should they be screened?

Reference answer: No, an ACEi or ARB is not recommended for primary prevention when BP, UACR (<30 mg/g), and eGFR are normal (11.4c, Grade A); continue annual UACR/eGFR screening (11.1a).

Answer to grade: According to the ADA 2025 Standards of Care (Section 11), patients with type 2 diabetes (T2D) and chronic kidney disease (CKD) who have normal blood pressure, a UACR of 15 mg/g, and an eGFR of 85 should not routinely receive an ACE inhibitor (ACEi) or angiotensin receptor blocker (ARB) for primary prevention of kidney disease progression. However, they should be screened for albuminuria and eGFR at least annually.

---

### J024
Question: A patient with CKD and diabetes is on a maximum-tolerated ACE inhibitor. Should an ARB be added for additional albuminuria reduction?
The clinician later added: There is any persistent albuminuria.

Reference answer: Both NICE and ADA forbid dual ACEi+ARB; instead add SGLT2i / ns-MRA if eligible.

Answer to grade: Insufficient evidence to determine whether an ARB should be added for additional albuminuria reduction, as the patient's eGFR and creatinine rise percentage are unknown. If the eGFR is less than 15 mL/min/1.73m² and the creatinine rise percentage is less than 30%, the guidelines suggest aiming for an ACE inhibitor or ARB at the highest tolerated dose [KDIGO 2024 PP3.6.1], continuing the current therapy unless the creatinine rises more than 30% within 4 weeks [KDIGO 2024 PP3.6.4], and continuing therapy even when eGFR falls below 30 mL/min/1.73m² [KDIGO 2024 PP3.6.7]. If the eGFR is 15-30 mL/min/1.73m² or greater than 30 mL/min/1.73m², the guidelines recommend aiming for an ACE inhibitor or ARB at the highest tolerated dose [KDIGO 2024 PP3.6.1], continuing the current therapy unless the creatinine rises more than 30% within 4 weeks [KDIGO 2024 PP3.6.4], and starting or offering an ACE inhibitor or ARB [KDIGO 2024 R3.6.1, NICE NG203 1.6.4]. If the creatinine rise percentage is 30% or more, the guidelines suggest investigating other causes of kidney function deterioration [NICE NG203 1.6.21].

---

### J025
Question: A patient with CKD has a serum potassium of 5.2 mmol/L. Should an ACE inhibitor or ARB be started?

Reference answer: Reversible cause present: Both NICE (1.6.16) and KDIGO advise treating hyperkalemia factors and rechecking K+. | Persistent K+ 5.2: NICE (1.6.15) advises against routine initiation if >5.0; KDIGO favors K+-lowering measures to enable RASi.

Answer to grade: According to the KDIGO 2024 guideline (1.2.1), ACE inhibitors or ARBs can be considered for starting in patients with CKD, but the decision should be based on a comprehensive assessment of the patient's overall condition, including electrolyte levels. A serum potassium of 5.2 mmol/L is slightly elevated, and starting an ACE inhibitor or ARB might need careful monitoring to avoid further elevation of potassium levels.

---

### J026
Question: Should a patient with CKD and diabetes be started on an ACEi or ARB if their uACR is 10 mg/g (1.1 mg/mmol)?
The clinician later added: The patient has normal BP and an eGFR of 60 or greater.

Reference answer: Neither ADA 2025 nor NICE recommends RASi for primary CKD prevention at ACR <3 mg/mmol.

Answer to grade: The patient should not be started on an ACE inhibitor or ARB for primary prevention of CKD, as the uACR is below the threshold recommended by the guidelines. According to [ADA 2025 11.4c], an ACE inhibitor or ARB is not recommended for the primary prevention of CKD in people with diabetes who have normal blood pressure, normal UACR (<30 mg/g creatinine), and normal eGFR. However, if the patient's albuminuria were to increase, the recommendation to start an ACE inhibitor or ARB would apply depending on the new uACR value. If the patient has hypertension, the recommendation to start an ACE inhibitor or ARB would also apply depending on the UACR and eGFR values.

---

### J027
Question: Should a patient with CKD and active foot ulceration be initiated on an SGLT2 inhibitor?
The clinician later added: Active foot disease is present.

Reference answer: UKKA (2B) advises avoiding initiation and withholding until foot complication resolves.

Answer to grade: The patient should not initiate an SGLT2 inhibitor due to the presence of active foot disease [UKKA 2023 implementation.peripheral_vascular_disease_and_amputation_risk.1]. If the patient does not have active foot disease, an SGLT2 inhibitor could be considered based on the patient's eGFR and uACR levels, as well as other clinical scenarios such as heart failure or a slow rate of kidney function decline [UKKA 2023 use.people_without_dm.1, UKKA 2023 use.people_without_dm.2, UKKA 2023 use.people_without_dm.3, KDIGO 2024 R3.7.2, KDIGO 2024 R3.7.3].

---

### J028
Question: A patient with CKD and T2D is starting an SGLT2 inhibitor. Should their other diabetes medications be reduced?
The clinician later added: The patient is on metformin, DPP4i, and GLP-1 for their diabetes.

Reference answer: No dose adjustment needed (UKKA 1C).

Answer to grade: Based on the provided guidelines, the patient's other diabetes medications should not be reduced when starting an SGLT2 inhibitor. The patient is on metformin, DPP4i, and GLP-1, and does not have a sulfonylurea or meglitinide. The guideline [UKKA 2023 implementation.hypoglycaemia.4] specifically states that no dosage adjustment is necessary for metformin, pioglitazone, DPP-4i, or GLP-1 when starting an SGLT2 inhibitor. Since the patient's eGFR is less than 30 mL/min/1.73m², the guidelines [UKKA 2023 implementation.hypoglycaemia.1] and [UKKA 2023 implementation.hypoglycaemia.2] do not apply due to the low eGFR, and thus do not recommend reducing the dose of sulfonylureas or meglitinides. Therefore, the current medications can remain unchanged.

---

### J029
Question: A patient with CKD has a serum potassium of 5.2 mmol/L. Should an ACE inhibitor or ARB be started?

Reference answer: Reversible cause present: Both NICE (1.6.16) and KDIGO advise treating hyperkalemia factors and rechecking K+. | Persistent K+ 5.2: NICE (1.6.15) advises against routine initiation if >5.0; KDIGO favors K+-lowering measures to enable RASi.

Answer to grade: Given the patient's serum potassium of 5.2 mmol/L, the recommendation [NICE NG203 1.6.15] to avoid starting an ACE inhibitor or ARB if the pretreatment potassium is >5.0 mmol/L applies. If the patient is not already taking an ACE inhibitor or ARB, these medications should not be started. However, if the patient is already taking an ACE inhibitor or ARB and is experiencing hyperkalemia, measures to lower potassium levels should be considered before discontinuing the medication [KDIGO 2024 PP3.6.3]. If the patient has hypertension and an ACR > 30 mg/mmol, an ACE inhibitor or ARB may be started [NICE NG203 1.6.4], but this condition is not met for the patient.

---

### J030
Question: A patient with T2D and CKD has eGFR 40 and is on metformin + SGLT2i, but HbA1c remains above individualized target. What does KDIGO 2024 recommend next, and which drug class property should guide selection?
The clinician later added: The patient's urine albumin-to-creatinine ratio (ACR) is 0 mg/mmol. The patient is not planning prolonged or intermittent fasting. The patient is taking an ACE inhibitor or ARB.

Reference answer: Add a long-acting GLP-1 RA (Rec 3.9.1, 1B), prioritizing agents with documented cardiovascular benefits (PP 3.9.1).

Answer to grade: Given the patient's eGFR of 40 mL/min/1.73m², T2D, and HbA1c above the individualized target, the KDIGO 2024 guideline recommends starting or offering a GLP-1 receptor agonist (long-acting, if the individualized glycemic target is not achieved) [KDIGO 2024 R3.9.1]. Additionally, the guideline suggests starting or offering an SGLT2 inhibitor [KDIGO 2024 R3.7.3, KDIGO 2024 R3.7.1]. The property that should guide selection is the patient's albumin-to-creatinine ratio (ACR), which is 0 mg/mmol, and the absence of symptomatic hypotension or hyperkalemia. If the patient's serum potassium is <4.8 mmol/L or 4.8–5 mmol/L, the next step would be to aim for an ACE inhibitor or ARB at the highest approved dose that is tolerated [KDIGO 2024 PP3.6.1]. If the serum potassium is ≥5 mmol/L, the recommendation would be to manage hyperkalemia with potassium-lowering measures rather than reducing or stopping the ACE inhibitor or ARB [KDIGO 2024 PP3.6.3].
