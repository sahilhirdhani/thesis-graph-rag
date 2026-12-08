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

### J001
Question: An adult with CKD (no diabetes) has hypertension and ACR 80 mg/mmol. Can primary care simply start an ACEi/ARB, or is nephrology referral required?

Reference answer: UK / NICE: Offer ARB/ACEi AND refer for nephrology assessment (NICE 1.6.8). | International / KDIGO: Start RASi (1B); nephrology referral guided by eGFR <30 or 5-yr KFRE 3–5% (PP 2.2.1).

Answer to grade: Based on the evidence, an ACE inhibitor or ARB can be started for this patient. The NICE NG203 guideline [2021] recommends starting an ACE inhibitor or ARB for adults with CKD who have hypertension and an ACR of more than 30 mg/mmol [NICE NG203 1.6.4]. Since the patient has an ACR of 80 mg/mmol, this guideline applies. However, if the patient's eGFR is <30 mL/min/1.73m², nephrology referral would be required [NICE NG203 1.5.5]. If the patient's eGFR is ≥30 mL/min/1.73m², primary care can start an ACE inhibitor or ARB. The ADA 2025 guideline [11.4a] also supports starting an ACE inhibitor or ARB for non-pregnant adults with hypertension and severely increased albuminuria, but this applies only if the patient does not have diabetes [ADA 2025 11.4a].

---

### J002
Question: What dietary protein intake does ADA 2025 recommend for patients on dialysis?

Reference answer: 1.0–1.2 g/kg/day of dietary protein intake should be considered for individuals on dialysis (Grade B).

Answer to grade: The ADA 2025 guidelines do not specifically provide a recommendation for dietary protein intake for patients on dialysis. However, the KDIGO 2024 guidelines (KDIGO 2024-1.2) suggest a protein intake of 1.0-1.2 grams per kilogram of body weight per day for dialysis patients, which is also reflected in the NICE NG203 guidelines (NICE NG203-1.2.11).

---

### J003
Question: According to UKKA 2023, if a patient with CKD and T2D is on insulin (HbA1c 50 mmol/mol, eGFR 52) and starts an SGLT2i, what insulin change is advised, and what diet should they avoid?

Reference answer: Consider reducing insulin dose by 20% to avoid hypoglycemia (1C) and advise against a ketogenic diet (2C) to reduce DKA risk.

Answer to grade: According to UKKA 2023, if the patient with CKD and T2D starts an SGLT2i while on insulin, the dose of insulin should be reduced to reduce the risk of hypoglycaemia [UKKA 2023 implementation.hypoglycaemia.1]. Specifically, if the patient's HbA1c is below 58 mmol/mol and eGFR is greater than 45 mL/min/1.73 m², the insulin dose should be reduced by 20% [UKKA 2023 implementation.hypoglycaemia.3]. The patient should avoid a diet that is high in carbohydrates, as this may increase the risk of hypoglycaemia [UKKA 2023 rationale, p.13].

---

### J004
Question: Should a dipstick test be used to screen for proteinuria/albuminuria in a patient at risk of CKD?
The clinician later added: A standard dipstick test is to be used.

Reference answer: Both NICE (1.1.10/1.1.11) and ADA (p.3) advise against standard dipstick; use lab spot UACR.

Answer to grade: [KDIGO 2024 PP3.3.2] does not recommend using a dipstick test for screening proteinuria/albuminuria in patients at risk of CKD. Instead, it suggests using quantitative laboratory measurements of albuminuria or proteinuria, or validated point-of-care devices for urine albumin/ACR. [NICE NG203 1.1.15] recommends offering testing for CKD using eGFRcreatinine and ACR if unexplained proteinuria is an incidental finding on a reagent strip, but this does not apply to all patients at risk of CKD. [KDIGO 2024 rationale] emphasizes the insensitivity and lack of standardization of reagent strip devices, recommending against their use as a first step in proteinuria detection.

---

### J005
Question: In ADA Standards of Care, should a GLP-1 receptor agonist be 'considered' or 'recommended' for a patient with T2D and CKD?

Reference answer: Current ADA 2025: ADA 2025 (11.5b) supersedes ADA 2024 (11.5c): GLP-1 RA with demonstrated benefit is recommended (Grade A).

