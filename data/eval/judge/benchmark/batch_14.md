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

### J196
Question: A patient with CKD has eGFR 52 mL/min/1.73m2. Should they be started on an SGLT2 inhibitor?
The clinician later added: The patient has type 2 diabetes.

Reference answer: ADA 2025, NICE NG203, KDIGO 2024, and UKKA all support SGLT2i.

Answer to grade: [ADA 2025 11.5a] and [KDIGO 2024 R3.7.1] both grade the recommendation as A and recommend starting an SGLT2 inhibitor for a patient with type 2 diabetes and an eGFR of 52 mL/min/1.73m². If the patient's urinary albumin-to-creatinine ratio (uACR) is ≥25 mg/mmol, [UKKA 2023 use.people_with_type_2_dm.2] suggests initiating an SGLT2 inhibitor to modify cardiovascular risk and slow kidney function decline, but this is a 2B recommendation. If the uACR is <25 mg/mmol, [UKKA 2023 use.people_with_type_2_dm.1] recommends starting an SGLT2 inhibitor to reduce CKD progression and cardiovascular events, which is a 1A recommendation. The decision would depend on the uACR value, which is unknown for this patient.

---

### J197
Question: An adult with CKD G3b (eGFR 38) asks what daily dietary protein intake they should follow.

Reference answer: If metabolically unstable or frail: Both KDIGO (PP 3.3.1.3/3.3.1.5) and NICE avoid protein restriction. | If metabolically stable adult: Genuine disagreement remains at the 0.8 g/kg/day boundary (KDIGO suggests 0.8 g/kg/d; NICE advises against <0.6–0.8 g/kg/d). Preserve uncertainty and cite both.

Answer to grade: The recommended daily dietary protein intake for an adult with CKD G3b (eGFR 38) is 0.8 g/kg/day, as per the ADA 2025 guidelines [ADA 2025 11.8]. This recommendation is based on the fact that the patient is not on dialysis and has a moderate stage of CKD. The KDIGO 2024 guidelines also suggest maintaining a protein intake of 0.8 g/kg body weight/day [KDIGO 2024 R3.3.1.1]. However, if the patient is willing and able and at risk of kidney failure, a very low-protein diet (0.3-0.4 g/kg body weight/d) supplemented with essential amino acids or ketoacid analogs (up to 0.6 g/kg body weight/d) may be considered under close supervision [KDIGO 2024 PP3.3.1.2], but this is not the primary recommendation for this patient.

---

### J198
Question: At what threshold should a patient with CKD be referred to a nephrologist?

Reference answer: eGFR < 30: Refer under both ADA 2025 and KDIGO 2024. | eGFR >= 30 & 5-yr KFRE 3–5%: KDIGO 2024 (PP 2.2.1) triggers referral; ADA 2025 relies on progressive UACR/eGFR decline or diagnostic uncertainty.

Answer to grade: According to the American Diabetes Association guidelines [ADA 2025 11.9, ADA 2024 11.8], a patient with CKD should be referred to a nephrologist if they have an eGFR <30 mL/min/1.73 m². The National Guideline Clearinghouse for Kidney Disease (KDIGO) suggests using a 5-year kidney failure risk threshold of 3%–5% in addition to eGFR or urine ACR, and other clinical considerations [KDIGO 2024 PP2.2.1].

---

### J199
Question: A patient with T2D and CKD (eGFR 35, UACR 120 mg/g) is on max-tolerated ACEi. Should finerenone (nonsteroidal MRA) be started right now?

Reference answer: On SGLT2i + normal K+: Both ADA 2025 and NICE NG203 support finerenone. | Not on SGLT2i (and SGLT2i suitable) + normal K+: NICE NG203 requires adding SGLT2i first; ADA 2025/KDIGO allow ns-MRA directly.

