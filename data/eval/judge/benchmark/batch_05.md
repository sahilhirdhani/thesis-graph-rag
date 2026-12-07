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

### J061
Question: A patient with T2D and CKD has eGFR 40 and is on metformin + SGLT2i, but HbA1c remains above individualized target. What does KDIGO 2024 recommend next, and which drug class property should guide selection?
The clinician later added: The patient's urine albumin-to-creatinine ratio (ACR) is 23.8 mg/mmol. The patient is planning prolonged or intermittent fasting. The patient is taking an ACE inhibitor or ARB.

Reference answer: Add a long-acting GLP-1 RA (Rec 3.9.1, 1B), prioritizing agents with documented cardiovascular benefits (PP 3.9.1).

Answer to grade: Based on the evidence, the KDIGO 2024 guideline recommends withholding the SGLT2 inhibitor during prolonged fasting [KDIGO 2024 PP3.7.2]. Additionally, the guideline suggests starting or offering finerenone (a nonsteroidal MRA) in combination with an ACE inhibitor or ARB [KDIGO 2024 PP3.8.2]. If the patient's serum potassium level is <5.0 mmol/L, the clinician should aim for an ACE inhibitor or ARB at the highest approved dose that is tolerated [KDIGO 2024 PP3.6.1]. If the serum potassium level is ≥5.0 mmol/L, the clinician should manage hyperkalemia with potassium-lowering measures rather than reducing or stopping the RASi [KDIGO 2024 PP3.6.3]. A GLP-1 receptor agonist may also be started or offered if the individualized glycemic target is not achieved [KDIGO 2024 R3.9.1].

---

### J062
Question: A patient with CKD has a serum potassium of 5.2 mmol/L. Should an ACE inhibitor or ARB be started?
The clinician later added: A reversible cause is present.

Reference answer: Both NICE (1.6.16) and KDIGO advise treating hyperkalemia factors and rechecking K+.

Answer to grade: Given the patient's serum potassium of 5.2 mmol/L and the presence of a reversible cause, the recommendation from NICE NG203 [1.6.15] is to avoid starting an ACE inhibitor or ARB. This applies because the pretreatment potassium level is greater than 5.0 mmol/L. If the patient's urine albumin-to-creatinine ratio (uACR) is less than 3 mg/mmol, the recommendation remains to avoid starting an ACE inhibitor or ARB. If the uACR is 30–70 mg/mmol, monitoring eGFR and ACR is recommended, but starting an ACE inhibitor or ARB is not routinely advised. If the uACR is ≥70 mg/mmol, referral to nephrology and starting an ACE inhibitor or ARB may be considered, but this is not applicable in the current case due to the reversible cause and the patient's potassium level.

---

### J063
Question: When starting an ACEi or ARB in a patient with diabetes and CKD, how soon should serum creatinine and potassium be monitored?
The clinician later added: For this patient: NICE NG203.

Reference answer: 1–2 weeks after starting/dose increase (p.37, 1.6.14).

Answer to grade: According to NICE NG203, when starting an ACEi or ARB in a patient with diabetes and CKD, the clinician should monitor serum creatinine and potassium levels 1–2 weeks after starting the medication and after each dose increase [NICE NG203 1.6.14]. Additionally, the clinician should monitor the eGFR to assess CKD progression, using a minimum of 3 GFR estimations over a period of not less than 90 days [NICE NG203 1.3.4]. If there is a decrease in eGFR or an increase in serum creatinine by less than 25% or 30% of baseline, respectively, the clinician should repeat the test in 1 to 2 weeks [NICE NG203 1.6.20]. The patient's eGFR decline and creatinine rise should be monitored to tailor the frequency of these tests [NICE NG203 1.3.2].

---

### J064
Question: A patient with T2D and CKD has eGFR 40 and is on metformin + SGLT2i, but HbA1c remains above individualized target. What does KDIGO 2024 recommend next, and which drug class property should guide selection?
The clinician later added: The patient's urine albumin-to-creatinine ratio (ACR) is 0 mg/mmol. The patient is planning prolonged or intermittent fasting. The patient is taking an ACE inhibitor or ARB.

Reference answer: Add a long-acting GLP-1 RA (Rec 3.9.1, 1B), prioritizing agents with documented cardiovascular benefits (PP 3.9.1).

