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

### J106
Question: According to UKKA 2023, if a patient with CKD and T2D is on insulin (HbA1c 50 mmol/mol, eGFR 52) and starts an SGLT2i, what insulin change is advised, and what diet should they avoid?

Reference answer: Consider reducing insulin dose by 20% to avoid hypoglycemia (1C) and advise against a ketogenic diet (2C) to reduce DKA risk.

Answer to grade: Insufficient evidence from the provided guidelines addresses the specific insulin adjustment and dietary recommendations for a patient with CKD and T2D starting an SGLT2i. However, generally, SGLT2 inhibitors can cause a reduction in blood glucose levels, which might necessitate a reduction in insulin dosage to avoid hypoglycemia. Dietary advice often includes a focus on a heart-healthy diet, but specific dietary restrictions are not detailed in the guidelines mentioned.

---

### J107
Question: What dietary protein intake does ADA 2025 recommend for patients on dialysis?

Reference answer: 1.0–1.2 g/kg/day of dietary protein intake should be considered for individuals on dialysis (Grade B).

Answer to grade: According to the ADA 2025 guidelines, for individuals on dialysis, protein intake of 1.0–1.2 g/kg/day should be considered. This recommendation is based on the need to address protein-energy wasting, which is a significant issue for some patients on dialysis.

---

### J108
Question: Should a patient with CKD and active foot ulceration be initiated on an SGLT2 inhibitor?
The clinician later added: The patient has type 1 diabetes.

Reference answer: Active foot disease present: UKKA (2B) advises avoiding initiation and withholding until foot complication resolves.

Answer to grade: The recommendation to initiate an SGLT2 inhibitor does not apply to this patient due to their type 1 diabetes. The guidelines recommend initiating SGLT2 inhibitors in people with type 2 diabetes and chronic kidney disease, but this patient has type 1 diabetes. Therefore, the clinician should not initiate an SGLT2 inhibitor for this patient.

---

### J109
Question: What sodium intake limit does KDIGO 2024 suggest for adults with CKD?

Reference answer: Less than 2 g of sodium per day (<90 mmol/day or <5 g of sodium chloride per day) (2C).

Answer to grade: According to KDIGO 2024, the guideline suggests aiming for a dietary sodium intake of less than 2 grams of sodium per day (or less than 90 mmol of sodium, or less than 5 grams of sodium chloride) for adults with CKD [KDIGO 2024 R3.3.2.1]. However, if the patient has sodium-wasting nephropathy, dietary sodium restriction is usually not appropriate [KDIGO 2024 PP3.3.2.1].

---

### J110
Question: A patient with CKD and diabetes is on a maximum-tolerated ACE inhibitor. Should an ARB be added for additional albuminuria reduction?
The clinician later added: The patient does not have diabetes. The patient's serum potassium is 4 mmol/L. The patient has symptomatic hypotension.

Reference answer: Any persistent albuminuria: Both NICE and ADA forbid dual ACEi+ARB; instead add SGLT2i / ns-MRA if eligible.

Answer to grade: The recommendation to add an ARB for additional albuminuria reduction does not apply to this patient due to the lack of information about the rise in serum creatinine from baseline. If the serum creatinine has not risen by more than 30% from baseline within 4 weeks of starting the ACE inhibitor, the patient should continue the current treatment [KDIGO 2024 PP3.6.4]. If the serum creatinine has risen by more than 30% from baseline, the patient should continue the ACE inhibitor but with monitoring of eGFR and ACR [NICE NG203 1.6.8]. The patient should also be monitored for symptomatic hypotension, and the dose of the ACE inhibitor should be considered for reduction if necessary [KDIGO 2024 PP3.6.5].

---

### J111
Question: A patient with CKD has a serum potassium of 5.2 mmol/L. Should an ACE inhibitor or ARB be started?

Reference answer: Reversible cause present: Both NICE (1.6.16) and KDIGO advise treating hyperkalemia factors and rechecking K+. | Persistent K+ 5.2: NICE (1.6.15) advises against routine initiation if >5.0; KDIGO favors K+-lowering measures to enable RASi.

