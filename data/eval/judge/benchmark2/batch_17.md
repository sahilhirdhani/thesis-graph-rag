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

### J241
Question: A patient with CKD and atrial fibrillation needs anticoagulation. Should a NOAC or warfarin be used?
The clinician later added: The patient's CKD stage is G1–G4.

Reference answer: Use a NOAC in preference to warfarin (R3.16.1, 1C), with the dose adjusted for GFR and extra caution at G4 (PP3.16.2).

Answer to grade: Based on the KDIGO 2024 guidelines, a NOAC should be used in preference to warfarin for thromboprophylaxis in a patient with atrial fibrillation and CKD stages G1–G4 [KDIGO 2024 R3.16.1]. However, since the patient is not currently on an anticoagulant, the guidelines for dose adjustment and temporary withholding of NOACs do not apply to this patient [KDIGO 2024 PP3.16.2, KDIGO 2024 PP3.16.3]. The rationale for preferring NOACs includes their simpler pharmacokinetic profile and dosing, as well as their improved efficacy and safety profile in people with CKD [KDIGO 2024 rationale, p.126].

---

### J242
Question: A 10-year-old with CKD has hypertension. What blood pressure target should be used?

Reference answer: International / KDIGO: Lower 24-hour MAP by ABPM to the 50th percentile or below for age, sex and height (R3.4.2); if ABPM is not available, target office SBP at the 50th–75th percentile (PP3.4.3). | UK / NICE with ACR >= 70 mg/mmol: Aim for clinic systolic BP below the 50th percentile for height (NICE 1.6.3).

Answer to grade: For a 10-year-old with CKD and hypertension, the target blood pressure should be <130/80 mmHg, according to the KDIGO 2024 guideline (KDIGO 2024, Recommendation 10.2.1). However, the exact target may be adjusted based on the child's specific condition and the presence of other comorbidities.

---

### J243
Question: Should an adult with CKD G3b be given vitamin D supplements to protect against CKD–mineral and bone disorder?

Reference answer: Vitamin D deficient: Offer colecalciferol or ergocalciferol to treat the deficiency (NICE 1.12.5). | Not deficient: Do not routinely offer vitamin D supplementation to manage or prevent CKD–MBD (NICE 1.12.4).

Answer to grade: The provided guidelines do not directly address whether vitamin D supplements should be given to adults with CKD G3b to protect against CKD–mineral and bone disorder. [NICE NG203 1.12.4] explicitly states not to routinely offer vitamin D supplementation for this purpose, but [KDIGO 2024 rationale] mentions that the evidence for vitamin D replacement is not fully established. More specific recommendations are suggested to be found in the KDIGO 2017 Clinical Practice Guideline Update for CKD-MBD, but this information is not included in the provided passages.

---

### J244
Question: Should serum calcium, phosphate and parathyroid hormone be measured in an adult with CKD?
The clinician later added: The patient's eGFR is 30 or above.

Reference answer: Do not routinely measure calcium, phosphate, PTH or vitamin D (NICE 1.12.1).

Answer to grade: [NICE NG203 2021 1.12.1] does not recommend routinely measuring serum calcium, phosphate, and parathyroid hormone levels in adults with an eGFR of 30 mL/min/1.73m² or more. [NICE NG203 2021 1.12.7] recommends monitoring serum calcium and phosphate concentrations in people receiving alfacalcidol or calcitriol supplements, but the patient is not on these supplements. Therefore, there is no need to measure these levels in this patient.

---

### J245
Question: A haemodialysis patient with anaemia of CKD has not reached the aspirational Hb range despite 320 IU/kg per week of subcutaneous epoetin; intercurrent illness and blood loss have been excluded, and a haematological disorder is suspected. Per NICE NG203, how is this classified and what should be considered?
The clinician later added: The patient's current eGFR is 1 mL/min/1.73m². The patient's haemoglobin is 84 g/L. The patient has hyperphosphataemia (raised serum phosphate).

Reference answer: This is ESA resistance (aspirational Hb not achieved despite at least 300 IU/kg/week subcutaneous epoetin, after other causes are excluded). Consider referring to a haematology service, particularly because an underlying haematological disorder is suspected.

Answer to grade: [NICE NG203 1.9.7] recommends testing for iron status every 1 to 3 months, which is applicable given the patient's ongoing anaemia. [NICE NG203 1.11.18] advises assessing serum phosphate control at every routine clinical review, which is relevant due to the patient's hyperphosphataemia. [NICE NG203 1.9.4] suggests discussing the choice of ESA when starting and at review, considering the patient's haemodialysis status. [NICE NG203 1.11.7] advises taking into account the patient's preferences on phosphate binders. [NICE NG203 1.12.2] recommends measuring serum calcium, phosphate, and parathyroid hormone concentrations in adults with an eGFR of less than 30 mL/min/1.73m², which applies to this patient. The patient's haemoglobin level of 84 g/L is below the aspirational range, and [NICE NG203 1.9.16] suggests increasing the ESA dose and frequency when the Hb is below 105 g/L. If the patient's condition is stable and there are no other causes of anaemia, [NICE NG203 1.8.5] suggests starting a trial of ESA therapy when there is uncertainty over the benefit due to comorbidities or prognosis. However, [NICE NG203 1.8.4] and [NICE NG203 1.10.12] provide exceptions, suggesting that ESA therapy may not be necessary if comorbidities or prognosis are likely to negate the benefits, or if the ESA dose and frequency need to be adjusted to maintain a rate of Hb increase between 10 and 20 g/L/month. The patient's eGFR of 1 mL/min/1.73m² and hyperphosphataemia suggest the need for careful monitoring and management of phosphate levels, as per [NICE NG203 1.11.10].