Answer to grade: The guidelines recommend withholding the SGLT2 inhibitor during prolonged fasting [KDIGO 2024 PP3.7.2]. Given the patient's eGFR of 40 and T2D, the guidelines also suggest starting or offering finerenone (a nonsteroidal MRA) [KDIGO 2024 PP3.8.2]. Additionally, if the patient's serum potassium level is <5 mmol/L, starting or offering a GLP-1 receptor agonist (long-acting) [KDIGO 2024 R3.9.1] and an SGLT2 inhibitor [KDIGO 2024 R3.7.1] is recommended. If the serum potassium level is ≥5 mmol/L, managing hyperkalemia with potassium-lowering measures rather than reducing or stopping the ACE inhibitor or ARB [KDIGO 2024 PP3.6.3] is advised.

---

### J065
Question: At what threshold should a patient with CKD be referred to a nephrologist?
The clinician later added: If eGFR < 30, the patient should be referred to a nephrologist.

Reference answer: Refer under both ADA 2025 and KDIGO 2024.

Answer to grade: The threshold for referral to a nephrologist for a patient with CKD depends on the specific circumstances. According to the KDIGO 2024 guidelines, a 5-year kidney failure risk of 3%–5% can be used as a threshold for referral, in addition to eGFR or urine ACR criteria [KDIGO 2024 PP2.2.1]. NICE NG203 recommends referral for adults with a 5-year risk of needing renal replacement therapy greater than 5% [NICE NG203 1.5.5], or an ACR of 70 mg/mmol or more, unless known to be caused by diabetes and already appropriately treated. The ADA 2025 guidelines recommend referral for uncertainty about the etiology of kidney disease, difficult management issues, and rapidly progressing kidney disease [ADA 2025 11.10]. If the patient has a sustained decrease in eGFR of 15 ml/min/1.73 m² or more per year, they should also be referred [NICE NG203 1.5.5].

---

### J066
Question: When starting an ACEi or ARB in a patient with diabetes and CKD, how soon should serum creatinine and potassium be monitored?
The clinician later added: For this patient: KDIGO 2024.

Reference answer: 2–4 weeks after initiation/dose increase (p.44, PP 3.6.2).

Answer to grade: [KDIGO 2024 PP3.6.2] recommends monitoring blood pressure, serum creatinine, and serum potassium within 2-4 weeks of initiating or increasing the dose of an ACE inhibitor or ARB. Since the patient has diabetes and CKD, this guideline applies. If the patient's eGFR has fallen by 25% from baseline, this is within the expected variability, so no further action is required according to [KDIGO 2024 PP2.1.4]. The patient is not taking finerenone, so [KDIGO 2024 PP3.8.3] does not apply. If the patient is receiving medications with narrow therapeutic windows, potential adverse effects, or nephrotoxicity, [KDIGO 2024 PP4.1.2] suggests monitoring eGFR, electrolytes, and therapeutic medication levels, but this is not specified for the patient.

---

### J067
Question: A patient with T2D and CKD starts an SGLT2 inhibitor while taking gliclazide (sulfonylurea), with HbA1c 52 mmol/mol and eGFR 55. According to UKKA 2023, what medication adjustment is needed, and does renal function need early re-checking?

Reference answer: Consider reducing the gliclazide dose by 50% (since HbA1c <58 and eGFR >45) to prevent hypoglycemia, and routine early eGFR/K+ reassessment is not required.

Answer to grade: According to the UKKA 2023 guidelines, the dose of gliclazide should be reduced by 50% when starting an SGLT2 inhibitor, as the patient meets the criteria of having an HbA1c < 58.0 mmol/mol and an eGFR > 45.0 mL/min/1.73m². Renal function should be re-checked early to monitor for any changes, as the guidelines recommend considering dose adjustments based on ongoing kidney function.

---

### J068
Question: A patient with T2D and CKD (eGFR 35, UACR 450 mg/g) is already on max-tolerated RASi and an SGLT2i. According to KDIGO 2024, can a nonsteroidal MRA be added, and what lab check is required before and after?
The clinician later added: The patient's serum potassium is 3.8 mmol/L.

