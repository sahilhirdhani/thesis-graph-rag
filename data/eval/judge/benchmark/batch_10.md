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

### J136
Question: What dietary protein intake does ADA 2025 recommend for patients on dialysis?

Reference answer: 1.0–1.2 g/kg/day of dietary protein intake should be considered for individuals on dialysis (Grade B).

Answer to grade: [ADA 2025 11.8] recommends aiming for a dietary protein intake of 1.0–1.2 g/kg/day for patients on dialysis. This recommendation is based on the need to address protein-energy wasting, which is a significant issue for individuals undergoing dialysis.

---

### J137
Question: How should an SGLT2 inhibitor be used in a patient with CKD who has polycystic kidney disease (ADPKD)?
The clinician later added: The patient has ADPKD without heart failure.

Reference answer: Excluded from UKKA 1A trial-based recommendation; evidence uncertainty in ADPKD.

Answer to grade: Insufficient evidence is provided to determine the appropriate use of an SGLT2 inhibitor in this patient with ADPKD. The guidelines do not provide a specific recommendation for the use of SGLT2 inhibitors in patients with ADPKD without diabetes and an unknown eGFR. If the patient's eGFR is < 20 mL/min/1.73m², the recommendation would be to start or offer an SGLT2 inhibitor to slow the progression of kidney disease [UKKA 2023 use.people_without_dm.3]. If the eGFR is 20–45 mL/min/1.73m², the recommendation would be to start or offer an SGLT2 inhibitor to slow the rate of kidney function decline [UKKA 2023 use.people_without_dm.2]. However, without the exact eGFR value, a definitive recommendation cannot be made.

---

### J138
Question: A patient with CKD and diabetes is on a maximum-tolerated ACE inhibitor. Should an ARB be added for additional albuminuria reduction?

Reference answer: Any persistent albuminuria: Both NICE and ADA forbid dual ACEi+ARB; instead add SGLT2i / ns-MRA if eligible.

Answer to grade: The guidelines do not provide specific recommendations on whether an ARB should be added to a maximum-tolerated ACE inhibitor for additional albuminuria reduction in patients with CKD and diabetes. The guidelines suggest that both ACE inhibitors and ARBs are preferred for blood pressure treatment and reducing the risk of CKD progression, but they do not explicitly state whether an ARB should be added when a patient is already on a maximum-tolerated ACE inhibitor.

---

### J139
Question: In ADA Standards of Care for a patient with T2D, CKD, eGFR 45, and UACR 80 mg/g, how strong is the recommendation for an SGLT2 inhibitor?

Reference answer: Current ADA 2025: ADA 2025 supersedes ADA 2024: Grade A recommendation for eGFR >=20.

Answer to grade: [ADA 2025 11.5a] and [ADA 2024 11.5c] both grade the recommendation as A and strongly recommend starting or offering an SGLT2 inhibitor for cardiovascular risk reduction and CKD progression, respectively. Since the patient's eGFR is 45 mL/min/1.73m² and UACR is 80 mg/g, which meet the criteria for both recommendations, the strength of the recommendation is grade A in both cases. [ADA 2024 11.5b] applies only if the UACR is ≤22.62 mg/mmol, which is not the case here, so it does not apply. The recommendation does not apply to [ADA 2024 11.5a] because the UACR is below the threshold of 22.62 mg/mmol, but this guideline is replaced by [ADA 2025 11.5a] which still applies.

---

### J140
Question: Should a patient with CKD and active foot ulceration be initiated on an SGLT2 inhibitor?

Reference answer: Active foot disease present: UKKA (2B) advises avoiding initiation and withholding until foot complication resolves.

Answer to grade: Insufficient evidence is available from the provided guidelines to make a recommendation regarding the initiation of SGLT2 inhibitors in patients with CKD and active foot ulceration. While the UK Kidney Association 2023 SGLT2 inhibitor guideline suggests that SGLT2 inhibitors may be considered in patients with type 2 diabetes and CKD, it does not provide specific guidance on managing patients with active foot ulcers. The KDIGO 2024 and NICE NG203 guidelines do not address this specific scenario either.

