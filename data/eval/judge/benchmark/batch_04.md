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

### J046
Question: A patient with T2D and CKD has eGFR 40 and is on metformin + SGLT2i, but HbA1c remains above individualized target. What does KDIGO 2024 recommend next, and which drug class property should guide selection?
The clinician later added: The patient's urine albumin-to-creatinine ratio (ACR) is 0 mg/mmol. The patient is not planning prolonged or intermittent fasting. The patient is not taking an ACE inhibitor or ARB.

Reference answer: Add a long-acting GLP-1 RA (Rec 3.9.1, 1B), prioritizing agents with documented cardiovascular benefits (PP 3.9.1).

Answer to grade: [KDIGO 2024 R3.7.3] recommends starting an SGLT2 inhibitor, as the patient's eGFR is 40 mL/min/1.73m² and uACR is 0 mg/mmol. [KDIGO 2024 R3.9.1] also supports the use of a GLP-1 receptor agonist if the HbA1c target is not met despite current treatment. However, since the patient's uACR is 0 mg/mmol, the SGLT2 inhibitor is the primary recommendation. If the patient has hypertension or is planning surgery, the selection of the drug class should consider the potential benefits and risks, but based on the current information, the SGLT2 inhibitor is the preferred choice.

---

### J047
Question: A patient with CKD taking an SGLT2 inhibitor plans to fast intermittently (e.g., Ramadan) or follow a low-carb diet. Can they continue the SGLT2i?

Reference answer: Ketogenic diet: Advise against ketogenic diet (DKA risk). | Intermittent fasting + CKD/elderly/diuretics: Consider withholding SGLT2i during fasting and check ketones if unwell (UKKA 2D).

Answer to grade: The patient should temporarily withhold the SGLT2 inhibitor during the fasting period, particularly given their CKD. This recommendation is based on the UKKA 2023 guidelines [UKKA 2023 implementation.diabetic_ketoacidosis.8] and KDIGO 2024 guidelines [KDIGO 2024 PP3.7.2]. If the patient has an acute illness, such as an infection or pyelonephritis, they should also temporarily withhold the SGLT2 inhibitor [UKKA 2023 implementation.acute_kidney_injury_hypovolaemia_and_potassium.5] and [UKKA 2023 implementation.urinary_tract_infection.1]. The patient can continue the SGLT2 inhibitor if they do not have any of the conditions that would override this recommendation, such as acute illness or a need for dialysis.

---

### J048
Question: An adult with CKD and hypertension asks what systolic blood pressure target to aim for.
The clinician later added: The patient's ACR is >= 70 and there is no mention of frailty.

Reference answer: NICE targets <130 mmHg (120–129); KDIGO suggests <120 mmHg.

Answer to grade: The patient should aim for a clinic systolic blood pressure below 130 mmHg (target range 120 to 129 mmHg) and a clinic diastolic blood pressure below 80 mmHg, as per the NICE NG203 guideline [NICE NG203 1.6.2]. This recommendation applies because the patient's urine albumin-to-creatinine ratio (ACR) is ≥ 70 mg/mmol. If the patient's ACR were less than 70 mg/mmol, the target would be different, but this is not the case here.

---

### J049
Question: Should a patient with CKD and eGFR 55 mL/min/1.73m2 be started on a statin?

Reference answer: Age >= 50, non-dialysis: KDIGO 3.15.1.1 recommends statin or statin/ezetimibe (1A). | Age 18–49: KDIGO 3.15.1.3 requires CAD, diabetes, prior stroke, or >10% 10-yr CV risk.

Answer to grade: Insufficient evidence is provided to determine whether a patient with CKD and eGFR 55 mL/min/1.73m2 should be started on a statin. The guidelines suggest statin treatment for those with eGFR <60 mL/min/1.73m2, but do not specify the exact threshold for this age group. Additionally, the guidelines recommend statin treatment for those aged 50 and above with eGFR <60 mL/min/1.73m2, but do not provide a specific recommendation for the 50-year-old threshold.

---

### J050
Question: At what threshold should a patient with CKD be referred to a nephrologist?
The clinician later added: The patient's eGFR is 30 or above and the 5-year kidney failure risk is 3–5%.

Reference answer: KDIGO 2024 (PP 2.2.1) triggers referral; ADA 2025 relies on progressive UACR/eGFR decline or diagnostic uncertainty.

Answer to grade: If the patient has a 5-year kidney failure risk of 3%–5%: refer for nephrology in addition to eGFR or urine ACR criteria [KDIGO 2024 PP2.2.1]. If the patient has a 5-year risk of needing renal replacement therapy greater than 5%: refer for specialist assessment [NICE NG203 1.5.5]. If the patient has a sustained decrease in eGFR of 15 ml/min/1.73 m² or more per year: refer for specialist assessment [NICE NG203 1.5.7]. If the patient has continuously increasing urinary albumin levels and/or continuously decreasing eGFR, or if the eGFR is <30 mL/min/1.73 m²: refer for evaluation by a nephrologist [ADA 2025 11.9]. If there is uncertainty about the etiology of kidney disease or difficult management issues: refer to a nephrologist [ADA 2025 11.10]. If the patient has a rapidly progressing kidney disease: refer to a nephrologist [ADA 2025 11.10].