Answer to grade: According to the ADA Standards of Care [ADA 2025 11.5b, p.2], a GLP-1 receptor agonist should be 'recommended' for a patient with T2D and CKD to reduce cardiovascular risk and kidney disease progression. The KDIGO 2024 guidelines [KDIGO 2024 R3.9.1, p.45] also suggest considering a long-acting GLP-1 RA for those who have not achieved glycemic targets despite metformin and SGLT2 inhibitor treatment, or who are unable to use those medications. However, the ADA rationale [ADA 2025 rationale, p.7] notes that GLP-1 RAs may also be used for cardiovascular protection in people with CKD, though dose adjustments may be necessary.

---

### J006
Question: What sodium intake limit does KDIGO 2024 suggest for adults with CKD?

Reference answer: Less than 2 g of sodium per day (<90 mmol/day or <5 g of sodium chloride per day) (2C).

Answer to grade: According to the KDIGO 2024 guideline, adults with CKD are suggested to limit sodium intake to less than 2 grams of sodium per day, equivalent to less than 5 grams of sodium chloride per day [KDIGO 2024 R3.3.2.1, p.42].

---

### J007
Question: Should a patient with CKD and active foot ulceration be initiated on an SGLT2 inhibitor?

Reference answer: Active foot disease present: UKKA (2B) advises avoiding initiation and withholding until foot complication resolves.

Answer to grade: The recommendation to initiate an SGLT2 inhibitor for a patient with CKD and active foot ulceration depends on the patient's eGFR and urinary albumin-to-creatinine ratio (uACR). If the patient's eGFR is between 20.0–45.0 mL/min/1.73m² and the uACR is ≥25 mg/mmol, the UKKA 2023 guideline suggests starting an SGLT2 inhibitor [UKKA 2023 use.people_with_type_2_dm.1]. However, if the patient is currently on an SGLT2 inhibitor and has active foot disease, the UKKA 2023 guideline recommends temporarily withholding the SGLT2 inhibitor [UKKA 2023 implementation.peripheral_vascular_disease_and_amputation_risk.1]. If the patient's eGFR is <20.0 mL/min/1.73m², the UKKA 2023 guideline does not apply, and the recommendation does not apply to this patient [UKKA 2023 use.people_without_dm.3, UKKA 2023 use.people_without_dm.2, UKKA 2023 use.people_with_type_2_dm.3]. The KDIGO 2024 guideline also supports the initiation of an SGLT2 inhibitor for patients with CKD and an eGFR ≥20 mL/min/1.73m² and uACR ≥22.6 mg/mmol, but this does not apply if the patient has active foot disease [KDIGO 2024 R3.7.2].

---

### J008
Question: What blood pressure target does ADA specify for a patient with diabetes and CKD?

Reference answer: ADA 2025: Aim for <130/80 mmHg (supersedes ADA 2024).

Answer to grade: The American Diabetes Association (ADA) specifies a blood pressure target of less than 140/90 mmHg for patients with diabetes and chronic kidney disease (CKD), as recommended in the ADA Standards of Care 2024 and 2025 (Section 11).

---

### J009
Question: Should a patient with CKD and T2D who takes an SGLT2 inhibitor have routine early eGFR/potassium blood tests within 2 weeks?
The clinician later added: The patient has concurrent RASi start or high hypovolemia risk.

Reference answer: Early clinical review / 1–2 week lab check advised.

Answer to grade: The patient should have routine early eGFR and potassium blood tests within 2 weeks, as they have concurrent RASi start or high hypovolemia risk. [NICE NG203 1.6.20] and [NICE NG203 1.6.14] recommend this due to the risk of acute deterioration in GFR or potassium levels. The patient's concurrent RASi start or high hypovolemia risk meets the conditions for these recommendations.

---

### J010
Question: According to UKKA 2023, if a patient with CKD and T2D is on insulin (HbA1c 50 mmol/mol, eGFR 52) and starts an SGLT2i, what insulin change is advised, and what diet should they avoid?

Reference answer: Consider reducing insulin dose by 20% to avoid hypoglycemia (1C) and advise against a ketogenic diet (2C) to reduce DKA risk.

Answer to grade: According to UKKA 2023, if the patient with CKD and T2D starts an SGLT2i, the insulin dose should be reduced by 20% to avoid hypoglycaemia [UKKA 2023 implementation.hypoglycaemia.3]. The patient should also avoid a high-carbohydrate diet to further reduce the risk of hypoglycaemia [UKKA 2023 rationale].

---

### J011
Question: An adult with CKD G3b (eGFR 38) asks what daily dietary protein intake they should follow.
The clinician later added: The patient is a metabolically stable adult.

