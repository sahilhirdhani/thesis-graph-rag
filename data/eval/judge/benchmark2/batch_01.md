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
Question: A patient with CKD has an eGFR 25% lower than on the previous test. Does this need evaluation, according to KDIGO 2024?

Reference answer: No new haemodynamically active therapy: Yes: a change of more than 20% exceeds expected variability and warrants evaluation (PP2.1.3). | Recently started RASi or SGLT2i: A 25% fall is within the expected range after starting such therapy (evaluation is warranted above 30%, PP2.1.4), so it does not by itself warrant evaluation.

Answer to grade: [KDIGO 2024 PP2.1.1] recommends monitoring eGFR and albuminuria at least annually in people with CKD. Since the patient's eGFR has decreased by 25%, this warrants evaluation according to the guideline. The change in eGFR, though not exceeding 20%, is still significant and should be assessed to determine the cause and potential interventions. If the patient is already taking a statin, the recommendation for statin treatment in adults aged ≥50 years with eGFR ≥60 ml/min per 1.73 m² does not apply to this patient due to the CKD stage and eGFR decline.

---

### J002
Question: An adult with CKD has persistent invisible haematuria. What follow-up does NICE NG203 recommend?

Reference answer: No proteinuria: Investigate for urinary tract malignancy if in an appropriate age group, and follow up annually with repeat haematuria, ACR, GFR and BP testing while the haematuria persists (1.1.18–1.1.19). | With proteinuria: Investigate for urinary tract malignancy in appropriate age groups (1.1.18); the annual haematuria-only follow-up pathway does not apply.

Answer to grade: According to NICE NG203 (2023, recommendation 1.1.11), adults with CKD who have persistent invisible haematuria should be referred to a urologist for further investigation to rule out serious conditions such as bladder cancer or kidney cancer.

---

### J003
Question: A 12-year-old with CKD and no diabetes. Should an ACE inhibitor or ARB be started, and does the child need specialist referral?
The clinician later added: The ACR is >= 70 mg/mmol.

Reference answer: Offer an ARB or ACE inhibitor titrated to the highest tolerated dose (NICE 1.6.6) and refer for specialist assessment (NICE 1.5.6).

Answer to grade: An ACE inhibitor or ARB should be started [NICE NG203 1.6.6]. If the child has an eGFR < 15 mL/min/1.73m², referral to nephrology is also recommended [ADA 2025 11.9]. If the eGFR is 15–30 mL/min/1.73m², referral to nephrology is advised [ADA 2025 11.9], and an ACE inhibitor or ARB should be started [KDIGO 2024 R3.6.1] or titrated to the highest licensed dose tolerated [NICE NG203 1.6.6]. If the eGFR is ≥ 30 mL/min/1.73m², an ACE inhibitor or ARB should be started [KDIGO 2024 R3.6.1] or titrated to the highest licensed dose tolerated [NICE NG203 1.6.6]. The child should be referred for specialist assessment [NICE NG203 1.5.6] if the ACR is confirmed on a repeat early morning urine sample, or if there are other clinical concerns.

---

### J004
Question: A patient with type 2 diabetes and CKD is about to start an SGLT2 inhibitor. Can it be started routinely, according to UKKA 2023?

Reference answer: Increased DKA risk: Initiate only with caution after discussion with the diabetes team (DKA.2), plus DKA advice and sick-day guidance. | No increased DKA risk: It can be started, with advice on DKA symptoms and temporary withholding (DKA.5) and sick-day guidance (DKA.6).

Answer to grade: The UKKA 2023 guidelines specifically mention the use of SGLT2 inhibitors in people with type 2 diabetes and CKD, but do not provide a blanket recommendation for routine use. Instead, they suggest initiating SGLT2 inhibition based on specific clinical scenarios, such as an eGFR of 20-45 mL/min/1.73 m² or a urinary albumin-to-creatinine ratio of ≥25 mg/mmol. The ADA 2024 guidelines support the use of SGLT2 inhibitors for reducing CKD progression and cardiovascular events in individuals with an eGFR ≥20 mL/min/1.73 m², but do not specify routine use without additional criteria. Therefore, the UKKA 2023 guidelines do not provide a clear recommendation for routine use of SGLT2 inhibitors in this context.

---

### J005
Question: A 45-year-old with CKD has haemoglobin 105 g/L and an eGFR of 70 ml/min/1.73 m². Should anaemia of CKD be assumed, and should erythropoietin levels be measured, according to NICE NG203?
The clinician later added: I don't know; no further information is available.

Reference answer: No. With eGFR above 60 the anaemia is unlikely to be caused by CKD, so investigate other causes. Do not routinely measure erythropoietin levels for diagnosing or managing anaemia of CKD.