Answer to grade: Insufficient evidence is provided to definitively recommend starting finerenone in this patient. The guidelines suggest finerenone for stages 3 and 4 CKD with type 2 diabetes, but the patient's eGFR of 35 mL/min/1.73 m² is below the threshold for these recommendations. Additionally, the patient is already on a maximum-tolerated ACEi, and the guidelines do not specify whether finerenone should be started in this scenario. The patient's UACR of 120 mg/g is within the range for which finerenone was studied, but the patient's eGFR is lower than the minimum threshold of 25 mL/min/1.73 m² for the trials. Therefore, more specific guidance is needed to determine if finerenone is appropriate for this patient.

---

### J200
Question: In ADA Standards of Care for a patient with T2D, CKD, eGFR 45, and UACR 80 mg/g, how strong is the recommendation for an SGLT2 inhibitor?

Reference answer: Current ADA 2025: ADA 2025 supersedes ADA 2024: Grade A recommendation for eGFR >=20.

Answer to grade: The passages do not provide a specific recommendation for SGLT2 inhibitors in patients with T2D, CKD, eGFR 45, and UACR 80 mg/g. The guidelines suggest that SGLT2 inhibitors are recommended for individuals with eGFR ≥20 mL/min/1.73 m² and urinary albumin ≥200 mg/g, but the patient's UACR of 80 mg/g does not meet this criterion. Additionally, the guidelines do not explicitly state the strength of the recommendation for this specific patient scenario.

---

### J201
Question: A patient with T2D and CKD has eGFR 40 and is on metformin + SGLT2i, but HbA1c remains above individualized target. What does KDIGO 2024 recommend next, and which drug class property should guide selection?

Reference answer: Add a long-acting GLP-1 RA (Rec 3.9.1, 1B), prioritizing agents with documented cardiovascular benefits (PP 3.9.1).

Answer to grade: According to KDIGO 2024, if a patient with T2D and CKD has an eGFR of 40 and is on metformin and SGLT2i with an HbA1c above the individualized target, the next step could be to consider adding a DPP-4 inhibitor or GLP-1 receptor agonist. The choice should be guided by the patient's cardiovascular risk profile and other comorbidities, as these drugs have different cardiovascular and renal benefits. However, KDIGO does not provide a specific recommendation for this exact scenario.

---

### J202
Question: A patient with CKD and T2D develops a 22% rise in serum creatinine 2 weeks after starting an ACE inhibitor. Should it be stopped?

Reference answer: No volume depletion & K+ < 6.0: Both ADA 2025 and NICE NG203 agree: continue RASi without dose reduction. | Volume depletion present: Address volume depletion / reconsider RASi.

Answer to grade: Based on the evidence, the ACE inhibitor should not be stopped. According to [NICE NG203 1.6.20] and [NICE NG203 1.6.19], since the patient's serum creatinine has risen by 22%, which is less than 30%, the dose should not be modified. Additionally, [ADA 2025 11.4d] supports continuing the ACE inhibitor for mild to moderate increases in serum creatinine up to 30%, provided there is no evidence of volume depletion. The patient does not meet the criteria for stopping the ACE inhibitor due to a more significant rise in creatinine, and there are no other guidelines suggesting discontinuation at this level of increase.

---

### J203
Question: When starting an ACEi or ARB in a patient with diabetes and CKD, how soon should serum creatinine and potassium be monitored?

Reference answer: ADA 2025: 7–14 days after initiation/dose change (supersedes ADA 2024). | NICE NG203: 1–2 weeks after starting/dose increase (p.37, 1.6.14). | KDIGO 2024: 2–4 weeks after initiation/dose increase (p.44, PP 3.6.2).

