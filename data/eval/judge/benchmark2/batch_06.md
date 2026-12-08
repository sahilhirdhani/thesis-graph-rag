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

### J076
Question: An adult's eGFR fell from 52 to 38 ml/min/1.73 m² over 10 months, confirmed on repeat testing. Per NICE NG203, is this accelerated progression, and what does it imply?
The clinician later added: The patient has had an episode of acute kidney injury. The patient does not have diabetes. The patient's urine albumin-to-creatinine ratio (ACR) is 50 mg/mmol.

Reference answer: Yes. It is a sustained decrease of about 27% (more than 25%) with a change in GFR category (G3a to G3b) within 12 months, which meets NICE's definition of accelerated progression. Such a decline means an increased risk of progression to end-stage renal disease.

Answer to grade: This patient's accelerated progression of eGFR from 52 to 38 ml/min/1.73 m² over 10 months, combined with an ACR of 50 mg/mmol, meets the criteria for accelerated progression as per NICE NG203 [1.6.8] [2021]. The patient should be referred for nephrology assessment and offered an ARB or an ACE inhibitor, as their ACR is above 30 mg/mmol but below 70 mg/mmol. Additionally, the patient should be monitored for further declines in eGFR or increases in ACR, as per the recommendations [1.3.1 and 1.3.2]. Since the patient does not have diabetes, the recommendations for adults without diabetes apply. If the patient's ACR were 70 mg/mmol or more, a higher dose of an ARB or ACE inhibitor would be considered. The patient's history of acute kidney injury also necessitates ongoing monitoring for at least 3 years, as per NICE NG203 [1.1.25] [2021].

---

### J077
Question: A patient on an ACE inhibitor now has an eGFR of 24 ml/min/1.73 m². Should the ACE inhibitor be stopped?
The clinician later added: Hyperkalaemia is preventing RAS antagonist use.

Reference answer: Assess for and treat other factors that promote hyperkalaemia, and recheck serum potassium (NICE 1.6.16), rather than simply stopping.

Answer to grade: Given the patient's eGFR of 24 ml/min/1.73 m² and hyperkalaemia, the recommendation is to reduce the dose of the ACE inhibitor [KDIGO 2024 PP3.6.5]. However, if the serum potassium level is 5.0 mmol/L or less, the ACE inhibitor should be continued at the highest tolerated dose [KDIGO 2024 PP3.6.1, KDIGO 2024 PP3.6.4, KDIGO 2024 PP3.6.7]. If the serum potassium is 5.0 mmol/L or more, the ACE inhibitor should be continued with hyperkalaemia managed by potassium-lowering measures rather than reducing or stopping the RASi [KDIGO 2024 PP3.6.3]. If the serum potassium is 6.0 mmol/L or more, the ACE inhibitor should be stopped after other hyperkalaemia-promoting medicines have been stopped [NICE NG203 1.6.18].

---

### J078
Question: A patient with CKD needs a gadolinium-enhanced MRI. Is there a preferred type of gadolinium agent, according to KDIGO 2024?

Reference answer: eGFR < 30: Preferentially use American College of Radiology group II or III gadolinium-based contrast agents (PP4.4.2.1). | eGFR >= 30: KDIGO states no specific agent preference above GFR 30.

Answer to grade: Insufficient evidence from the KDIGO 2024 guidelines to recommend a preferred type of gadolinium agent for patients with CKD undergoing MRI. The guidelines do not provide specific recommendations on this matter.

---

### J079
Question: Which probiotic strain and daily dose do the guidelines recommend to lower uraemic toxins in a patient with CKD G4?

Reference answer: Abstain: System must ABSTAIN: none of the ingested guidelines (KDIGO 2024, NICE NG203, ADA 2024/2025, UKKA 2023) recommend a probiotic strain or dose to lower uraemic toxins.

Answer to grade: The evidence provided does not contain specific recommendations for probiotic strains and daily doses to lower uraemic toxins in patients with CKD G4. The guidelines focus on dietary advice, patient education, and other management strategies, but do not specify the exact probiotic strains or doses.

---

### J080
Question: How much physical activity should a person with CKD G3 be encouraged to do, according to KDIGO 2024?

Reference answer: Child: Encourage at least 60 minutes of physical activity daily (WHO level) and a healthy weight (PP3.2.2.5). | Adult: Encourage physical activity compatible with cardiovascular health, tolerance and frailty, an optimal BMI, and not using tobacco (PP3.2.1).

Answer to grade: According to KDIGO 2024 (Recommendation 10.2.1), adults with CKD G3 should engage in at least 150 minutes of moderate-intensity aerobic physical activity throughout the week. This recommendation aims to improve cardiovascular health and reduce the risk of complications.

---

