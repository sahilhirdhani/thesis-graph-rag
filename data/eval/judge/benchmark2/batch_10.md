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
Question: Should a patient with CKD be advised to limit potassium-rich foods?
The clinician later added: The patient has CKD G3–G5 with a history of hyperkalaemia.

Reference answer: Yes: advise limiting foods rich in bioavailable potassium, such as processed foods (KDIGO PP3.11.5.2).

Answer to grade: [NICE NG203 1.4.7] advises offering dietary advice about potassium intake appropriate to the severity of CKD. If the patient has CKD G3a, G3b, G4, or G5 and a history of hyperkalemia or is during a disease period where hyperkalemia risk is a concern, [KDIGO 2024 PP3.11.5.2] recommends advising on limiting the intake of foods rich in bioavailable potassium, such as processed foods. If the patient has emergent hyperkalemia, [KDIGO 2024 PP3.11.5.1] suggests an individualized approach including dietary and pharmacologic interventions. Otherwise, the general recommendation is to offer dietary advice appropriate to the severity of CKD.

---

### J137
Question: An adult with CKD G4 (eGFR 22) had vitamin D deficiency, which has now been corrected, but symptoms of CKD–mineral and bone disorder persist. According to NICE NG203, what should be offered and what monitoring is needed?
The clinician later added: The patient has never had acute kidney injury. The patient has type 1 diabetes. The patient's urine albumin-to-creatinine ratio (ACR) is 50 mg/mmol.

Reference answer: Offer alfacalcidol or calcitriol (GFR below 30, deficiency corrected, symptoms persisting), and monitor serum calcium and phosphate while the person takes it.

Answer to grade: According to NICE NG203, bone-mineral tests (calcium, phosphate, PTH, vitamin D) should be tested in this patient due to their CKD G4 status. Vitamin D supplements should not be routinely offered to manage or prevent CKD-mineral and bone disorders. If the patient's symptoms persist, alfacalcidol or calcitriol may be considered, but only if the patient's vitamin D deficiency has been corrected and symptoms persist. Monitoring of serum calcium and phosphate concentrations is recommended if the patient is receiving alfacalcidol or calcitriol supplements. Additionally, bone-mineral tests should be assessed at every routine clinical review to monitor phosphate control.

---

### J138
Question: An adult with anaemia of CKD who is receiving ESA therapy and is not on haemodialysis is found to be iron deficient; there is no contraindication to intravenous iron. Per NICE NG203, which iron route and regimen should be offered?
The clinician later added: The patient's serum ferritin is 400 micrograms/L. The patient has anaemia (of CKD).

Reference answer: Offer intravenous iron (oral iron only if IV iron is contraindicated or the person declines it after discussion). Because she is not on haemodialysis, consider high-dose, low-frequency IV iron (at most 2 infusions of at least 500 mg each), taking into account preferences, costs and resuscitation facilities.

Answer to grade: Based on the NICE NG203 guidelines, for this patient with anaemia of CKD who is receiving ESA therapy and is iron deficient, the recommendation is to offer intravenous iron therapy. The patient's serum ferritin level of 400 micrograms/L is below the threshold of 800 micrograms/L, and they are not on haemodialysis. Therefore, the guideline [NICE NG203 1.9.23] recommends offering intravenous iron therapy to adults with anaemia of CKD who are iron deficient and receiving ESA therapy. The text states: 'Offer iron therapy to adults, children and young people with anaemia of CKD who are iron deficient and who are receiving ESA therapy. For adults and young people, offer intravenous iron therapy.'

---

### J139
Question: An adult with anaemia of CKD who is receiving ESA therapy and is not on haemodialysis is found to be iron deficient; there is no contraindication to intravenous iron. Per NICE NG203, which iron route and regimen should be offered?
The clinician later added: The patient's serum ferritin is 960 micrograms/L. The patient has anaemia (of CKD).

Reference answer: Offer intravenous iron (oral iron only if IV iron is contraindicated or the person declines it after discussion). Because she is not on haemodialysis, consider high-dose, low-frequency IV iron (at most 2 infusions of at least 500 mg each), taking into account preferences, costs and resuscitation facilities.

Answer to grade: [NICE NG203 1.9.23] recommends starting intravenous iron therapy for the patient, as they are an adult with anaemia of CKD, are iron deficient, are receiving ESA therapy, and are not on haemodialysis. [NICE NG203 1.8.2] advises to reduce the dose of iron therapy when the serum ferritin level reaches 500 µg/L, but the patient's ferritin level is 960 µg/L, which is above the threshold for dose reduction. Therefore, the focus should be on maintaining the dose and monitoring the ferritin level. If the patient's ferritin level is not reduced, the recommendation to reduce the dose does not apply. [NICE NG203 1.9.25] suggests considering high-dose low-frequency IV iron for iron repletion, but this is only applicable if IV iron is being offered for iron repletion, which is the case here. [NICE NG203 1.9.24] advises offering oral iron therapy only if IV iron is contraindicated or the patient declines IV iron, but since the patient is not on haemodialysis, IV iron is the preferred route. If the patient's ferritin level were below 500 µg/L, [NICE NG203 1.9.19] would recommend offering maintenance iron once the patient is iron replete, but this does not apply to the current situation.