Reference answer: Yes (eGFR >25, UACR >30, T2D, on max RASi); it may be added to RASi + SGLT2i (PP 3.8.2), provided serum potassium is consistently normal at baseline and monitored regularly afterward (PP 3.8.3).

Answer to grade: According to KDIGO 2024, a nonsteroidal MRA such as finerenone can be added to the patient's regimen, as they are already on a RASi and an SGLT2i, and their eGFR and UACR meet the criteria [KDIGO 2024 PP3.8.2]. However, the patient's serum potassium level is 3.8 mmol/L, which is within the acceptable range for starting a nonsteroidal MRA [KDIGO 2024 R3.8.1]. It is recommended to monitor serum potassium regularly after initiation of the nonsteroidal MRA [KDIGO 2024 PP4.1.2].

---

### J069
Question: A patient with CKD has a serum potassium of 5.2 mmol/L. Should an ACE inhibitor or ARB be started?
The clinician later added: The patient's serum potassium is 5.2 mmol/L.

Reference answer: NICE (1.6.15) advises against routine initiation if >5.0; KDIGO favors K+-lowering measures to enable RASi.

Answer to grade: Given the patient's serum potassium of 5.2 mmol/L, the recommendation from NICE NG203 [1.6.15] is to avoid starting an ACE inhibitor or ARB. This applies because the patient's pretreatment potassium level is greater than 5.0 mmol/L. Depending on the patient's urine albumin-to-creatinine ratio (uACR), the recommendation could change: if uACR < 3 mg/mmol, do not use an ACE inhibitor or ARB; if uACR 3–30 mg/mmol, do not use an ACE inhibitor or ARB; if uACR 30–70 mg/mmol, monitor eGFR and ACR; if uACR ≥ 70 mg/mmol, refer for nephrology assessment and consider starting an ACE inhibitor or ARB. The patient's uACR is not known, so the exact recommendation cannot be determined.

---

### J070
Question: An adult with CKD G3b (eGFR 38) asks what daily dietary protein intake they should follow.
The clinician later added: The patient is a metabolically stable adult.

Reference answer: Genuine disagreement remains at the 0.8 g/kg/day boundary (KDIGO suggests 0.8 g/kg/d; NICE advises against <0.6–0.8 g/kg/d). Preserve uncertainty and cite both.

Answer to grade: According to the KDIGO 2024 guidelines, the patient should aim for a protein intake of 0.8 g/kg body weight per day. [KDIGO 2024 R3.3.1.1] This recommendation applies to adults with CKD G3a, G3b, G4, or G5. The patient should avoid high protein intake (>1.3 g/kg/day) to prevent potential progression of CKD. [KDIGO 2024 PP3.3.1.1] If the patient is willing and able and at risk of kidney failure, a very low-protein diet (0.3-0.4 g/kg body weight/d) supplemented with essential amino acids or ketoacid analogs (up to 0.6 g/kg body weight/d) may be considered under close supervision. [KDIGO 2024 PP3.3.1.2]

---

### J071
Question: Should a patient with CKD and diabetes be started on an ACEi or ARB if their uACR is 10 mg/g (1.1 mg/mmol)?
The clinician later added: Hypertension or HFrEF is present.

Reference answer: RASi may be used for BP/HF indication (KDIGO PP 3.6.6).

Answer to grade: Given the patient's hypertension and diabetes, both the KDIGO 2024 and ADA 2025 guidelines recommend starting an ACE inhibitor or ARB. The KDIGO guideline suggests considering these medications for specific indications such as hypertension, while the ADA guideline strongly recommends them for those with moderately increased albuminuria (UACR 30–299 mg/g creatinine) and diabetes. Since the patient's UACR is 10 mg/g (1.1 mg/mmol), which is below the threshold for the ADA guideline, the recommendation from the KDIGO guideline applies. Therefore, an ACE inhibitor or ARB should be started if the patient has hypertension and diabetes.

---

### J072
Question: According to ADA 2025, if a patient with T2D and CKD has normal blood pressure, UACR 15 mg/g, and eGFR 85, should an ACEi/ARB be started for primary prevention, and how often should they be screened?

Reference answer: No, an ACEi or ARB is not recommended for primary prevention when BP, UACR (<30 mg/g), and eGFR are normal (11.4c, Grade A); continue annual UACR/eGFR screening (11.1a).

