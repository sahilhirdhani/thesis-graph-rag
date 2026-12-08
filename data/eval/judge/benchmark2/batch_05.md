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

### J061
Question: A haemodialysis patient with anaemia of CKD has not reached the aspirational Hb range despite 320 IU/kg per week of subcutaneous epoetin; intercurrent illness and blood loss have been excluded, and a haematological disorder is suspected. Per NICE NG203, how is this classified and what should be considered?

Reference answer: This is ESA resistance (aspirational Hb not achieved despite at least 300 IU/kg/week subcutaneous epoetin, after other causes are excluded). Consider referring to a haematology service, particularly because an underlying haematological disorder is suspected.

Answer to grade: The patient's anaemia of CKD, despite 320 IU/kg per week of subcutaneous epoetin, suggests ESA resistance. According to NICE NG203, iron status should be monitored every 1 to 3 months [NICE NG203 1.10.2]. Given the patient's haemoglobin < 110 g/L, the guideline does not apply to reducing ESA dose [NICE NG203 1.9.16]. If a haematological disorder is suspected, consider increasing ESA therapy if an ACEi/ARB is used [NICE NG203 1.9.15], although this is not known for this patient. Continue to monitor bone-mineral tests, such as calcium, phosphate, PTH, and vitamin D, at every routine clinical review [NICE NG203 1.11.18]. If the patient has an eGFR < 30 mL/min/1.73m² and CKD G4 or G5, consider vitamin D supplementation [NICE NG203 1.12.5], but this is not known for this patient. If serum calcium is increasing towards or above the age-adjusted upper normal limit, investigate possible causes other than the phosphate binder [NICE NG203 1.11.10].

---

### J062
Question: A patient taking an SGLT2 inhibitor develops a mycotic genital infection. Should the SGLT2 inhibitor be stopped?
The clinician later added: This is the patient's first episode.

Reference answer: No; continue the SGLT2 inhibitor while treating the infection (UKKA).

Answer to grade: The SGLT2 inhibitor should be continued. According to the UKKA 2023 guidelines, it is suggested that SGLT2 inhibitors can be continued during the treatment of mycotic genital infections [UKKA 2023 implementation.mycotic_genital_infections_and_fournier_s_gangrene.5]. Additionally, the KDIGO 2024 guidelines recommend continuing SGLT2 inhibitors unless they are not tolerated or kidney replacement therapy (KRT) is initiated [KDIGO 2024 PP3.7.1]. However, if the patient is planning surgery or is experiencing acute illness, the SGLT2 inhibitor should be temporarily withheld [KDIGO 2024 PP3.7.2, UKKA 2023 implementation.acute_kidney_injury_hypovolaemia_and_potassium.5, UKKA 2023 implementation.urinary_tract_infection.1, UKKA 2023 implementation.peripheral_vascular_disease_and_amputation_risk.1].

---

### J063
Question: An adult with anaemia of CKD who is receiving ESA therapy and is not on haemodialysis is found to be iron deficient; there is no contraindication to intravenous iron. Per NICE NG203, which iron route and regimen should be offered?

Reference answer: Offer intravenous iron (oral iron only if IV iron is contraindicated or the person declines it after discussion). Because she is not on haemodialysis, consider high-dose, low-frequency IV iron (at most 2 infusions of at least 500 mg each), taking into account preferences, costs and resuscitation facilities.

Answer to grade: [NICE NG203 1.9.23] recommends offering intravenous iron therapy for adults with anaemia of CKD who are iron deficient and receiving ESA therapy. [NICE NG203 1.9.24] states that oral iron therapy should be offered only if IV iron is contraindicated or the patient declines IV iron after discussion. Since the patient does not have any contraindications to IV iron and is not on haemodialysis, [NICE NG203 1.9.23] applies, and intravenous iron therapy should be offered. If the patient has any contraindications to IV iron or declines it, [NICE NG203 1.9.24] would apply, and oral iron therapy should be considered instead.

---

### J064
Question: An adult's eGFR fell from 52 to 38 ml/min/1.73 m² over 10 months, confirmed on repeat testing. Per NICE NG203, is this accelerated progression, and what does it imply?