---

### J140
Question: According to UKKA 2023, what should people taking an SGLT2 inhibitor be told about Fournier's gangrene?

Reference answer: Following the MHRA warning, counsel everyone on the symptoms of Fournier's gangrene, and advise them to stop the SGLT2 inhibitor and seek urgent help if such symptoms develop.

Answer to grade: Insufficient evidence from the provided guidelines addresses the specific recommendation for people taking SGLT2 inhibitors regarding Fournier's gangrene. However, KDIGO 2024 and NICE NG203 emphasize the need for healthcare providers to be aware of the increased risk of genital infections and amputations associated with SGLT2 inhibitors, which may include Fournier's gangrene, and to monitor patients accordingly.

---

### J141
Question: An 86-year-old with CKD G4 and anaemia of CKD has several serious comorbidities. Should ESA treatment be given?

Reference answer: Comorbidities/prognosis clearly negate benefit: ESAs need not be administered (NICE 1.8.4). | Uncertain: Start a trial of anaemia correction with an ESA and assess its effectiveness after an agreed interval (NICE 1.8.5–1.8.6).

Answer to grade: According to the NICE NG203 guideline, ESA treatment is generally not recommended for patients with chronic kidney disease (CKD) stage 4 or 5 who are not on dialysis, especially if they have comorbidities that could complicate treatment. However, the decision should be individualized, considering the patient's overall health status and preferences. The KDIGO 2024 guideline also suggests a cautious approach to ESA use in older adults with CKD, emphasizing the need to balance potential benefits against risks.

---

### J142
Question: A patient with CKD G3a has just had a first episode of gout. How should the flare be treated, and should uric acid–lowering therapy be started?
The clinician later added: The uric acid level is <= 9 mg/dl.

Reference answer: Treat the flare with low-dose colchicine or glucocorticoids rather than NSAIDs. Urate-lowering therapy is less clearly indicated, so address the precipitant (PP3.14.1 emphasises the other situations).

Answer to grade: [KDIGO 2024 PP3.14.3, p.46] For the acute flare of gout, low-dose colchicine or intra-articular/oral glucocorticoids are preferable to nonsteroidal anti-inflammatory drugs (NSAIDs). [UKKA 2023 implementation.hypoglycaemia.4] Since the patient's condition does not involve starting an SGLT-2 inhibitor, this guideline does not apply. [KDIGO 2024 PP3.14.1, p.46] Considering the patient has CKD G3a and this is their first episode of gout, uric acid–lowering therapy should be considered, particularly if there is no avoidable precipitant or the serum uric acid concentration is >9 mg/dl [535 mmol/l].

---

### J143
Question: A patient on an ACE inhibitor now has an eGFR of 24 ml/min/1.73 m². Should the ACE inhibitor be stopped?
The clinician later added: There is no hyperkalaemia.

Reference answer: No; continue the ACE inhibitor even though eGFR is below 30 (KDIGO PP3.6.7).

Answer to grade: Given the patient's eGFR of 24 ml/min/1.73 m² and the absence of hyperkalaemia, the guidelines recommend continuing the ACE inhibitor. Specifically, [KDIGO 2024 PP3.6.1] and [KDIGO 2024 PP3.6.7] both support continuing the ACE inhibitor, as the patient's eGFR is below 30 ml/min/1.73 m² and there is no hyperkalaemia. However, if the serum potassium level were to rise above 5.0 mmol/L, [NICE NG203 1.6.18] suggests stopping the ACE inhibitor after other hyperkalaemia-promoting medicines have been stopped. The creatinine rise percentage is not known, so the decision to continue the ACE inhibitor would depend on whether the creatinine level increases by more than 30% within 4 weeks of starting or a dose increase, as per [KDIGO 2024 PP3.6.4].

---

### J144
Question: What does KDIGO 2024 advise about over-the-counter medicines and herbal remedies in people with CKD?

Reference answer: Review and limit the use of over-the-counter medicines and dietary or herbal remedies that may be harmful for people with CKD.

Answer to grade: [KDIGO 2024 PP4.1.3] advises to avoid or do not use nephrotoxic drugs, including over-the-counter medicines and dietary or herbal remedies that may be harmful for people with CKD. [KDIGO 2024 PP4.1.1] emphasizes the need to consider the benefits versus potential harms when prescribing potentially nephrotoxic medications. If the patient has any specific over-the-counter medicines or herbal remedies, these should be reviewed and limited as necessary. If the patient is already taking such medications, the benefits versus potential harms should be reassessed.

---