Answer to grade: Insufficient evidence to determine whether anaemia of CKD should be assumed or whether erythropoietin levels should be measured, as the patient's haemoglobin level and the need for ESA therapy are not specified. However, according to NICE NG203, iron status tests should be monitored every 1 to 3 months using serum ferritin to prevent iron overload, unless the patient is on haemodialysis, in which case % HRC or CHr should be used instead.

---

### J006
Question: A patient with CKD has an eGFR 25% lower than on the previous test. Does this need evaluation, according to KDIGO 2024?
The clinician later added: The patient has recently started RASi or SGLT2i.

Reference answer: A 25% fall is within the expected range after starting such therapy (evaluation is warranted above 30%, PP2.1.4), so it does not by itself warrant evaluation.

Answer to grade: [KDIGO 2024 PP2.1.1] recommends monitoring eGFR and albuminuria at least annually in people with CKD. Since the patient's eGFR has decreased by 25%, this warrants evaluation according to the guideline. The change in eGFR, though not exceeding the 20% threshold mentioned in [KDIGO 2024 PP2.1.3], still indicates a clinically relevant worsening that should be assessed. The guideline does not specify a precise threshold for evaluation, but any decrease in eGFR should be evaluated to understand the underlying cause and adjust management accordingly.

---

### J007
Question: Does KDIGO 2024 support PCSK-9 inhibitors in people with CKD?

Reference answer: Yes: consider prescribing PCSK-9 inhibitors to people with CKD who have an indication for their use (practice point).

Answer to grade: The evidence provided does not directly address the use of PCSK-9 inhibitors in people with CKD. The guideline text suggests considering PCSK-9 inhibitors for people with CKD who have an indication for their use, but it does not specify the exact conditions or provide a recommendation based on the patient's specific eGFR or other CKD stage. Therefore, the guideline does not support a specific recommendation for PCSK-9 inhibitors in this patient without additional information.

---

### J008
Question: A 45-year-old with CKD has haemoglobin 105 g/L and an eGFR of 70 ml/min/1.73 m². Should anaemia of CKD be assumed, and should erythropoietin levels be measured, according to NICE NG203?

Reference answer: No. With eGFR above 60 the anaemia is unlikely to be caused by CKD, so investigate other causes. Do not routinely measure erythropoietin levels for diagnosing or managing anaemia of CKD.

Answer to grade: According to NICE NG203 (2023), anaemia of chronic kidney disease (CKD) should be assumed in adults with an eGFR of 15-59 ml/min/1.73 m², which includes an eGFR of 70 ml/min/1.73 m². However, the guideline does not specifically state that erythropoietin levels should be measured in this scenario. Therefore, while anaemia of CKD should be assumed, the recommendation for measuring erythropoietin levels is not explicitly provided.

---

### J009
Question: Is a creatinine-based eGFR adequate for dosing a renally cleared drug in a patient with CKD G3a?
The clinician later added: The eGFRcr is unreliable.

Reference answer: Use an equation combining creatinine and cystatin C, or measured GFR (PP4.2.3).

Answer to grade: [KDIGO 2024 PP4.2.2] and [KDIGO 2024 R1.2.4.1] both recommend using creatinine-based eGFR for drug dosing in most people and clinical settings. [KDIGO 2024 PP1.2.2.1] also supports using SCr and an estimating equation for initial assessment of GFR. However, [KDIGO 2024 rationale, p.61] notes that if eGFRcr is expected to be inaccurate, GFR should be measured using plasma or urinary clearance of exogenous filtration markers. If the eGFRcr is unreliable in this patient, a more accurate assessment of GFR should be considered. Additionally, [NICE NG203 1.1.8] recommends repeating the eGFR within 2 weeks if it is a new finding of reduced GFR, which may be relevant if the eGFRcr is low but not previously confirmed. If the patient has unexplained proteinuria, [NICE NG203 1.1.15] suggests offering testing for CKD, which could include a more accurate GFR assessment.

---

### J010
Question: A 30-year-old with IgA nephropathy has eGFR 85 and ACR 60 mg/mmol. Can the general CKD kidney-failure risk equation be relied on for his prognosis, according to KDIGO 2024?

Reference answer: Not reliably. Risk equations developed for CKD G3–G5 may not be valid in G1–G2 (his eGFR is 85), and for IgA nephropathy KDIGO advises using disease-specific, externally validated prediction equations.

Answer to grade: [KDIGO 2024 PP2.1.1] recommends monitoring eGFR and ACR annually in adults with CKD, which applies to this patient. However, the general CKD kidney-failure risk equation, as described in [KDIGO 2024 PP2.2.2 and PP2.2.1], is not directly applicable to this patient based on the provided information. The patient's eGFR of 85 and ACR of 60 mg/mmol do not meet the criteria for a high risk of kidney failure, as neither the 2-year risk of >10% nor the 5-year risk of 3%–5% is indicated. Therefore, the general CKD kidney-failure risk equation does not apply to this patient.