Reference answer: Yes. It is a sustained decrease of about 27% (more than 25%) with a change in GFR category (G3a to G3b) within 12 months, which meets NICE's definition of accelerated progression. Such a decline means an increased risk of progression to end-stage renal disease.

Answer to grade: According to NICE NG203, an eGFR decline from 52 to 38 ml/min/1.73 m² over 10 months is considered accelerated progression of chronic kidney disease (CKD). This rapid decline may imply a higher risk of further kidney function loss and could necessitate more frequent monitoring and intervention to manage underlying causes and slow disease progression.

---

### J065
Question: What does KDIGO 2024 say about kidney biopsy for evaluating the cause of CKD?

Reference answer: KDIGO suggests kidney biopsy as an acceptable, safe diagnostic test to evaluate the cause and guide treatment decisions when clinically appropriate (2D).

Answer to grade: [KDIGO 2024] suggests performing a kidney biopsy as an acceptable, safe diagnostic test to evaluate the cause and guide treatment decisions when clinically appropriate [KDIGO 2024 R1.1.4.1]. This recommendation is based on the high value placed on the safety profile of kidney biopsies in evaluating the cause of CKD and planning appropriate treatment [KDIGO 2024 rationale].

---

### J066
Question: An adult with anaemia of CKD is not yet on any anaemia treatment. Should an erythropoiesis-stimulating agent be started?

Reference answer: Iron deficient: Offer iron therapy first, before discussing ESA therapy (oral trial first unless on haemodialysis); then review the response and offer an ESA if still needed (NICE 1.9.21–1.9.22). | Iron replete: Offer an ESA if the person is likely to benefit in quality of life and physical function (NICE 1.9.1).

Answer to grade: According to the NICE NG203 guideline, erythropoiesis-stimulating agents (ESAs) should be considered for the treatment of anaemia in chronic kidney disease (CKD) when the haemoglobin level is below 105 g/m³ or when symptoms of anaemia are present, even in the absence of iron deficiency. However, KDIGO 2024 does not provide a specific recommendation for starting ESAs in this scenario, making the decision more context-dependent.

---

### J067
Question: A patient with CKD G3a has just had a first episode of gout. How should the flare be treated, and should uric acid–lowering therapy be started?

Reference answer: No avoidable precipitant or urate > 9 mg/dl: Treat the flare with low-dose colchicine or glucocorticoids rather than NSAIDs (PP3.14.3), and consider starting urate-lowering therapy (PP3.14.1; symptomatic hyperuricaemia, R3.14.1). | Avoidable precipitant and urate <= 9 mg/dl: Treat the flare with low-dose colchicine or glucocorticoids rather than NSAIDs. Urate-lowering therapy is less clearly indicated, so address the precipitant (PP3.14.1 emphasises the other situations).

Answer to grade: [KDIGO 2024 PP3.14.3, p.46] For the acute flare of gout, low-dose colchicine or intra-articular/oral glucocorticoids are preferable to NSAIDs. [UKKA 2023 implementation.hypoglycaemia.4] Since the patient's insulin or sulfonylurea status is unknown, if the patient is not on insulin or sulfonylureas, no dosage adjustment of metformin, pioglitazone, DPP-4i, or GLP-1 RA is necessary when starting an SGLT-2 inhibitor. However, if the patient is on insulin or sulfonylureas, the recommendation does not apply, and dosage adjustments may be needed. For uric acid-lowering therapy, [KDIGO 2024 PP3.14.1, p.46] recommends considering initiation after the first episode of gout, particularly if the serum uric acid concentration is >9 mg/dl [535 mmol/l].

---

### J068
Question: A 12-year-old with CKD and no diabetes. Should an ACE inhibitor or ARB be started, and does the child need specialist referral?

Reference answer: ACR >= 70 mg/mmol: Offer an ARB or ACE inhibitor titrated to the highest tolerated dose (NICE 1.6.6) and refer for specialist assessment (NICE 1.5.6). | ACR 30–70 mg/mmol: Do not start; monitor and consider discussing with a nephrologist (NICE 1.6.6). Refer for specialist assessment, since ACR is 3 mg/mmol or more (NICE 1.5.6).