Answer to grade: The guidelines recommend monitoring creatinine-based eGFR using validated equations for all patients with CKD [KDIGO 2024 R1.2.4.1, NICE NG203 1.3.6]. For patients with diabetes and CKD, the NICE guidelines suggest obtaining a minimum of 3 GFR estimations over a period of not less than 90 days to identify the rate of CKD progression [NICE NG203 1.3.4]. Additionally, if there is a new finding of reduced GFR, the NICE guidelines recommend repeating the GFR within 2 weeks to exclude causes of acute deterioration [NICE NG203 1.3.4]. The ADA guidelines suggest monitoring serum potassium levels if the estimated GFR is ≥25 mL/min/1.73 m² and the patient has albuminuria [ADA 2025 11.5c], but this does not apply to the patient in this case as the eGFR is not specified to be ≥25 mL/min/1.73 m². If the patient has a new finding of reduced GFR, potassium levels should also be monitored [NICE NG203 1.3.4].

---

### J204
Question: A patient with CKD has eGFR 52 mL/min/1.73m2. Should they be started on an SGLT2 inhibitor?

Reference answer: T2D present: ADA 2025, NICE NG203, KDIGO 2024, and UKKA all support SGLT2i. | No diabetes & ACR < 22.6 mg/mmol: NICE NG203 (1.6.9) does NOT cover initiation here (and UKKA 1A requires ACR >=25 or symptomatic HF).

Answer to grade: The provided guidelines do not explicitly state whether SGLT2 inhibitors should be started in a patient with an eGFR of 52 mL/min/1.73m2 without albuminuria. The guidelines suggest that SGLT2 inhibitors are recommended for individuals with an eGFR ≥20 mL/min/1.73m2 and albuminuria ≥200 mg/g, but do not provide a clear recommendation for patients with an eGFR between 20-45 mL/min/1.73m2 and normal albuminuria. Additionally, the guidelines do not specify the absence of albuminuria as a contraindication for SGLT2 inhibitor use.

---

### J205
Question: At what threshold should a patient with CKD be referred to a nephrologist?
The clinician later added: If eGFR < 30, the patient should be referred to a nephrologist.

Reference answer: Refer under both ADA 2025 and KDIGO 2024.

Answer to grade: The threshold for referral to a nephrologist for a patient with CKD depends on the specific circumstances. According to the KDIGO 2024 guidelines, a 5-year kidney failure risk of 3%–5% can be used as a threshold for referral, in addition to eGFR or urine ACR criteria [KDIGO 2024 PP2.2.1]. NICE NG203 recommends referral for adults with a 5-year risk of needing renal replacement therapy greater than 5% [NICE NG203 1.5.5], or an ACR of 70 mg/mmol or more, unless known to be caused by diabetes and already appropriately treated. The ADA 2025 guidelines recommend referral for uncertainty about the etiology of kidney disease, difficult management issues, and rapidly progressing kidney disease [ADA 2025 11.10]. If the patient has a sustained decrease in eGFR of 15 ml/min/1.73 m² or more per year, they should also be referred [NICE NG203 1.5.5].

---

### J206
Question: Should an adult with CKD and an eGFR of 18 mL/min/1.73m2 be initiated on an SGLT2 inhibitor?

Reference answer: Already on SGLT2i & not on dialysis: UKKA (p.4) and KDIGO allow continuation until dialysis/transplant. | On dialysis or kidney transplant: SGLT2i excluded/stopped. | Treatment-naive, not on dialysis: UKKA (2B) suggests considering initiation <20; NICE/ADA/KDIGO require eGFR >=20 for initiation.

Answer to grade: Insufficient evidence is available from the provided guidelines to recommend the initiation of SGLT2 inhibitors in an adult with CKD and an eGFR of 18 mL/min/1.73m2. The UK Kidney Association 2023 SGLT2 inhibitor guideline does not provide specific recommendations for this eGFR range, and other guidelines do not address this particular eGFR value either.

---

### J207
Question: A patient with CKD has eGFR 35 and uACR 12 mg/mmol (~106 mg/g). Should an SGLT2 inhibitor be initiated?