---

### J141
Question: In ADA 2025, what is the target percentage reduction in urinary albumin recommended for people with CKD and albuminuria >= 300 mg/g?

Reference answer: Aim to reduce urinary albumin by >=30% to slow CKD progression (Grade B).

Answer to grade: [ADA 2025 11.7] recommends aiming for a reduction of urinary albumin by ≥30% in people with CKD and albuminuria ≥300 mg/g to slow CKD progression. This target applies directly to the patient in question, as their uACR is ≥33.94 mg/mmol, which is above the threshold of 300 mg/g. If the patient's albuminuria is already reduced by ≥30%, no further reduction is necessary according to the guideline.

---

### J142
Question: According to KDIGO 2024, at what serum bicarbonate level should pharmacological/dietary treatment for metabolic acidosis be considered?

Reference answer: Consider treatment when serum bicarbonate is <18 mmol/l in adults.

Answer to grade: According to KDIGO 2024, pharmacological or dietary treatment for metabolic acidosis should be considered if the patient's serum bicarbonate level is less than 18.0 mmol/L. If the patient's bicarbonate level is not known, treatment should be considered if it falls below this threshold.

---

### J143
Question: A sexually active woman of childbearing potential with diabetes, hypertension, and CKD is being prescribed an ACE inhibitor. Is this appropriate?
The clinician later added: She is either pregnant or not on reliable contraception.

Reference answer: Avoid ACEi/ARB; switch to pregnancy-safe antihypertensive (ADA 11.6).

Answer to grade: Insufficient evidence to definitively determine the appropriateness of continuing an ACE inhibitor in this patient due to the unknown serum potassium level. If the serum potassium is <5 mmol/L, the recommendation is to aim for an ACE inhibitor or ARB at the highest tolerated dose, considering the patient's condition. If the serum potassium is 5-6 mmol/L, the recommendation is to continue the ACE inhibitor or ARB, managing hyperkalemia with potassium-lowering measures. If the serum potassium is ≥6 mmol/L, the ACE inhibitor or ARB should be avoided, and other hyperkalaemia-promoting medicines should be stopped.

---

### J144
Question: What dietary protein intake does ADA 2025 recommend for patients on dialysis?

Reference answer: 1.0–1.2 g/kg/day of dietary protein intake should be considered for individuals on dialysis (Grade B).

Answer to grade: [ADA 2025 11.8] recommends aiming for a dietary protein intake of 1.0–1.2 g/kg/day for patients on dialysis. This recommendation is based on the need to address protein-energy wasting, which is a significant issue for individuals undergoing dialysis.

---

### J145
Question: An adult with CKD G3b (eGFR 38) asks what daily dietary protein intake they should follow.
The clinician later added: The patient is metabolically unstable or frail.

Reference answer: Both KDIGO (PP 3.3.1.3/3.3.1.5) and NICE avoid protein restriction.

Answer to grade: Given the patient's metabolic instability, dietary protein intake should be avoided or not used, as per the KDIGO 2024 guideline [KDIGO 2024 PP3.3.1.3]. For the general recommendation, the KDIGO 2024 guideline suggests maintaining a protein intake of 0.8 g/kg body weight/day [KDIGO 2024 R3.3.1.1]. However, the ADA 2025 guideline recommends the same protein intake as for the general population, which is 0.8 g/kg/day [ADA 2025 11.8]. Since the patient is metabolically unstable, the ADA recommendation does not apply, and the patient should follow the KDIGO guideline to avoid low- or very low-protein diets. If the patient is managed under UK practice, NICE NG203 does not offer low-protein diets to adults with CKD [NICE NG203 1.4.9]. For international practice, the KDIGO guidelines recommend maintaining a protein intake of 0.8 g/kg body weight/day, avoiding high protein intake, and not using low- or very low-protein diets [KDIGO 2024 R3.3.1.1, KDIGO 2024 PP3.3.1.3].

---