Answer to grade: For a 12-year-old with CKD and no diabetes, the guidelines recommend starting an ACE inhibitor or ARB (titrated to the highest licensed dose tolerated) if the urine albumin-to-creatinine ratio (uACR) is 70 mg/mmol or more [NICE NG203 2021, p.32]. If the uACR is between 30 and 70 mg/mmol, monitoring is advised. Referral to a nephrologist is recommended if there is any sustained decrease in eGFR [KDIGO 2024, p.51]. If the uACR is increasing or if there is uncertainty about the etiology of kidney disease, referral to a nephrologist is also advised [ADA 2025, p.3].

---

### J069
Question: A patient with CKD G3a has just had a first episode of gout. How should the flare be treated, and should uric acid–lowering therapy be started?

Reference answer: No avoidable precipitant or urate > 9 mg/dl: Treat the flare with low-dose colchicine or glucocorticoids rather than NSAIDs (PP3.14.3), and consider starting urate-lowering therapy (PP3.14.1; symptomatic hyperuricaemia, R3.14.1). | Avoidable precipitant and urate <= 9 mg/dl: Treat the flare with low-dose colchicine or glucocorticoids rather than NSAIDs. Urate-lowering therapy is less clearly indicated, so address the precipitant (PP3.14.1 emphasises the other situations).

Answer to grade: For the treatment of the gout flare in a patient with CKD G3a, nonsteroidal anti-inflammatory drugs (NSAIDs) or colchicine are recommended (KDIGO 2024, recommendation 10.2.1). Uric acid-lowering therapy should be considered, but the choice of medication and dose adjustment may be necessary due to the patient's CKD stage (NICE NG203, recommendation 1.2.1).

---

### J070
Question: An adult with CKD has osteoporosis. Can a bisphosphonate be offered?

Reference answer: eGFR >= 30: Offer bisphosphonates if indicated for osteoporosis (NICE 1.12.3). | eGFR < 30: NICE NG203's bisphosphonate recommendation covers only GFR 30 or above; it does not recommend them at G4–G5, so seek specialist advice.

Answer to grade: [NICE NG203 1.12.3] recommends offering bisphosphonates for the prevention and treatment of osteoporosis in adults with a GFR of 30 ml/min/1.73 m² or more (GFR category G1, G2, or G3). However, the patient's GFR category is not specified. If the patient's GFR is 30 ml/min/1.73 m² or more, bisphosphonates can be offered. If the GFR is lower, other guideline recommendations may apply.

---

### J071
Question: A patient with type 2 diabetes and CKD is about to start an SGLT2 inhibitor. Can it be started routinely, according to UKKA 2023?
The clinician later added: There is no increased risk of DKA.

Reference answer: It can be started, with advice on DKA symptoms and temporary withholding (DKA.5) and sick-day guidance (DKA.6).

Answer to grade: [UKKA 2023 use.people_with_type_2_dm.1] recommends starting an SGLT2 inhibitor in people with type 2 diabetes and chronic kidney disease, irrespective of the primary kidney disease, if the eGFR is 20–45 mL/min/1.73 m². Since the patient's eGFR is not specified, if the eGFR is 20–45 mL/min/1.73 m², the recommendation applies. [UKKA 2023 use.people_with_type_2_dm.2] suggests starting an SGLT2 inhibitor if the eGFR is > 45–60 mL/min/1.73 m² and the uACR is < 25 mg/mmol, but this does not apply as the eGFR and uACR are not known. [UKKA 2023 use.people_with_type_2_dm.3] suggests considering an SGLT2 inhibitor if the eGFR is < 20 mL/min/1.73 m², but this does not apply as the eGFR is not known. Since the patient's eGFR is not specified, the recommendation from [UKKA 2023 use.people_with_type_2_dm.1] applies if the eGFR is 20–45 mL/min/1.73 m².

---

### J072
Question: An adult with CKD G2 is starting a new long-term medicine. Does kidney function need closer monitoring because of it?
The clinician later added: The medicine does not have nephrotoxicity or a narrow therapeutic window.