### J145
Question: A 45-year-old with CKD has haemoglobin 105 g/L and an eGFR of 70 ml/min/1.73 m². Should anaemia of CKD be assumed, and should erythropoietin levels be measured, according to NICE NG203?

Reference answer: No. With eGFR above 60 the anaemia is unlikely to be caused by CKD, so investigate other causes. Do not routinely measure erythropoietin levels for diagnosing or managing anaemia of CKD.

Answer to grade: Insufficient evidence is provided to definitively state whether anaemia of CKD should be assumed in this patient with an eGFR of 70 ml/min/1.73 m². The guideline suggests that at this eGFR level, other causes of anaemia should be investigated, but it does not provide a clear threshold for assuming CKD-related anaemia. Additionally, the guideline does not recommend measuring erythropoietin levels for the diagnosis or management of anaemia in people with CKD, but this may be context-dependent and not all causes of anaemia have been ruled out. More research is needed to establish specific eGFR thresholds for attributing anaemia to CKD.

---

### J146
Question: Does KDIGO 2024 support PCSK-9 inhibitors in people with CKD?

Reference answer: Yes: consider prescribing PCSK-9 inhibitors to people with CKD who have an indication for their use (practice point).

Answer to grade: Insufficient evidence is available in the KDIGO 2024 guidelines to support the use of PCSK-9 inhibitors in people with chronic kidney disease. The guidelines do not provide specific recommendations for PCSK-9 inhibitors in this population.

---

### J147
Question: An adult with CKD has persistent invisible haematuria. What follow-up does NICE NG203 recommend?

Reference answer: No proteinuria: Investigate for urinary tract malignancy if in an appropriate age group, and follow up annually with repeat haematuria, ACR, GFR and BP testing while the haematuria persists (1.1.18–1.1.19). | With proteinuria: Investigate for urinary tract malignancy in appropriate age groups (1.1.18); the annual haematuria-only follow-up pathway does not apply.

Answer to grade: [NICE NG203 1.2.5] recommends offering a renal ultrasound scan to adults with CKD who have persistent invisible haematuria. If the patient has persistent invisible haematuria, a renal ultrasound should be performed. If the haematuria is not persistent, NICE suggests annual follow-up with repeat testing for haematuria, proteinuria, GFR, and blood pressure monitoring as long as the haematuria persists.

---

### J148
Question: An adult with CKD has osteoporosis. Can a bisphosphonate be offered?

Reference answer: eGFR >= 30: Offer bisphosphonates if indicated for osteoporosis (NICE 1.12.3). | eGFR < 30: NICE NG203's bisphosphonate recommendation covers only GFR 30 or above; it does not recommend them at G4–G5, so seek specialist advice.

Answer to grade: Insufficient evidence from the provided guidelines addresses the specific interaction between bisphosphonate use in adults with CKD and osteoporosis. Guidelines for CKD management, such as KDIGO 2024 and NICE NG203, do not provide specific recommendations on bisphosphonate use in this context.

---

### J149
Question: How much physical activity should a person with CKD G3 be encouraged to do, according to KDIGO 2024?

Reference answer: Child: Encourage at least 60 minutes of physical activity daily (WHO level) and a healthy weight (PP3.2.2.5). | Adult: Encourage physical activity compatible with cardiovascular health, tolerance and frailty, an optimal BMI, and not using tobacco (PP3.2.1).

Answer to grade: According to KDIGO 2024, people with CKD G3 should avoid sedentary behavior [KDIGO 2024 PP3.2.2.2]. They should also be advised to undertake moderate-intensity physical activity for a cumulative duration of at least 150 minutes per week, or to a level compatible with their cardiovascular and physical tolerance [KDIGO 2024 R3.2.2.1]. If the patient has a higher risk of falls, healthcare providers should provide advice on the intensity of physical activity and the type of exercises [KDIGO 2024 PP3.2.2.3].

---

### J150
Question: How much physical activity should a person with CKD G3 be encouraged to do, according to KDIGO 2024?
The clinician later added: The patient is an adult.

Reference answer: Encourage physical activity compatible with cardiovascular health, tolerance and frailty, an optimal BMI, and not using tobacco (PP3.2.1).

Answer to grade: [KDIGO 2024 PP3.2.2.2] advises avoiding sedentary behavior for the patient with CKD G3. [KDIGO 2024 R3.2.2.1] recommends engaging in moderate-intensity physical activity for at least 150 minutes per week, or as tolerated. [KDIGO 2024 PP3.2.1] encourages physical activity compatible with cardiovascular health, tolerance, and level of frailty. If the patient has a higher risk of falls, [KDIGO 2024 PP3.2.2.3] suggests providing advice on the intensity and type of exercises, but this does not apply to this patient as fall risk is unknown. The patient should avoid sedentary behavior and engage in moderate-intensity physical activity for at least 150 minutes per week, or as tolerated, and the activity should be compatible with their cardiovascular health, tolerance, and level of frailty.