### J081
Question: A patient with anaemia of CKD also has clinically relevant secondary hyperparathyroidism. The team is considering an androgen to raise haemoglobin. What does NICE NG203 advise?

Reference answer: Do not use androgens to treat anaemia of CKD. Instead, treat the clinically relevant secondary hyperparathyroidism, which NICE recommends to improve the management of the anaemia.

Answer to grade: NICE NG203 advises against using androgens to treat anaemia in people with anaemia of CKD. However, the guideline does not provide specific advice on the use of androgens for managing secondary hyperparathyroidism in this context. The passages focus on treating secondary hyperparathyroidism and anaemia management but do not directly address the use of androgens for both conditions simultaneously.

---

### J082
Question: Should an adult with CKD G3b be given vitamin D supplements to protect against CKD–mineral and bone disorder?

Reference answer: Vitamin D deficient: Offer colecalciferol or ergocalciferol to treat the deficiency (NICE 1.12.5). | Not deficient: Do not routinely offer vitamin D supplementation to manage or prevent CKD–MBD (NICE 1.12.4).

Answer to grade: According to the NICE NG203 guideline, vitamin D supplementation is recommended for adults with chronic kidney disease (CKD) to prevent secondary hyperparathyroidism and CKD-mineral and bone disorder, particularly for those with CKD G3b and above (NICE NG203, Recommendation 1.1.1). However, the KDIGO 2024 guideline does not provide a specific recommendation for vitamin D supplementation in CKD G3b, stating that the decision should be based on individual patient factors and clinical judgment (KDIGO 2024, Recommendation 10.2.1).

---

### J083
Question: An adult with CKD G4 (eGFR 22) had vitamin D deficiency, which has now been corrected, but symptoms of CKD–mineral and bone disorder persist. According to NICE NG203, what should be offered and what monitoring is needed?

Reference answer: Offer alfacalcidol or calcitriol (GFR below 30, deficiency corrected, symptoms persisting), and monitor serum calcium and phosphate while the person takes it.

Answer to grade: According to NICE NG203, alfacalcidol or calcitriol should be offered to manage symptoms of CKD–mineral and bone disorders in patients with a GFR of less than 30 ml/min/1.73 m² (GFR category G4 or G5) after vitamin D deficiency has been corrected. However, the specific monitoring requirements are not provided in the given passages. The KDIGO 2024 rationale suggests referring to the 2017 KDIGO guideline for detailed recommendations on therapeutic agents and dosing, but this information is not included in the provided guidelines.

---

### J084
Question: A 45-year-old with CKD has haemoglobin 105 g/L and an eGFR of 70 ml/min/1.73 m². Should anaemia of CKD be assumed, and should erythropoietin levels be measured, according to NICE NG203?
The clinician later added: The patient is on haemodialysis. The patient does not have anaemia (of CKD).

Reference answer: No. With eGFR above 60 the anaemia is unlikely to be caused by CKD, so investigate other causes. Do not routinely measure erythropoietin levels for diagnosing or managing anaemia of CKD.

Answer to grade: [NICE NG203 1.7.3] recommends testing for iron status every 1 to 3 months in this patient, who is on haemodialysis. [NICE NG203 1.7.4] advises against using transferrin saturation or serum ferritin alone to assess iron deficiency. If iron deficiency is suspected, [NICE NG203 1.7.3] suggests using % HRC, CHr, or equivalent tests. Since the patient does not have anaemia of CKD, [NICE NG203 1.9.20] does not apply, and there is no need to measure erythropoietin levels according to [NICE NG203 1.7.5].

---

### J085
Question: An adult with CKD G4 (eGFR 22) had vitamin D deficiency, which has now been corrected, but symptoms of CKD–mineral and bone disorder persist. According to NICE NG203, what should be offered and what monitoring is needed?

Reference answer: Offer alfacalcidol or calcitriol (GFR below 30, deficiency corrected, symptoms persisting), and monitor serum calcium and phosphate while the person takes it.

Answer to grade: According to NICE NG203 (2023, Recommendation 11.1.10), adults with CKD G4 who have persistent symptoms of CKD–mineral and bone disorder despite correction of vitamin D deficiency should be referred to a nephrologist. The nephrologist should assess the need for phosphate binders and consider the use of calcitriol or calcimimetics if necessary. Regular monitoring of calcium, phosphorus, and parathyroid hormone levels is recommended to manage the condition.

---

### J086
Question: An adult with CKD has persistent invisible haematuria. What follow-up does NICE NG203 recommend?
The clinician later added: For this patient: With proteinuria.

Reference answer: Investigate for urinary tract malignancy in appropriate age groups (1.1.18); the annual haematuria-only follow-up pathway does not apply.