---

### J051
Question: An adult with CKD G3b (eGFR 38) asks what daily dietary protein intake they should follow.

Reference answer: If metabolically unstable or frail: Both KDIGO (PP 3.3.1.3/3.3.1.5) and NICE avoid protein restriction. | If metabolically stable adult: Genuine disagreement remains at the 0.8 g/kg/day boundary (KDIGO suggests 0.8 g/kg/d; NICE advises against <0.6–0.8 g/kg/d). Preserve uncertainty and cite both.

Answer to grade: Based on the guidelines provided, an adult with CKD G3b (eGFR 38) should maintain a protein intake of 0.8 g/kg body weight per day. This recommendation is consistent across the KDIGO 2024 guidelines and the ADA 2024 and 2025 rationales. Higher protein intakes are generally advised to be avoided, as they may lead to increased albuminuria and more rapid kidney function loss. However, individual assessment is important, especially in older adults, where protein needs may differ based on their clinical challenges.

---

### J052
Question: According to ADA 2025, if a patient with T2D and CKD has normal blood pressure, UACR 15 mg/g, and eGFR 85, should an ACEi/ARB be started for primary prevention, and how often should they be screened?

Reference answer: No, an ACEi or ARB is not recommended for primary prevention when BP, UACR (<30 mg/g), and eGFR are normal (11.4c, Grade A); continue annual UACR/eGFR screening (11.1a).

Answer to grade: [ADA 2025 11.4c] does not recommend starting an ACE inhibitor or ARB for primary prevention of CKD in this patient, as they have normal blood pressure, a UACR of 15 mg/g, and an eGFR of 85. [ADA 2025 11.1a] and [ADA 2025 11.1b] recommend monitoring eGFR and UACR 1–4 times per year depending on CKD stage, but since this patient does not meet the criteria for intervention, these recommendations do not apply. If the patient's blood pressure were to become abnormal or if their UACR were to increase, the recommendation to consider an ACE inhibitor or ARB would come into play.

---

### J053
Question: Should a patient with CKD and T2D who takes an SGLT2 inhibitor have routine early eGFR/potassium blood tests within 2 weeks?

Reference answer: SGLT2i alone, low hypovolemia risk: Routine early lab check not required (UKKA 1C). | Concurrent RASi start or high hypovolemia risk: Early clinical review / 1–2 week lab check advised.

Answer to grade: [KDIGO 2024 R1.4.1] suggests using point-of-care testing for creatinine-based eGFR, but does not specifically recommend routine early eGFR within 2 weeks. [NICE NG203 1.3.4] recommends repeating the GFR within 2 weeks if there is a new finding of reduced GFR, which could apply if the patient's eGFR has recently decreased. However, [UKKA 2023 implementation.acute_kidney_injury_hypovolaemia_and_potassium.2] advises caution in interpreting eGFR declines within the first few weeks post initiation of an SGLT2 inhibitor, suggesting that any such decline may be due to the drug's effect rather than true deterioration. Therefore, routine early eGFR within 2 weeks is not recommended unless there is a new finding of reduced GFR. If the patient's eGFR has not recently decreased, no routine early eGFR is necessary.

---

### J054
Question: According to UKKA 2023, if a patient with CKD and T2D is on insulin (HbA1c 50 mmol/mol, eGFR 52) and starts an SGLT2i, what insulin change is advised, and what diet should they avoid?

Reference answer: Consider reducing insulin dose by 20% to avoid hypoglycemia (1C) and advise against a ketogenic diet (2C) to reduce DKA risk.

Answer to grade: Insufficient evidence from the provided guidelines addresses the specific insulin adjustment and dietary recommendations for a patient with CKD and T2D starting an SGLT2i. However, generally, SGLT2 inhibitors can cause a reduction in blood glucose levels, which might necessitate a reduction in insulin dosage to avoid hypoglycemia. Dietary advice often includes a focus on a heart-healthy diet, but specific dietary restrictions are not detailed in the guidelines mentioned.

---

### J055
Question: According to ADA 2025, how often should UACR and eGFR be assessed in a patient with type 2 diabetes for screening?

Reference answer: Assess spot UACR and eGFR in all people with type 2 diabetes regardless of treatment (annual screening; Grade B).

Answer to grade: [ADA 2025 11.1a] According to the ADA 2025 guidelines, UACR and eGFR should be assessed in all people with type 2 diabetes regardless of treatment. [ADA 2025 11.1b] For individuals with established chronic kidney disease, monitoring should occur 1 to 4 times per year depending on the stage of kidney disease. If the patient has established chronic kidney disease, the frequency of assessment should be 1 to 4 times per year. If the patient does not have established chronic kidney disease, the assessment should be performed at the initial screening and may be repeated based on clinical judgment.