---

### J246
Question: An adult with anaemia of CKD who is receiving ESA therapy and is not on haemodialysis is found to be iron deficient; there is no contraindication to intravenous iron. Per NICE NG203, which iron route and regimen should be offered?
The clinician later added: The patient's serum ferritin is 650 micrograms/L. The patient does not have anaemia (of CKD).

Reference answer: Offer intravenous iron (oral iron only if IV iron is contraindicated or the person declines it after discussion). Because she is not on haemodialysis, consider high-dose, low-frequency IV iron (at most 2 infusions of at least 500 mg each), taking into account preferences, costs and resuscitation facilities.

Answer to grade: [NICE NG203 1.9.20] recommends continuing iron therapy to maintain hypochromic RBC <6%, reticulocyte Hb >29 pg, or TSAT >20% and ferritin >100 micrograms/litre. Since the patient's serum ferritin is 650 micrograms/L, which is less than 800 micrograms/L, iron therapy should be continued. If the patient is already receiving IV iron, it should be maintained. [NICE NG203 1.8.2] advises reviewing the iron dose when serum ferritin reaches 500 micrograms/L, but this is not applicable here as the ferritin level is 650 micrograms/L. If the patient is intolerant to IV iron or if the target Hb is not reached within 3 months, [NICE NG203 1.9.25] suggests considering high-dose low-frequency IV iron, but this is not the primary recommendation for this patient. If IV iron is contraindicated or the patient declines IV iron, [NICE NG203 1.9.24] recommends offering oral iron therapy.

---

### J247
Question: According to NICE NG203, should age, ethnicity or obesity on their own be used as reasons to test someone for CKD?

Reference answer: No. Age, gender, ethnicity, and obesity without metabolic syndrome, diabetes or hypertension should not be used as risk factors indicating testing for CKD.

Answer to grade: [NICE NG203 1.1.24] does not recommend using age, ethnicity, or obesity alone as reasons to test for CKD. However, if the patient has multisystem diseases with potential kidney involvement or incidental proteinuria, [NICE NG203 1.1.21] recommends testing. If the patient has hypertension, [NICE NG203 1.1.21] also recommends testing, but this is not the sole reason. If the patient has a new finding of reduced GFR, [NICE NG203 1.3.4] recommends repeating the GFR within 2 weeks to exclude acute deterioration. If unexplained proteinuria is an incidental finding on a reagent strip, [NICE NG203 1.1.15] recommends testing.

---

### J248
Question: A 30-year-old with IgA nephropathy has eGFR 85 and ACR 60 mg/mmol. Can the general CKD kidney-failure risk equation be relied on for his prognosis, according to KDIGO 2024?

Reference answer: Not reliably. Risk equations developed for CKD G3–G5 may not be valid in G1–G2 (his eGFR is 85), and for IgA nephropathy KDIGO advises using disease-specific, externally validated prediction equations.

Answer to grade: Insufficient evidence from the KDIGO 2024 guidelines specifically addresses the use of the CKD kidney-failure risk equation for individuals with IgA nephropathy. The guidelines primarily focus on general CKD management and do not provide detailed recommendations for specific subgroups such as those with IgA nephropathy.

---

### J249
Question: Should an adult with CKD G3b be given vitamin D supplements to protect against CKD–mineral and bone disorder?
The clinician later added: The patient is vitamin D deficient.

Reference answer: Offer colecalciferol or ergocalciferol to treat the deficiency (NICE 1.12.5).

Answer to grade: The recommendation to give vitamin D supplements to protect against CKD–mineral and bone disorder does not apply to this patient. [NICE NG203 1.12.4] advises against routinely offering vitamin D supplementation to manage or prevent CKD–mineral and bone disorders. However, if the patient's eGFR is less than 30 mL/min/1.73m² and symptoms persist after correcting vitamin D deficiency, [NICE NG203 1.12.6] suggests offering alfacalcidol or calcitriol. Since the patient's eGFR is not stated, the decision on vitamin D supplementation depends on this value.

---

### J250
Question: A haemodialysis patient with anaemia of CKD has not reached the aspirational Hb range despite 320 IU/kg per week of subcutaneous epoetin; intercurrent illness and blood loss have been excluded, and a haematological disorder is suspected. Per NICE NG203, how is this classified and what should be considered?

Reference answer: This is ESA resistance (aspirational Hb not achieved despite at least 300 IU/kg/week subcutaneous epoetin, after other causes are excluded). Consider referring to a haematology service, particularly because an underlying haematological disorder is suspected.