Reference answer: No extra monitoring is required because of the medicine; continue routine CKD monitoring.

Answer to grade: The patient with CKD G2 should have their kidney function monitored according to the recommendations from the American Diabetes Association (ADA) and the Kidney Disease: Improving Global Outcomes (KDIGO) guidelines. Specifically, monitoring eGFR and ACR (UACR and eGFR 1–4 times per year depending on CKD stage (Fig. 11.1)) [ADA 2025 11.1b] and monitoring eGFR and ACR (assess albuminuria and GFR at least annually) [KDIGO 2024 PP2.1.1] are both applicable. If the patient has type 1 diabetes and the duration is ≥5 years, additional monitoring of eGFR and ACR should be considered [ADA 2025 11.1a].

---

### J073
Question: A 45-year-old with CKD has haemoglobin 105 g/L and an eGFR of 70 ml/min/1.73 m². Should anaemia of CKD be assumed, and should erythropoietin levels be measured, according to NICE NG203?
The clinician later added: The patient is on haemodialysis. The patient has anaemia (of CKD).

Reference answer: No. With eGFR above 60 the anaemia is unlikely to be caused by CKD, so investigate other causes. Do not routinely measure erythropoietin levels for diagnosing or managing anaemia of CKD.

Answer to grade: [NICE NG203 1.7.3] recommends testing for iron status every 1 to 3 months, using % HRC if possible, or CHr or equivalent tests. Since the patient is on haemodialysis, this recommendation applies. [NICE NG203 1.9.11] advises against routinely correcting haemoglobin to normal levels with erythropoietin-stimulating agents (ESAs), aiming to maintain an aspirational range of 100-120 g/L for adults. If the patient is on ESA therapy, [NICE NG203 1.9.20] suggests monitoring iron status every 1 to 3 months, but this would only apply if the patient is on ESA maintenance therapy. [NICE NG203 1.10.2] recommends routine monitoring of iron stores using serum ferritin at intervals of 1 to 3 months to prevent iron overload, which also applies to this patient. If the patient is not on ESA therapy, the ESA-related monitoring recommendations do not apply.

---

### J074
Question: A patient with CKD G3b needs a procedure with iodinated contrast. How should the contrast-associated AKI risk be handled, according to KDIGO 2024?
The clinician later added: The procedure is intra-arterial and cardiac.

Reference answer: Assess the risk of AKI using validated tools (PP4.4.1.1).

Answer to grade: The recommendation from KDIGO 2024 does not apply to this patient because their eGFR is not stated and they do not have CKD G4 or G5. However, if the patient is receiving intra-arterial contrast for cardiac procedures, the guideline suggests assessing the risk for AKI using validated tools.

---

### J075
Question: An adult with CKD G4 (eGFR 22) had vitamin D deficiency, which has now been corrected, but symptoms of CKD–mineral and bone disorder persist. According to NICE NG203, what should be offered and what monitoring is needed?
The clinician later added: The patient has had an episode of acute kidney injury. The patient does not have diabetes. The patient's urine albumin-to-creatinine ratio (ACR) is 50 mg/mmol.

Reference answer: Offer alfacalcidol or calcitriol (GFR below 30, deficiency corrected, symptoms persisting), and monitor serum calcium and phosphate while the person takes it.

Answer to grade: According to NICE NG203, the patient should have bone-mineral tests (calcium, phosphate, PTH, vitamin D) measured to assess serum calcium, phosphate, and parathyroid hormone concentrations. These tests should be determined by the measured values and clinical circumstances. Monitoring of eGFR and ACR is also needed, especially considering the patient's history of acute kidney injury. Vitamin D supplements should not be routinely offered to manage or prevent CKD-mineral and bone disorders. If the patient's symptoms persist despite corrected vitamin D deficiency, alfacalcidol or calcitriol may be considered, but this is an exception to the general guideline. The patient should be monitored for rising serum calcium, and if it increases, the cause should be investigated, possibly by reducing the dose of the calcium-based phosphate binder.