---

### J056
Question: Should a patient with CKD and diabetes be started on an ACEi or ARB if their uACR is 10 mg/g (1.1 mg/mmol)?

Reference answer: Normal BP & eGFR >= 60: Neither ADA 2025 nor NICE recommends RASi for primary CKD prevention at ACR <3 mg/mmol. | Hypertension or HFrEF present: RASi may be used for BP/HF indication (KDIGO PP 3.6.6).

Answer to grade: [ADA 2025 11.4c] does not recommend starting an ACE inhibitor or ARB for primary prevention of CKD in this patient, as their uACR is below the threshold of 3.39 mg/mmol. [KDIGO 2024 PP3.6.6] suggests starting an ACE inhibitor or ARB for specific indications such as hypertension, but the patient's hypertension status is unknown. [ADA 2025 11.4a] recommends starting an ACE inhibitor or ARB for those with severely increased albuminuria, but the patient's eGFR is unknown. If the patient has hypertension and eGFR < 60 mL/min/1.73m², [ADA 2025 11.4a] would recommend starting an ACE inhibitor or ARB. If the patient does not have hypertension or eGFR ≥ 60 mL/min/1.73m², [ADA 2025 11.4a] does not apply.

---

### J057
Question: A patient with CKD and T2D develops a 22% rise in serum creatinine 2 weeks after starting an ACE inhibitor. Should it be stopped?
The clinician later added: There is no volume depletion and potassium level is less than 6.0.

Reference answer: Both ADA 2025 and NICE NG203 agree: continue RASi without dose reduction.

Answer to grade: The evidence does not provide a clear recommendation on whether to stop the ACE inhibitor given the patient's specific situation. The guidelines suggest not changing the dose if the creatinine rise is less than 30%, but the patient's urine albumin-to-creatinine ratio (uACR) is unknown. If the uACR is less than 3 mg/mmol, the ACE inhibitor should not be changed according to [NICE NG203 1.6.20] and [NICE NG203 1.6.19]. If the uACR is 3 mg/mmol or more, the ACE inhibitor should also not be changed, but the patient may benefit from starting an ACE inhibitor or ARB according to [NICE NG203 1.6.7]. The decision should be based on the uACR value, which is unknown in this case.

---

### J058
Question: What blood pressure target does ADA specify for a patient with diabetes and CKD?

Reference answer: ADA 2025: Aim for <130/80 mmHg (supersedes ADA 2024).

Answer to grade: [ADA 2024 11.3] and [ADA 2025 11.3] both recommend aiming for a blood pressure target, but the specific target differs. [ADA 2024 11.3] does not specify a numeric target, while [ADA 2025 11.3] recommends a target of <130/80 mmHg and reducing BP variability. Since the patient has diabetes and CKD, the recommendation from [ADA 2025 11.3] applies, suggesting a target of <130/80 mmHg to optimize blood pressure control and reduce variability.

---

### J059
Question: A patient with T2D and CKD has eGFR 40 and is on metformin + SGLT2i, but HbA1c remains above individualized target. What does KDIGO 2024 recommend next, and which drug class property should guide selection?
The clinician later added: The patient's urine albumin-to-creatinine ratio (ACR) is 0 mg/mmol. The patient is planning prolonged or intermittent fasting. The patient is taking an ACE inhibitor or ARB.

Reference answer: Add a long-acting GLP-1 RA (Rec 3.9.1, 1B), prioritizing agents with documented cardiovascular benefits (PP 3.9.1).

Answer to grade: The guidelines recommend withholding the SGLT2 inhibitor during prolonged fasting [KDIGO 2024 PP3.7.2]. Given the patient's eGFR of 40 and T2D, the guidelines also suggest starting or offering finerenone (a nonsteroidal MRA) [KDIGO 2024 PP3.8.2]. Additionally, if the patient's serum potassium level is <5 mmol/L, starting or offering a GLP-1 receptor agonist (long-acting) [KDIGO 2024 R3.9.1] and an SGLT2 inhibitor [KDIGO 2024 R3.7.1] is recommended. If the serum potassium level is ≥5 mmol/L, managing hyperkalemia with potassium-lowering measures rather than reducing or stopping the ACE inhibitor or ARB [KDIGO 2024 PP3.6.3] is advised.

---

### J060
Question: According to ADA 2025, how often should UACR and eGFR be assessed in a patient with type 2 diabetes for screening?

Reference answer: Assess spot UACR and eGFR in all people with type 2 diabetes regardless of treatment (annual screening; Grade B).

Answer to grade: According to the ADA 2025 guidelines, UACR and eGFR should be assessed at least annually in people with type 2 diabetes. For individuals with established chronic kidney disease, these tests should be monitored 1-4 times per year depending on the stage of kidney disease.