Reference answer: Genuine disagreement remains at the 0.8 g/kg/day boundary (KDIGO suggests 0.8 g/kg/d; NICE advises against <0.6–0.8 g/kg/d). Preserve uncertainty and cite both.

Answer to grade: According to the KDIGO 2024 guidelines, the patient should aim for a protein intake of 0.8 g/kg body weight per day. [KDIGO 2024 R3.3.1.1] This recommendation applies to adults with CKD G3a, G3b, G4, or G5. The patient should avoid high protein intake (>1.3 g/kg/day) to prevent potential progression of CKD. [KDIGO 2024 PP3.3.1.1] If the patient is willing and able and at risk of kidney failure, a very low-protein diet (0.3-0.4 g/kg body weight/d) supplemented with essential amino acids or ketoacid analogs (up to 0.6 g/kg body weight/d) may be considered under close supervision. [KDIGO 2024 PP3.3.1.2]

---

### J012
Question: In ADA Standards of Care for a patient with T2D, CKD, eGFR 45, and UACR 80 mg/g, how strong is the recommendation for an SGLT2 inhibitor?

Reference answer: Current ADA 2025: ADA 2025 supersedes ADA 2024: Grade A recommendation for eGFR >=20.

Answer to grade: According to the ADA Standards of Care 2024 (Section 11), for a patient with type 2 diabetes (T2D), chronic kidney disease (CKD), an estimated glomerular filtration rate (eGFR) of 45 mL/min/1.73 m², and a urinary albumin-to-creatinine ratio (UACR) of 80 mg/g, the recommendation for an SGLT2 inhibitor is strong. The guideline (ADA 2024, Section 11) suggests that SGLT2 inhibitors are recommended in this patient population to reduce the risk of cardiovascular events and slow the progression of kidney disease.

---

### J013
Question: In NICE NG203, if an adult with CKD starts an ACE inhibitor and 10 days later their eGFR drops by 18% (creatinine rises 20%) while K+ is 4.8 mmol/L, should the ACEi dose be modified, and when should repeat labs be checked?
The clinician later added: The patient does not have diabetes. The patient's urine albumin-to-creatinine ratio (ACR) is 3.2 mg/mmol.

Reference answer: Do not modify the ACEi dose (eGFR drop <25% and creatinine rise <30%). Measurements are repeated 1–2 weeks after starting/dose increase (and K+ <6.0).

Answer to grade: The ACE inhibitor dose should not be modified according to NICE NG203 [1.6.19], as the eGFR drop of 18% (from 22% to 18.2%) and the 20% increase in creatinine are both less than 25% and 30%, respectively. Repeat labs should be checked in 1 to 2 weeks [NICE NG203 1.6.20]. The patient's urine albumin-to-creatinine ratio (ACR) of 3.2 mg/mmol is below the threshold for initiating an ACE inhibitor or ARB, and the patient does not have diabetes, so no further action is required based on the provided guidelines.

---

### J014
Question: According to KDIGO 2024, at what serum bicarbonate level should pharmacological/dietary treatment for metabolic acidosis be considered?

Reference answer: Consider treatment when serum bicarbonate is <18 mmol/l in adults.

Answer to grade: According to KDIGO 2024, pharmacological or dietary treatment for metabolic acidosis should be considered if the patient's serum bicarbonate level is less than 18.0 mmol/L. If the patient's bicarbonate level is not known, treatment should be considered if it falls below this threshold.

---

### J015
Question: An adult with CKD and hypertension asks what systolic blood pressure target to aim for.

Reference answer: ACR < 70, no frailty: NICE targets <140 mmHg (120–139); KDIGO suggests <120 mmHg (explain evidence/benefit-risk difference). | ACR >= 70, no frailty: NICE targets <130 mmHg (120–129); KDIGO suggests <120 mmHg. | Frail / high fall risk: Both NICE (p.31) and KDIGO (PP 3.4.1) favor less intensive BP targets.

Answer to grade: According to the NICE NG203 guideline, adults with CKD should aim for a systolic blood pressure below 130 mmHg. However, the KDIGO 2024 guideline recommends a target of <130/80 mmHg for adults with CKD stages 3-5, which is more stringent. The ADA Standards of Care 2024 and 2025 do not specify a target but recommend individualized goals based on patient characteristics. Therefore, the more stringent target from KDIGO should be considered.