Reference answer: T2D present: Strong Grade 1A recommendation across KDIGO, ADA, UKKA, and NICE. | No diabetes: NICE (1.6.9) and UKKA (1B) recommend SGLT2i; KDIGO (3.7.3) gives a weaker suggestion (2B).

Answer to grade: Insufficient evidence is provided to definitively recommend the initiation of an SGLT2 inhibitor for a patient with an eGFR of 35 and a uACR of 12 mg/mmol. The guidelines suggest SGLT2 inhibitors for eGFR ≥20 mL/min/1.73 m² with a uACR ≥200 mg/g, but do not explicitly address the scenario of a uACR of 12 mg/mmol. Additionally, the guidelines do not specify the exact eGFR threshold for initiating SGLT2 inhibitors in the absence of proteinuria.

---

### J208
Question: An adult with CKD (no diabetes) has hypertension and ACR 80 mg/mmol. Can primary care simply start an ACEi/ARB, or is nephrology referral required?
The clinician later added: The patient does not have diabetes.

Reference answer: Offer ARB/ACEi AND refer for nephrology assessment (NICE 1.6.8).

Answer to grade: Based on the evidence, the primary care provider can start an ACE inhibitor or ARB for the patient. [NICE NG203 1.6.4] and [KDIGO 2024 R3.6.1] both recommend starting an ACE inhibitor or ARB for adults with CKD who have hypertension and an ACR of more than 30 mg/mmol, which applies to this patient. However, [NICE NG203 1.6.8] recommends referring to nephrology for assessment if the ACR is 70 mg/mmol or more, which also applies to this patient. Therefore, while an ACE inhibitor or ARB can be started, a nephrology referral is also recommended depending on the patient's eGFR and other clinical factors.

---

### J209
Question: A patient with T2D and CKD has eGFR 40 and is on metformin + SGLT2i, but HbA1c remains above individualized target. What does KDIGO 2024 recommend next, and which drug class property should guide selection?
The clinician later added: The patient's urine albumin-to-creatinine ratio (ACR) is 3.2 mg/mmol. The patient is not planning prolonged or intermittent fasting. The patient is not taking an ACE inhibitor or ARB.

Reference answer: Add a long-acting GLP-1 RA (Rec 3.9.1, 1B), prioritizing agents with documented cardiovascular benefits (PP 3.9.1).

Answer to grade: Based on the KDIGO 2024 guidelines, the next step for the patient is to consider starting a GLP-1 receptor agonist (long-acting, if the individualized glycemic target is not achieved) [KDIGO 2024 R3.9.1]. This recommendation applies because the patient is an adult with T2D and CKD, is already on metformin and SGLT2i, and has an HbA1c above the individualized target. Additionally, the guidelines suggest starting an SGLT2 inhibitor (suggest (2B)) [KDIGO 2024 R3.7.3], but since the patient is already on one, this is not applicable. The patient's ACR of 3.2 mg/mmol is below the threshold for starting an ACE inhibitor or ARB [KDIGO 2024 R3.6.3], and there is no indication for finerenone [KDIGO 2024 R3.8.1] or finerenone with other medications [KDIGO 2024 PP3.8.2] given the current medication regimen.

---

### J210
Question: According to KDIGO 2024, what weekly duration of moderate-intensity physical activity is recommended for adults with CKD?

Reference answer: At least 150 minutes per week of moderate-intensity physical activity, compatible with cardiovascular and physical tolerance (1D).

Answer to grade: According to KDIGO 2024, adults with CKD are recommended to undertake moderate-intensity physical activity for a cumulative duration of at least 150 minutes per week, or to a level compatible with their cardiovascular and physical tolerance [KDIGO 2024 R3.2.2.1]. This recommendation applies to everyone with CKD and does not depend on any unknown facts. If the patient has a higher risk of falls, healthcare providers should provide advice on the intensity of physical activity and the type of exercises [KDIGO 2024 PP3.2.2.3], but this does not apply to this patient as fall risk is unknown.
