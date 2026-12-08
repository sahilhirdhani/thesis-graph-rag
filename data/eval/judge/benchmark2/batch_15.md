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

### J211
Question: A patient with CKD and atrial fibrillation needs anticoagulation. Should a NOAC or warfarin be used?

Reference answer: CKD G1–G4: Use a NOAC in preference to warfarin (R3.16.1, 1C), with the dose adjusted for GFR and extra caution at G4 (PP3.16.2). | CKD G5 / dialysis: KDIGO's preference for NOACs is limited to G1–G4; at G5 there is no such recommendation, and any NOAC needs GFR-based dose adjustment with caution (PP3.16.2).

Answer to grade: For patients with chronic kidney disease (CKD) and atrial fibrillation, the National Institute for Health and Care Excellence (NICE) NG203 (2023) recommends using non-vitamin K oral anticoagulants (NOACs) over warfarin due to their more predictable pharmacokinetics and lower risk of intracranial hemorrhage. However, the choice should be made considering the patient's GFR and the specific NOAC's dosing requirements, as both guidelines acknowledge the need for careful dose adjustment.

---

### J212
Question: An adult with CKD has osteoporosis. Can a bisphosphonate be offered?
The clinician later added: Her eGFR is below 30.

Reference answer: NICE NG203's bisphosphonate recommendation covers only GFR 30 or above; it does not recommend them at G4–G5, so seek specialist advice.

Answer to grade: The evidence does not provide specific recommendations for offering bisphosphonates to adults with CKD and an eGFR below 30. The NICE guideline [NG203 1.12.3] suggests offering bisphosphonates for prevention and treatment of osteoporosis in adults with a GFR of 30 mL/min/1.73m² or more, but this does not apply to this patient. The KDIGO guideline [2024 R3.15.1.2] recommends statin treatment for adults aged 50 years or older with CKD and an eGFR ≥60 mL/min/1.73m², which also does not apply. Given the patient's eGFR below 30, the guidelines do not directly address whether bisphosphonates can be offered, and thus the clinician should consider other factors such as the patient's bone mineral density and risk of fractures.

---

### J213
Question: A patient with CKD G3b needs a procedure with iodinated contrast. How should the contrast-associated AKI risk be handled, according to KDIGO 2024?

Reference answer: Intra-arterial, cardiac procedure: Assess the risk of AKI using validated tools (PP4.4.1.1). | Intravenous, elective investigation: Manage according to the radiology societies' consensus statements for people with GFR < 60 (PP4.4.1.2).

Answer to grade: The passages do not provide specific guidance on handling the contrast-associated AKI risk for a patient with CKD G3b undergoing a procedure with iodinated contrast. The guidelines mention the risk of contrast-associated AKI in patients with CKD G4–G5, but do not provide clear recommendations for G3b patients. There is a recommendation to use validated tools to assess the risk for AKI in people with CKD receiving intra-arterial contrast for cardiac procedures, but no specific advice on how to manage the risk in this particular scenario.

---

### J214
Question: An adult with CKD has osteoporosis. Can a bisphosphonate be offered?
The clinician later added: Her eGFR is 30 or above.

Reference answer: Offer bisphosphonates if indicated for osteoporosis (NICE 1.12.3).

Answer to grade: Based on the evidence, a bisphosphonate can be offered to the patient with CKD and osteoporosis, as the guideline from NICE NG203 states that bisphosphonates should be offered if indicated for the prevention and treatment of osteoporosis in adults with a GFR of 30 ml/min/1.73 m² or more (GFR category G1, G2, or G3). Since the patient's eGFR is 30 or above, this recommendation applies to her case.

---

### J215
Question: According to UKKA 2023, what should people taking an SGLT2 inhibitor be told about Fournier's gangrene?

Reference answer: Following the MHRA warning, counsel everyone on the symptoms of Fournier's gangrene, and advise them to stop the SGLT2 inhibitor and seek urgent help if such symptoms develop.

Answer to grade: The evidence provided does not contain specific recommendations regarding Fournier's gangrene for people taking SGLT2 inhibitors. The guidelines focus on diabetic ketoacidosis and sick-day guidance, but do not address Fournier's gangrene directly. Therefore, there is insufficient evidence to provide a specific recommendation on Fournier's gangrene for this patient.

---

### J216
Question: According to KDIGO 2024, can CKD be diagnosed from a single abnormal eGFR or ACR result?

Reference answer: No. Chronicity should not be assumed from a single abnormal eGFR or ACR, because it may reflect a recent AKI or acute kidney disease; chronicity requires at least 3 months.