Answer to grade: Based on NICE NG203, the patient's anaemia is classified as resistant to ESAs since the aspirational Hb range has not been achieved despite 320 IU/kg per week of subcutaneous epoetin, which is above the threshold of 300 IU/kg per week. Given that a haematological disorder is suspected, further investigation and management should be considered, as per NICE NG203 1.7.1. The aspirational Hb range for adults is typically between 100 and 120 g/litre, and since the patient has not reached this range, the ESA dose may need to be adjusted or other causes of anaemia should be explored.

---

### J251
Question: A patient with anaemia of CKD also has clinically relevant secondary hyperparathyroidism. The team is considering an androgen to raise haemoglobin. What does NICE NG203 advise?
The clinician later added: The patient has iron deficiency.

Reference answer: Do not use androgens to treat anaemia of CKD. Instead, treat the clinically relevant secondary hyperparathyroidism, which NICE recommends to improve the management of the anaemia.

Answer to grade: NICE NG203 advises that an erythropoiesis-stimulating agent (ESA) should not be started in the presence of absolute iron deficiency without also managing the iron deficiency [NICE NG203 1.8.1]. Since the patient has iron deficiency, an ESA is not appropriate at this time. If the iron deficiency is managed, the team should consider the ESA route, administration, and other factors [NICE NG203 1.9.7, 1.9.6, 1.9.9]. Additionally, NICE does not recommend using androgens to treat anaemia in patients with anaemia of CKD [NICE NG203 1.8.11].

---

### J252
Question: A 12-year-old with CKD and no diabetes. Should an ACE inhibitor or ARB be started, and does the child need specialist referral?
The clinician later added: The ACR is 30–70 mg/mmol.

Reference answer: Do not start; monitor and consider discussing with a nephrologist (NICE 1.6.6). Refer for specialist assessment, since ACR is 3 mg/mmol or more (NICE 1.5.6).

Answer to grade: The patient should be referred for evaluation by a nephrologist [ADA 2025 11.9] due to the eGFR being <30 mL/min/1.73m². An ACE inhibitor or ARB should be started [KDIGO 2024 R3.6.1] as the patient has moderately increased albuminuria (ACR 30–70 mg/mmol) and no diabetes. If there is a sustained decrease in eGFR, the patient should be referred to nephrology [KDIGO 2024 PP5.1.2]. The decision to start an ACE inhibitor or ARB should be made based on the patient's albuminuria category and eGFR, but the specific category is not known for this patient. If the patient has a persistent hematuria or any other specific indications listed in the KDIGO guidelines, a referral to nephrology should also be considered [KDIGO 2024 PP5.1.2].

---

### J253
Question: An adult with anaemia of CKD is not yet on any anaemia treatment. Should an erythropoiesis-stimulating agent be started?
The clinician later added: The patient is iron replete.

Reference answer: Offer an ESA if the person is likely to benefit in quality of life and physical function (NICE 1.9.1).

Answer to grade: Based on the evidence, an erythropoiesis-stimulating agent (ESA) should not be started in this patient due to their iron repletion status. [NICE NG203 1.8.1] advises against starting ESA in the presence of absolute iron deficiency, which is not the case here. However, if there is uncertainty about the patient's comorbidities or prognosis, a trial of anaemia correction could be considered [NICE NG203 1.8.5]. Additionally, if the patient is likely to benefit in terms of quality of life and physical function, ESA therapy could be offered [NICE NG203 1.9.1]. The choice of ESA and the route of administration should be discussed with the patient, taking into account their preferences and other factors [NICE NG203 1.9.4, 1.9.6, 1.9.7].

---

### J254
Question: A patient with type 2 diabetes and CKD is about to start an SGLT2 inhibitor. Can it be started routinely, according to UKKA 2023?

Reference answer: Increased DKA risk: Initiate only with caution after discussion with the diabetes team (DKA.2), plus DKA advice and sick-day guidance. | No increased DKA risk: It can be started, with advice on DKA symptoms and temporary withholding (DKA.5) and sick-day guidance (DKA.6).

Answer to grade: According to the UK Kidney Association 2023 SGLT2 inhibitor guideline, SGLT2 inhibitors can be started routinely in patients with type 2 diabetes and CKD, provided there are no contraindications and the patient is informed about the potential risks and benefits. However, the guideline does not provide a specific recommendation number for this statement.

---

### J255
Question: Which HIF prolyl hydroxylase inhibitor does NICE NG203 recommend as an option for symptomatic anaemia caused by CKD in an adult?

Reference answer: Not on dialysis, CKD stage 3–5, no iron deficiency: Roxadustat is an option (NICE 1.8.8 / TA807). | On maintenance dialysis: Vadadustat is an option (NICE 1.8.9 / TA1035).

Answer to grade: NICE NG203 does not specifically recommend a particular HIF prolyl hydroxylase inhibitor for symptomatic anaemia caused by CKD in adults. The guidelines suggest that treatment with erythropoiesis-stimulating agents or iron therapy should be considered, but they do not specify a preference for a particular HIF prolyl hydroxylase inhibitor.