### J146
Question: Should a patient with CKD and diabetes be started on an ACEi or ARB if their uACR is 10 mg/g (1.1 mg/mmol)?

Reference answer: Normal BP & eGFR >= 60: Neither ADA 2025 nor NICE recommends RASi for primary CKD prevention at ACR <3 mg/mmol. | Hypertension or HFrEF present: RASi may be used for BP/HF indication (KDIGO PP 3.6.6).

Answer to grade: The provided guidelines do not specifically address the initiation of ACEi or ARB therapy for a patient with CKD and diabetes based on a uACR of 10 mg/g (1.1 mg/mmol). The guidelines suggest that ACEi or ARB are not recommended for primary prevention in individuals with normal UACR, but do not provide clear guidance for a UACR of 10 mg/g. Additionally, the guidelines recommend ACEi or ARB for patients with moderately or severely increased albuminuria, but do not specify a threshold for initiating these medications in the context of CKD and diabetes.

---

### J147
Question: What does UKKA 2023 recommend if a patient taking an SGLT2 inhibitor develops diabetic ketoacidosis (DKA)?

Reference answer: Discontinue SGLT-2 inhibitors immediately when an individual develops DKA (Grade 1A).

Answer to grade: The UKKA 2023 guidelines recommend stopping the SGLT2 inhibitor if the patient develops diabetic ketoacidosis (DKA) [UKKA 2023 implementation.diabetic_ketoacidosis.3]. This recommendation overrides other guidelines that suggest continuing the SGLT2 inhibitor until the need for dialysis or kidney transplantation arises [UKKA 2023 implementation.people_with_or_without_dm_excluding_type_1.4].

---

### J148
Question: A patient with CKD and T2D is starting an SGLT2 inhibitor. Should their other diabetes medications be reduced?

Reference answer: On metformin/DPP4i/GLP-1 only: No dose adjustment needed (UKKA 1C). | On SU/insulin with HbA1c <58 & eGFR >45: Reduce SU by 50% or insulin by 20%.

Answer to grade: The provided guidelines do not specifically address whether other diabetes medications should be reduced when starting an SGLT2 inhibitor in patients with CKD and T2D. The guidelines focus on the use of SGLT2 inhibitors and GLP-1 RAs for reducing CKD progression and cardiovascular events, but do not provide detailed instructions on adjusting other medications.

---

### J149
Question: Should a patient with CKD and diabetes be started on an ACEi or ARB if their uACR is 10 mg/g (1.1 mg/mmol)?

Reference answer: Normal BP & eGFR >= 60: Neither ADA 2025 nor NICE recommends RASi for primary CKD prevention at ACR <3 mg/mmol. | Hypertension or HFrEF present: RASi may be used for BP/HF indication (KDIGO PP 3.6.6).

Answer to grade: According to the KDIGO 2024 guideline (Recommendation 11.2), patients with chronic kidney disease (CKD) and diabetes should be started on an ACE inhibitor (ACEi) or angiotensin receptor blocker (ARB) regardless of their urinary albumin-to-creatinine ratio (uACR). Therefore, a uACR of 10 mg/g (1.1 mg/mmol) would still warrant the initiation of an ACEi or ARB.

---

### J150
Question: How should an SGLT2 inhibitor be used in a patient with CKD who has polycystic kidney disease (ADPKD)?

Reference answer: ADPKD without HF: Excluded from UKKA 1A trial-based recommendation; evidence uncertainty in ADPKD. | ADPKD + symptomatic HF: HF indication applies separately.

Answer to grade: Insufficient evidence from the provided guidelines specifically addresses the use of SGLT2 inhibitors in patients with chronic kidney disease (CKD) due to polycystic kidney disease (ADPKD). However, SGLT2 inhibitors are generally recommended for patients with type 2 diabetes and CKD stages 3b-5 to reduce the risk of cardiovascular events and slow the progression of kidney disease, according to the ADA Standards of Care 2024 (Section 11). The UK Kidney Association 2023 SGLT2 inhibitor guideline also supports their use in CKD, but does not provide specific recommendations for ADPKD.