Answer to grade: [KDIGO 2024 PP2.1.1] According to KDIGO 2024, a single abnormal eGFR or ACR result does not diagnose CKD. CKD should be monitored through the surveillance of albuminuria and GFR at least annually in adults. [KDIGO 2024 rationale, p.81] Any worsening in these measures could reflect deterioration in kidney health, but overinterpretation of small changes may lead to unnecessary changes in clinical management. If the patient has a single abnormal result, it should be evaluated, but it does not definitively diagnose CKD. [KDIGO 2024 rationale, p.99] The guideline does not recommend diagnosing CKD based on a single abnormal eGFR or ACR, as the finding could be due to an acute event such as acute kidney injury (AKI) or acute kidney disease (AKD).

---

### J217
Question: An adult with CKD has persistent invisible haematuria. What follow-up does NICE NG203 recommend?

Reference answer: No proteinuria: Investigate for urinary tract malignancy if in an appropriate age group, and follow up annually with repeat haematuria, ACR, GFR and BP testing while the haematuria persists (1.1.18–1.1.19). | With proteinuria: Investigate for urinary tract malignancy in appropriate age groups (1.1.18); the annual haematuria-only follow-up pathway does not apply.

Answer to grade: According to NICE NG203, an adult with CKD who has persistent invisible haematuria should be followed up annually with repeat testing for haematuria, proteinuria or albuminuria, GFR, and blood pressure monitoring as long as the haematuria persists. Additionally, a renal ultrasound scan should be offered to this patient due to the presence of haematuria.

---

### J218
Question: A patient with type 2 diabetes and CKD is about to start an SGLT2 inhibitor. Can it be started routinely, according to UKKA 2023?
The clinician later added: The patient has an increased risk of DKA.

Reference answer: Initiate only with caution after discussion with the diabetes team (DKA.2), plus DKA advice and sick-day guidance.

Answer to grade: [UKKA 2023 use.people_with_type_2_dm.3] recommends considering initiating an SGLT2 inhibitor to slow progression of kidney disease in people with an eGFR below 20 mL/min/1.73 m². Since the patient has an increased risk of DKA, [UKKA 2023 implementation.diabetic_ketoacidosis.3] advises stopping an SGLT2 inhibitor if a DKA episode occurs. Therefore, if the patient has a DKA episode: the SGLT2 inhibitor should be stopped; if the patient does not have a DKA episode: the SGLT2 inhibitor can be started routinely.

---

### J219
Question: A 58-year-old had stage 3 acute kidney injury 6 months ago; his eGFR has returned to baseline. According to NICE NG203, does he need follow-up for CKD, for how long, and with which tests?
The clinician later added: The patient has type 1 diabetes. The patient's urine albumin-to-creatinine ratio (ACR) is 2 mg/mmol.

Reference answer: Yes. Monitor for development or progression of CKD for at least 3 years after AKI, and longer because it was stage 3 AKI, even though eGFR has recovered. Previous AKI is a risk factor for which NICE offers CKD testing with eGFRcreatinine and ACR.

Answer to grade: According to NICE NG203, the patient needs follow-up for CKD. The patient should undergo a urine albumin-to-creatinine ratio (ACR) test to measure proteinuria, as he has type 1 diabetes [NICE NG203 1.1.14]. The patient should also have creatinine-based eGFR tests to monitor the rate of CKD progression, as he had acute kidney injury [NICE NG203 1.3.4, 1.1.25]. The follow-up should continue for at least 3 years after the acute kidney injury, even though his eGFR has returned to baseline [NICE NG203 1.1.25]. If the patient's eGFR declines or ACR increases, he should be considered for nephrology assessment [NICE NG203 1.6.8].

---

### J220
Question: Should serum calcium, phosphate and parathyroid hormone be measured in an adult with CKD?
The clinician later added: If eGFR < 30, then serum calcium, phosphate, and parathyroid hormone should be measured.

Reference answer: Measure serum calcium, phosphate and PTH; set later frequency by the results and clinical circumstances, seeking specialist opinion if in doubt (NICE 1.12.2).

Answer to grade: The recommendation to measure serum calcium, phosphate, and parathyroid hormone applies only if the patient has an eGFR of less than 30 mL/min/1.73m², which is the case here. According to [NICE NG203 1.12.2], these tests should be measured in adults with a GFR of less than 30 ml/min/1.73 m². However, [NICE NG203 1.12.1] advises against routinely measuring these levels in adults with a GFR of 30 ml/min/1.73 m² or more, which does not apply to this patient. Therefore, the serum calcium, phosphate, and parathyroid hormone should be measured as per the condition of the patient's eGFR.

---

### J221
Question: An adult with CKD G4 (eGFR 22) had vitamin D deficiency, which has now been corrected, but symptoms of CKD–mineral and bone disorder persist. According to NICE NG203, what should be offered and what monitoring is needed?
The clinician later added: The patient has had an episode of acute kidney injury. The patient does not have diabetes. The patient's urine albumin-to-creatinine ratio (ACR) is 24 mg/mmol.

Reference answer: Offer alfacalcidol or calcitriol (GFR below 30, deficiency corrected, symptoms persisting), and monitor serum calcium and phosphate while the person takes it.