---

### J011
Question: A patient with progressive, irreversible CKD has an eGFR of 14. When should pre-emptive kidney transplantation be planned or pursued, according to KDIGO 2024?

Reference answer: Adult: Planning for pre-emptive transplantation and/or dialysis access should already be under way (GFR below 15–20; PP5.4.3). | Child: Pursue pre-emptive living or deceased donor transplantation as the treatment of choice; timing usually at eGFR 5–15, depending on age, size and rate of progression (PP5.4.5).

Answer to grade: The provided guidelines do not specify the exact eGFR threshold for pursuing pre-emptive kidney transplantation in adults. The guidelines suggest that transplantation should be considered when the GFR is <15–20 ml/min per 1.73 m² or the risk of kidney replacement therapy (KRT) is >40% over 2 years, but they do not provide a specific eGFR threshold for adults. The KDIGO 2024 guidelines for children indicate a threshold between 5–15 ml/min per 1.73 m², but this may not be directly applicable to adults.

---

### J012
Question: An adult with CKD G4 (eGFR 22) had vitamin D deficiency, which has now been corrected, but symptoms of CKD–mineral and bone disorder persist. According to NICE NG203, what should be offered and what monitoring is needed?
The clinician later added: The patient has had an episode of acute kidney injury. The patient has type 2 diabetes. The patient's urine albumin-to-creatinine ratio (ACR) is 24 mg/mmol.

Reference answer: Offer alfacalcidol or calcitriol (GFR below 30, deficiency corrected, symptoms persisting), and monitor serum calcium and phosphate while the person takes it.

Answer to grade: According to NICE NG203, bone-mineral tests (calcium, phosphate, PTH, vitamin D) should be tested in this patient due to their CKD G4 status. Monitoring eGFR and ACR is also recommended for at least 3 years after the acute kidney injury. Vitamin D supplements should not be routinely offered to manage or prevent CKD-mineral and bone disorders. If the patient's symptoms of CKD-mineral and bone disorder persist after vitamin D deficiency has been corrected, alfacalcidol or calcitriol may be offered, but this is not the main recommendation given the current evidence. Monitoring serum calcium and phosphate concentrations is necessary if the patient is receiving alfacalcidol or calcitriol supplements.

---

### J013
Question: Should serum calcium, phosphate and parathyroid hormone be measured in an adult with CKD?

Reference answer: eGFR >= 30: Do not routinely measure calcium, phosphate, PTH or vitamin D (NICE 1.12.1). | eGFR < 30: Measure serum calcium, phosphate and PTH; set later frequency by the results and clinical circumstances, seeking specialist opinion if in doubt (NICE 1.12.2).

Answer to grade: [NICE NG203 1.12.4] advises against routinely measuring serum calcium, phosphate, and parathyroid hormone in adults with CKD unless there is a specific indication, such as vitamin D deficiency. However, [NICE NG203 1.12.2] recommends measuring these levels in adults with an eGFR < 30 mL/min/1.73m² and CKD G4 or G5. Since the patient's eGFR is not provided, if the eGFR is < 30 mL/min/1.73m² and the patient is in CKD G4 or G5, these tests should be measured. If the eGFR is ≥ 30 mL/min/1.73m², these tests are not routinely recommended. The decision should also consider the patient's preferences and clinical circumstances, as advised by [NICE NG203 1.11.7] and [NICE NG203 1.11.18].

---

### J014
Question: A patient with progressive, irreversible CKD has an eGFR of 14. When should pre-emptive kidney transplantation be planned or pursued, according to KDIGO 2024?

Reference answer: Adult: Planning for pre-emptive transplantation and/or dialysis access should already be under way (GFR below 15–20; PP5.4.3). | Child: Pursue pre-emptive living or deceased donor transplantation as the treatment of choice; timing usually at eGFR 5–15, depending on age, size and rate of progression (PP5.4.5).

Answer to grade: According to KDIGO 2024 (Recommendation 1.2.2), pre-emptive kidney transplantation should be discussed with patients with an eGFR of 15 or less, which includes an eGFR of 14. The timing of transplantation should be individualized based on the patient's symptoms, quality of life, and other comorbidities.

---

### J015
Question: A patient with CKD G3b needs a procedure with iodinated contrast. How should the contrast-associated AKI risk be handled, according to KDIGO 2024?

Reference answer: Intra-arterial, cardiac procedure: Assess the risk of AKI using validated tools (PP4.4.1.1). | Intravenous, elective investigation: Manage according to the radiology societies' consensus statements for people with GFR < 60 (PP4.4.1.2).

Answer to grade: The recommendation from KDIGO 2024 does not apply to this patient because their eGFR is not stated and they do not have CKD G4 or G5. However, if the patient is receiving intra-arterial contrast for cardiac procedures, the guideline suggests assessing the risk for AKI using validated tools.