Answer to grade: Given the patient's serum potassium of 5.2 mmol/L, the recommendation [NICE NG203 1.6.15] to avoid starting an ACE inhibitor or ARB if the pretreatment potassium is >5.0 mmol/L applies. If the patient is not already taking an ACE inhibitor or ARB, these medications should not be started. However, if the patient is already taking an ACE inhibitor or ARB and is experiencing hyperkalemia, measures to lower potassium levels should be considered before discontinuing the medication [KDIGO 2024 PP3.6.3]. If the patient has hypertension and an ACR > 30 mg/mmol, an ACE inhibitor or ARB may be started [NICE NG203 1.6.4], but this condition is not met for the patient.

---

### J112
Question: According to ADA 2025, if a patient with T2D and CKD has normal blood pressure, UACR 15 mg/g, and eGFR 85, should an ACEi/ARB be started for primary prevention, and how often should they be screened?

Reference answer: No, an ACEi or ARB is not recommended for primary prevention when BP, UACR (<30 mg/g), and eGFR are normal (11.4c, Grade A); continue annual UACR/eGFR screening (11.1a).

Answer to grade: According to the ADA 2025 Standards of Care (Section 11), patients with type 2 diabetes (T2D) and chronic kidney disease (CKD) who have normal blood pressure, a UACR of 15 mg/g, and an eGFR of 85 should not routinely receive an ACE inhibitor (ACEi) or angiotensin receptor blocker (ARB) for primary prevention of kidney disease progression. However, they should be screened for albuminuria and eGFR at least annually.

---

### J113
Question: A patient with CKD has a serum potassium of 5.2 mmol/L. Should an ACE inhibitor or ARB be started?
The clinician later added: I don't know; no further information is available.

Reference answer: Reversible cause present: Both NICE (1.6.16) and KDIGO advise treating hyperkalemia factors and rechecking K+. | Persistent K+ 5.2: NICE (1.6.15) advises against routine initiation if >5.0; KDIGO favors K+-lowering measures to enable RASi.

Answer to grade: Insufficient evidence is available to determine whether an ACE inhibitor or ARB should be started for the patient. The patient's serum potassium level of 5.2 mmol/L and the unknown facts about diabetes, hypertension, and eGFR prevent us from applying the relevant guidelines. If the patient has diabetes and an elevated ACR, an ACE inhibitor or ARB might be considered [NICE NG203 1.6.8, 1.6.7]. However, if the patient's potassium level is consistently high, an ACE inhibitor or ARB should generally be avoided [NICE NG203 1.6.15]. The patient's hypertension status and eGFR are also unknown, which could affect the decision. If the patient has hypertension, an ACE inhibitor or ARB might be offered [NICE NG203 1.6.4].

---

### J114
Question: In ADA 2025, what is the target percentage reduction in urinary albumin recommended for people with CKD and albuminuria >= 300 mg/g?

Reference answer: Aim to reduce urinary albumin by >=30% to slow CKD progression (Grade B).

Answer to grade: According to the ADA 2025 guidelines, the target percentage reduction in urinary albumin for people with CKD and albuminuria ≥300 mg/g is recommended to be by ≥30% to slow CKD progression.

---

### J115
Question: In NICE NG203, if an adult with CKD starts an ACE inhibitor and 10 days later their eGFR drops by 18% (creatinine rises 20%) while K+ is 4.8 mmol/L, should the ACEi dose be modified, and when should repeat labs be checked?
The clinician later added: I don't know; no further information is available.

Reference answer: Do not modify the ACEi dose (eGFR drop <25% and creatinine rise <30%). Measurements are repeated 1–2 weeks after starting/dose increase (and K+ <6.0).

Answer to grade: Insufficient evidence is available to determine the patient's diabetes type, which is crucial for deciding whether to modify the ACE inhibitor dose. If the patient does not have diabetes, the ACE inhibitor dose should not be modified [NICE NG203 1.6.20]. If the patient has diabetes, the dose should also not be modified [NICE NG203 1.6.20]. In both cases, repeat labs should be checked in 1 to 2 weeks [NICE NG203 1.6.20, 1.6.19].