Answer to grade: [ADA 2025 11.4c] does not recommend starting an ACE inhibitor or ARB for primary prevention of CKD in this patient with T2D, normal blood pressure, UACR 15 mg/g, and eGFR 85. [ADA 2025 11.1b] recommends monitoring eGFR and UACR 1–4 times per year depending on CKD stage, but since the patient's eGFR is 85, this may be less frequent. If the patient's UACR were higher or eGFR lower, the monitoring frequency might be more intensive.

---

### J073
Question: A patient with T2D and CKD has eGFR 40 and is on metformin + SGLT2i, but HbA1c remains above individualized target. What does KDIGO 2024 recommend next, and which drug class property should guide selection?
The clinician later added: The patient's urine albumin-to-creatinine ratio (ACR) is 0 mg/mmol. The patient is not planning prolonged or intermittent fasting. The patient is taking an ACE inhibitor or ARB.

Reference answer: Add a long-acting GLP-1 RA (Rec 3.9.1, 1B), prioritizing agents with documented cardiovascular benefits (PP 3.9.1).

Answer to grade: Given the patient's eGFR of 40 mL/min/1.73m², T2D, and HbA1c above the individualized target, the KDIGO 2024 guideline recommends starting or offering a GLP-1 receptor agonist (long-acting, if the individualized glycemic target is not achieved) [KDIGO 2024 R3.9.1]. Additionally, the guideline suggests starting or offering an SGLT2 inhibitor [KDIGO 2024 R3.7.3, KDIGO 2024 R3.7.1]. The property that should guide selection is the patient's albumin-to-creatinine ratio (ACR), which is 0 mg/mmol, and the absence of symptomatic hypotension or hyperkalemia. If the patient's serum potassium is <4.8 mmol/L or 4.8–5 mmol/L, the next step would be to aim for an ACE inhibitor or ARB at the highest approved dose that is tolerated [KDIGO 2024 PP3.6.1]. If the serum potassium is ≥5 mmol/L, the recommendation would be to manage hyperkalemia with potassium-lowering measures rather than reducing or stopping the ACE inhibitor or ARB [KDIGO 2024 PP3.6.3].

---

### J074
Question: According to NICE NG203, at what haemoglobin threshold should anaemia investigation and management be considered in adults with CKD?

Reference answer: Consider investigating and managing anaemia if Hb falls to 110 g/litre or less (or 105 g/litre or less if younger than 2 years).

Answer to grade: [NICE NG203 1.7.1, p.39] According to NICE NG203, anaemia investigation and management should be considered in adults with CKD if their haemoglobin (Hb) level falls to 110 g/litre or less, or if they develop symptoms attributable to anaemia. If the patient's Hb level is 110 g/litre or less, or if they are experiencing symptoms of anaemia, anaemia investigation and management should be considered. If the patient's Hb level is above 110 g/litre and they are not experiencing symptoms of anaemia, no specific threshold for anaemia investigation and management is provided in the guideline.

---

### J075
Question: A sexually active woman of childbearing potential with diabetes, hypertension, and CKD is being prescribed an ACE inhibitor. Is this appropriate?
The clinician later added: She is not pregnant and is using reliable contraception.

Reference answer: ACEi/ARB appropriate per ADA 11.4a & NICE 1.6.4.

Answer to grade: Insufficient evidence to definitively determine the appropriateness of prescribing an ACE inhibitor in this case, as key information such as the patient's serum creatinine rise from baseline and serum potassium level is unknown. However, based on the available guidelines, if the patient's serum creatinine has not risen by more than 30% from baseline and her serum potassium is less than 5 mmol/L, the guidelines recommend aiming for an ACE inhibitor or ARB at the highest tolerated dose [KDIGO 2024 PP3.6.1]. If the serum creatinine has risen by more than 30% or the serum potassium is 5-6 mmol/L, the guidelines suggest continuing the ACE inhibitor or ARB while managing hyperkalemia with potassium-lowering measures [KDIGO 2024 PP3.6.3]. If the serum potassium is greater than 6 mmol/L, the guidelines recommend stopping the ACE inhibitor or ARB after other hyperkalemia-promoting medicines have been stopped [NICE NG203 1.6.18].