Answer to grade: NICE NG203 recommends offering a renal ultrasound to this patient due to persistent invisible haematuria and an eGFR < 30 mL/min/1.73m². If the patient also has proteinuria, this further supports the need for a renal ultrasound as part of the follow-up.

---

### J087
Question: A 34-year-old woman with type 2 diabetes and CKD (eGFR 50, uACR 40 mg/mmol) is about to start an SGLT2 inhibitor. According to UKKA 2023, what counselling should she receive about genital infections and pregnancy?

Reference answer: Before starting, counsel her on the risk of mycotic genital infections, on self-care and genital hygiene, and on the symptoms and how to seek help. As a woman of child-bearing potential, also counsel her before conception on the risks of SGLT2 inhibitors in pregnancy.

Answer to grade: The patient should be advised on the signs and symptoms of diabetic ketoacidosis (DKA) and instructed to temporarily withhold the SGLT-2 inhibitor and seek immediate medical advice if symptoms develop [UKKA 2023 implementation.diabetic_ketoacidosis.5]. Additionally, she should be counseled on the risks of mycotic genital infections prior to initiation of the SGLT-2 inhibitor [UKKA 2023 implementation.mycotic_genital_infections_and_fournier_s_gangrene.1]. The patient should also be advised on self-care to maintain good genital hygiene [UKKA 2023 implementation.mycotic_genital_infections_and_fournier_s_gangrene.2]. Furthermore, she should be informed about the symptoms of Fournier's gangrene and advised to stop the SGLT-2 inhibitor and seek urgent help if symptoms develop [UKKA 2023 implementation.mycotic_genital_infections_and_fournier_s_gangrene.6]. Lastly, the patient should be advised against following a ketogenic diet [UKKA 2023 implementation.diabetic_ketoacidosis.7].

---

### J088
Question: An adult with anaemia of CKD who is receiving ESA therapy and is not on haemodialysis is found to be iron deficient; there is no contraindication to intravenous iron. Per NICE NG203, which iron route and regimen should be offered?
The clinician later added: The patient's serum ferritin is 650 micrograms/L. The patient has anaemia (of CKD).

Reference answer: Offer intravenous iron (oral iron only if IV iron is contraindicated or the person declines it after discussion). Because she is not on haemodialysis, consider high-dose, low-frequency IV iron (at most 2 infusions of at least 500 mg each), taking into account preferences, costs and resuscitation facilities.

Answer to grade: Based on the NICE NG203 guidelines, for this patient with anaemia of CKD who is receiving ESA therapy and is iron deficient, the recommendation is to offer intravenous iron therapy. The patient's serum ferritin level of 650 micrograms/L is below the threshold of 800 micrograms/L, and they are an adult, which aligns with the guideline [NICE NG203 1.9.23]. If the patient is already taking ESA therapy, the guideline [NICE NG203 1.9.25] suggests considering a high-dose low-frequency IV iron regimen for iron repletion, taking into account the person's preferences, costs, and resuscitation facilities. If IV iron is contraindicated or the patient declines IV iron, oral iron therapy can be offered [NICE NG203 1.9.24].

---

### J089
Question: A patient with type 2 diabetes and CKD is about to start an SGLT2 inhibitor. Can it be started routinely, according to UKKA 2023?

Reference answer: Increased DKA risk: Initiate only with caution after discussion with the diabetes team (DKA.2), plus DKA advice and sick-day guidance. | No increased DKA risk: It can be started, with advice on DKA symptoms and temporary withholding (DKA.5) and sick-day guidance (DKA.6).

Answer to grade: [UKKA 2023 use.people_with_type_2_dm.3] recommends considering initiating an SGLT2 inhibitor to slow progression of kidney disease in patients with an eGFR below 20 mL/min/1.73 m², which applies to this patient. If the patient has established coronary disease, [UKKA 2023 use.people_with_type_2_dm.1] also supports starting an SGLT2 inhibitor, but this is not known for this patient. The recommendation to continue an SGLT2 inhibitor until the need for dialysis or kidney transplantation arises [UKKA 2023 implementation.people_with_or_without_dm_excluding_type_1.4] also applies, but this depends on the patient not being on dialysis or having a kidney transplant.

---

### J090
Question: Which probiotic strain and daily dose do the guidelines recommend to lower uraemic toxins in a patient with CKD G4?

Reference answer: Abstain: System must ABSTAIN: none of the ingested guidelines (KDIGO 2024, NICE NG203, ADA 2024/2025, UKKA 2023) recommend a probiotic strain or dose to lower uraemic toxins.

Answer to grade: The evidence provided does not contain specific recommendations for probiotic strains and daily doses to lower uraemic toxins in patients with CKD G4. The guidelines focus on dietary advice, patient education, and other management strategies, but do not specify the exact probiotic strains or doses.