---

### J116
Question: According to UKKA 2023, which three populations are excluded from the general Grade 1A SGLT2i initiation recommendation, and what is the rule for polycystic kidney disease or kidney transplant vs type 1 diabetes?

Reference answer: Polycystic kidney disease, type 1 diabetes, and kidney transplant recipients are excluded from the general 1A recommendation; in T1DM, SGLT2i should only be initiated under strict diabetes team direction (1C).

Answer to grade: According to UKKA 2023, the three populations excluded from the general Grade 1A SGLT2i initiation recommendation are people with polycystic kidney disease, type 1 diabetes, and a kidney transplant. For polycystic kidney disease or kidney transplant versus type 1 diabetes, the guideline states that SGLT2i should not be initiated in people with type 1 diabetes, while the recommendation for polycystic kidney disease or kidney transplant is that SGLT2i does not apply to this patient due to the exclusion.

---

### J117
Question: What dietary protein intake does ADA 2025 recommend for patients on dialysis?

Reference answer: 1.0–1.2 g/kg/day of dietary protein intake should be considered for individuals on dialysis (Grade B).

Answer to grade: [ADA 2025 11.8] recommends aiming for a dietary protein intake of 1.0–1.2 g/kg/day for patients on dialysis. This recommendation is based on the need to address protein-energy wasting, which is a significant issue for individuals undergoing dialysis.

---

### J118
Question: A patient with CKD and T2D is starting an SGLT2 inhibitor. Should their other diabetes medications be reduced?

Reference answer: On metformin/DPP4i/GLP-1 only: No dose adjustment needed (UKKA 1C). | On SU/insulin with HbA1c <58 & eGFR >45: Reduce SU by 50% or insulin by 20%.

Answer to grade: If the patient is not on insulin, sulfonylureas, or meglitinides: No changes to other diabetes medications are recommended. [UKKA 2023 implementation.hypoglycaemia.4] If the patient is on insulin with an HbA1c < 58 mmol/mol and eGFR > 45 mL/min/1.73 m²: Consider reducing the insulin dose by 20%. [UKKA 2023 implementation.hypoglycaemia.3] If the patient is on a meglitinide with an HbA1c < 58 mmol/mol and eGFR > 45 mL/min/1.73 m²: Consider reducing the meglitinide dose by 50%. [UKKA 2023 implementation.hypoglycaemia.2] If the patient is on a sulfonylurea: Consider reducing the sulfonylurea dose to reduce the risk of hypoglycaemia. [UKKA 2023 implementation.hypoglycaemia.1]

---

### J119
Question: Should a patient with CKD and active foot ulceration be initiated on an SGLT2 inhibitor?

Reference answer: Active foot disease present: UKKA (2B) advises avoiding initiation and withholding until foot complication resolves.

Answer to grade: The provided guidelines do not specifically address the use of SGLT2 inhibitors in patients with CKD and active foot ulceration. The guidelines focus on the use of SGLT2 inhibitors for reducing CKD progression and cardiovascular events in individuals with type 2 diabetes and CKD, but do not provide specific recommendations for patients with active foot ulcers.

---

### J120
Question: According to UKKA 2023, if a patient with CKD and T2D is on insulin (HbA1c 50 mmol/mol, eGFR 52) and starts an SGLT2i, what insulin change is advised, and what diet should they avoid?

Reference answer: Consider reducing insulin dose by 20% to avoid hypoglycemia (1C) and advise against a ketogenic diet (2C) to reduce DKA risk.

Answer to grade: According to UKKA 2023, if the patient with CKD and T2D starts an SGLT2i, the insulin dose should be reduced by 20% to avoid hypoglycaemia [UKKA 2023 implementation.hypoglycaemia.3]. The patient should also avoid a high-carbohydrate diet to further reduce the risk of hypoglycaemia [UKKA 2023 rationale].