Answer to grade: According to NICE NG203, bone-mineral tests (calcium, phosphate, PTH, vitamin D) should be tested in this patient due to their CKD G4 status and recent episode of acute kidney injury. Monitoring eGFR and ACR is also recommended for at least 3 years after the acute kidney injury. Vitamin D supplements should not be routinely offered to manage or prevent CKD-mineral and bone disorders. If the patient's symptoms of CKD-mineral and bone disorder persist after vitamin D deficiency has been corrected, alfacalcidol or calcitriol may be offered, but this is not the primary recommendation given the current evidence. Monitoring serum calcium and phosphate concentrations is necessary if the patient is receiving alfacalcidol or calcitriol supplements.

---

### J222
Question: An adult's eGFR fell from 52 to 38 ml/min/1.73 m² over 10 months, confirmed on repeat testing. Per NICE NG203, is this accelerated progression, and what does it imply?
The clinician later added: The patient has had an episode of acute kidney injury. The patient has type 1 diabetes. The patient's urine albumin-to-creatinine ratio (ACR) is 50 mg/mmol.

Reference answer: Yes. It is a sustained decrease of about 27% (more than 25%) with a change in GFR category (G3a to G3b) within 12 months, which meets NICE's definition of accelerated progression. Such a decline means an increased risk of progression to end-stage renal disease.

Answer to grade: The patient's eGFR decline from 52 to 38 ml/min/1.73 m² over 10 months, combined with their type 1 diabetes and urine ACR of 50 mg/mmol, meets the criteria for accelerated progression as per NICE NG203 [NICE NG203 1.1.25]. This decline should be monitored, and the patient should be referred for nephrology assessment. Given the patient's type 1 diabetes, the recommendation to consider discussing with a nephrologist if eGFR declines or ACR increases applies [NICE NG203 1.6.8]. This decline implies the need for closer monitoring and potential intervention to manage the progression of chronic kidney disease.

---

### J223
Question: Which HIF prolyl hydroxylase inhibitor does NICE NG203 recommend as an option for symptomatic anaemia caused by CKD in an adult?

Reference answer: Not on dialysis, CKD stage 3–5, no iron deficiency: Roxadustat is an option (NICE 1.8.8 / TA807). | On maintenance dialysis: Vadadustat is an option (NICE 1.8.9 / TA1035).

Answer to grade: [NICE NG203 1.8.9] recommends vadadustat as an option for treating symptomatic anaemia caused by CKD in adults having maintenance dialysis. Androgens are not recommended for this condition according to NICE NG203 [1.8.11].

---

### J224
Question: A patient with diabetes and CKD (eGFR 40, uACR 30 mg/mmol) is on a maximum tolerated ACE inhibitor. Should an SGLT2 inhibitor be started, according to UKKA 2023?

Reference answer: Type 2 diabetes: Yes, initiate an SGLT2 inhibitor (eGFR 20–45; UKKA, 1A). | Type 1 diabetes: Do not start in primary care; consider referral to the specialist diabetes team, which alone should initiate it (eGFR >= 20 and uACR >= 25 despite max ACEi).

Answer to grade: The provided guidelines do not explicitly address the specific scenario of a patient with an eGFR of 40 and a uACR of 30 mg/mmol who is already on a maximum tolerated ACE inhibitor. The guidelines suggest that SGLT2 inhibitors are recommended for patients with an eGFR ≥20 mL/min/1.73 m² and a urinary albumin level of 200 mg/g creatinine or higher, but do not provide clear guidance for the exact uACR of 30 mg/mmol. Therefore, there is insufficient evidence to definitively recommend starting an SGLT2 inhibitor in this case.

---

### J225
Question: A 58-year-old had stage 3 acute kidney injury 6 months ago; his eGFR has returned to baseline. According to NICE NG203, does he need follow-up for CKD, for how long, and with which tests?

Reference answer: Yes. Monitor for development or progression of CKD for at least 3 years after AKI, and longer because it was stage 3 AKI, even though eGFR has recovered. Previous AKI is a risk factor for which NICE offers CKD testing with eGFRcreatinine and ACR.

Answer to grade: According to NICE NG203, the patient should be tested for CKD using a urine ACR test [NICE NG203 1.1.21 2021, p.13] due to his history of acute kidney injury. The patient should also have his creatinine-based eGFR monitored [NICE NG203 1.3.4 2008, amended 2014, p.21] to identify the rate of CKD progression. Monitoring should continue for at least 3 years after the acute kidney injury [NICE NG203 1.1.25 2021, p.15], even if his eGFR has returned to baseline. If the patient's ACR is 70 mg/mmol or more, he should be referred for nephrology assessment and offered an ARB or ACE inhibitor [NICE NG203 1.6.8 2021, p.33] if he does not have diabetes. If the ACR is between 30 and 70 mg/mmol, monitoring should be tailored according to the patient's risk factors [NICE NG203 1.3.2 2021, p.18].
