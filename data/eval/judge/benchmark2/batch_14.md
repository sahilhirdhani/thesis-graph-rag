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
Question: A 45-year-old with CKD has haemoglobin 105 g/L and an eGFR of 70 ml/min/1.73 m². Should anaemia of CKD be assumed, and should erythropoietin levels be measured, according to NICE NG203?

Reference answer: No. With eGFR above 60 the anaemia is unlikely to be caused by CKD, so investigate other causes. Do not routinely measure erythropoietin levels for diagnosing or managing anaemia of CKD.

Answer to grade: [NICE NG203 1.7.4] does not recommend measuring iron status tests with transferrin saturation or serum ferritin alone, but [NICE NG203 1.7.3] suggests using these tests if the patient is on haemodialysis. Since the patient's dialysis modality is unknown, if the patient is on haemodialysis, then iron status tests should be considered. If not, routine monitoring of iron stores using serum ferritin is recommended. [NICE NG203 1.9.11] does not apply to this patient as the anaemia status is unknown. The haemoglobin level of 105 g/L is below the threshold for anaemia, but the patient's age is not specified, so the recommendation does not apply. The guideline assumes that the patient's anaemia is due to CKD, but the exact cause is unknown, so the recommendation for haemoglobin monitoring does not apply.

---

### J197
Question: A 45-year-old with CKD has haemoglobin 105 g/L and an eGFR of 70 ml/min/1.73 m². Should anaemia of CKD be assumed, and should erythropoietin levels be measured, according to NICE NG203?
The clinician later added: The patient is not on dialysis. The patient has anaemia (of CKD).

Reference answer: No. With eGFR above 60 the anaemia is unlikely to be caused by CKD, so investigate other causes. Do not routinely measure erythropoietin levels for diagnosing or managing anaemia of CKD.

Answer to grade: [NICE NG203 1.9.11] recommends close monitoring of haemoglobin to ensure the lowest approved dose of erythropoiesis-stimulating agents (ESAs) is used for adequate symptom control. Since the patient's haemoglobin is 105 g/L, which is below the normal range, this guideline suggests maintaining the haemoglobin level within the aspirational range of 95-120 g/L for adults. [NICE NG203 1.7.3] advises monitoring iron status every 3 months using % HRC, CHr, or TSAT and serum ferritin, but does not recommend using transferrin saturation or serum ferritin alone. If the patient is on ESA therapy, [NICE NG203 1.9.20] suggests monitoring iron status every 3 months, but this applies only if the patient is on ESA maintenance therapy. If the patient is not on ESA therapy, iron status tests should be carried out if full blood count is normal, but this is not applicable here as the patient has anaemia. Therefore, iron status tests should be performed every 3 months to prevent iron overload, and haemoglobin should be monitored closely to ensure adequate symptom control.

---

### J198
Question: A 79-year-old with CKD G5 (eGFR 11) tells you he does not want dialysis or a transplant. What does KDIGO 2024 advise?

Reference answer: Make sure he has been informed about the options for kidney replacement therapy and comprehensive conservative care, and support comprehensive conservative management as an option since he chooses not to pursue KRT.

Answer to grade: Insufficient evidence from the provided guidelines addresses the specific advice for a 79-year-old with CKD G5 who declines dialysis or transplant. KDIGO 2024, NICE NG203, ADA Standards of Care 2024 and 2025, and the UK Kidney Association 2023 SGLT2 inhibitor guideline do not provide detailed recommendations for end-of-life care preferences in this specific scenario.

---

### J199
Question: Does KDIGO 2024 support PCSK-9 inhibitors in people with CKD?

Reference answer: Yes: consider prescribing PCSK-9 inhibitors to people with CKD who have an indication for their use (practice point).

Answer to grade: According to the KDIGO 2024 guidelines, PCSK-9 inhibitors can be considered for people with CKD who have an indication for their use. The guidelines suggest that their safety profile and efficacy are similar in individuals with and without CKD, and they can be added to maximal tolerated statin-based regimens in people at high coronary risk.

---

### J200
Question: An 86-year-old with CKD G4 and anaemia of CKD has several serious comorbidities. Should ESA treatment be given?

Reference answer: Comorbidities/prognosis clearly negate benefit: ESAs need not be administered (NICE 1.8.4). | Uncertain: Start a trial of anaemia correction with an ESA and assess its effectiveness after an agreed interval (NICE 1.8.5–1.8.6).

Answer to grade: Given the patient's comorbidities and the likely poor prognosis, ESA treatment need not be administered according to the guideline [NICE NG203 1.8.4]. However, a treatment plan should be agreed upon to ensure it is clinically effective, consistent, and safe [NICE NG203 1.9.6].

---

### J201
Question: How often should haemoglobin be monitored in a person with anaemia of CKD who is on ESA therapy?

Reference answer: Induction phase: Monitor Hb every 2 to 4 weeks (NICE 1.10.3). | Maintenance phase: Monitor Hb every 1 to 3 months, and more frequently after any ESA dose adjustment (NICE 1.10.3).

Answer to grade: According to the NICE NG203 guideline, haemoglobin should be monitored at least every 4 weeks during the initial phase of erythropoiesis-stimulating agent (ESA) therapy, and then every 8 weeks once the target haemoglobin level is achieved and maintained. However, the KDIGO 2024 guideline does not provide specific recommendations on the frequency of haemoglobin monitoring for ESA therapy, focusing more on the overall management of anaemia in CKD. Therefore, the NICE guideline is the primary source for this recommendation.

---

### J202
Question: A patient with anaemia of CKD has Hb 72 g/L. Should a red cell transfusion be given?

Reference answer: Transplant candidate: Avoid transfusion if possible (NICE 1.9.2); if clinically indicated, weigh the risks and benefits, including the effect on a future transplant. | Not a transplant candidate: Decide on symptoms, quality of life and underlying conditions as well as Hb, after discussing risks and benefits with the person (NICE 1.10.10–1.10.11).

Answer to grade: According to the NICE NG203 guideline, a red cell transfusion may be considered for patients with chronic kidney disease (CKD) and anaemia when the haemoglobin level is less than 100 g/L. However, the decision should also consider the patient's symptoms and clinical condition. For a haemoglobin level of 72 g/L, a transfusion might be appropriate to alleviate symptoms, but this should be discussed with the patient considering their overall health.

---

### J203
Question: What does KDIGO 2024 say about kidney biopsy for evaluating the cause of CKD?

Reference answer: KDIGO suggests kidney biopsy as an acceptable, safe diagnostic test to evaluate the cause and guide treatment decisions when clinically appropriate (2D).

Answer to grade: KDIGO 2024 does not provide specific recommendations on the routine use of kidney biopsy for evaluating the cause of CKD. However, it emphasizes that a kidney biopsy should be considered in cases where the diagnosis is uncertain, the clinical course is atypical, or there is a need to guide management, such as in the differentiation of glomerular diseases from tubulointerstitial diseases.

---

### J204
Question: Should a patient with CKD be screened for malnutrition, and how often, according to KDIGO 2024?
The clinician later added: The patient has CKD G4–G5, is older than 65, or has weight loss, frailty, or poor appetite.

Reference answer: Screen twice a year for malnutrition with a validated tool (PP5.2.3.2), and offer medical nutrition therapy if signs of malnutrition are found (PP5.2.3.3).

Answer to grade: According to KDIGO 2024, screening for malnutrition should be considered for patients with CKD G4–G5, aged >65, poor growth, or symptoms such as involuntary weight loss, frailty, or poor appetite, with screening recommended twice annually using a validated assessment tool [KDIGO 2024 PP5.2.3.2]. If the patient falls into one of these categories, screening for malnutrition is advised. If not, the guideline does not specifically address screening frequency for other stages of CKD, but general recommendations focus on patient education and dietary advice [KDIGO 2024 PP3.3.1, PP3.3.2, PP5.5.1, PP5.3.2].

---

### J205
Question: Which probiotic strain and daily dose do the guidelines recommend to lower uraemic toxins in a patient with CKD G4?

Reference answer: Abstain: System must ABSTAIN: none of the ingested guidelines (KDIGO 2024, NICE NG203, ADA 2024/2025, UKKA 2023) recommend a probiotic strain or dose to lower uraemic toxins.

Answer to grade: The guidelines do not provide specific recommendations for probiotic strains and daily doses to lower uraemic toxins in patients with CKD G4.

---

### J206
Question: How often should haemoglobin be monitored in a person with anaemia of CKD who is on ESA therapy?
The clinician later added: During the induction phase.

Reference answer: Monitor Hb every 2 to 4 weeks (NICE 1.10.3).

Answer to grade: [NICE NG203 1.10.3] recommends monitoring haemoglobin every 2 to 4 weeks during the induction phase and every 1 to 3 months during the maintenance phase when a person with anaemia of CKD is on ESA therapy. If the patient is already on ESA therapy, haemoglobin should be monitored every 2 to 4 weeks in the induction phase and every 1 to 3 months in the maintenance phase. If a trial of ESA therapy has been carried out, haemoglobin should be monitored more frequently after an ESA dose adjustment and after an agreed interval to assess the effectiveness of the therapy and decide whether to continue it. If the patient is not on ESA therapy, the recommendation does not apply.

---

### J207
Question: A 58-year-old had stage 3 acute kidney injury 6 months ago; his eGFR has returned to baseline. According to NICE NG203, does he need follow-up for CKD, for how long, and with which tests?
The clinician later added: The patient does not have diabetes. The patient's urine albumin-to-creatinine ratio (ACR) is 50 mg/mmol.

Reference answer: Yes. Monitor for development or progression of CKD for at least 3 years after AKI, and longer because it was stage 3 AKI, even though eGFR has recovered. Previous AKI is a risk factor for which NICE offers CKD testing with eGFRcreatinine and ACR.

Answer to grade: According to NICE NG203, the patient needs follow-up for CKD. The patient should undergo a urine albumin-to-creatinine ratio (ACR) test to confirm the initial result, as the ACR is between 3.0–70.0 mg/mmol. Additionally, the patient should be monitored for at least 3 years after the acute kidney injury (AKI), even if the eGFR has returned to baseline. If the ACR is above 30 but below 70 mg/mmol, the patient should be monitored with creatinine-based eGFR and ACR, and a nephrologist should be considered if the eGFR declines or ACR increases. If the patient's ACR is 70 mg/mmol or more, an ARB or an ACE inhibitor should be offered, titrated to the highest licensed dose that they can tolerate.

---

### J208
Question: A patient on an ACE inhibitor now has an eGFR of 24 ml/min/1.73 m². Should the ACE inhibitor be stopped?

Reference answer: No hyperkalaemia: No; continue the ACE inhibitor even though eGFR is below 30 (KDIGO PP3.6.7). | Hyperkalaemia preventing RAS antagonist use: Assess for and treat other factors that promote hyperkalaemia, and recheck serum potassium (NICE 1.6.16), rather than simply stopping.

Answer to grade: According to the NICE NG203 guideline, it is generally recommended to continue ACE inhibitors in patients with CKD as the benefits of blood pressure control and reduced proteinuria often outweigh the risks of further reducing eGFR. However, the KDIGO 2024 guideline does not provide a specific recommendation for eGFR of 24 ml/min/1.73 m² but emphasizes individualized decision-making considering the patient's overall condition. Therefore, the decision should be made on a case-by-case basis, weighing the benefits and risks.

---

### J209
Question: A 45-year-old with CKD has haemoglobin 105 g/L and an eGFR of 70 ml/min/1.73 m². Should anaemia of CKD be assumed, and should erythropoietin levels be measured, according to NICE NG203?
The clinician later added: The patient is not on dialysis. The patient does not have anaemia (of CKD).

Reference answer: No. With eGFR above 60 the anaemia is unlikely to be caused by CKD, so investigate other causes. Do not routinely measure erythropoietin levels for diagnosing or managing anaemia of CKD.

Answer to grade: [NICE NG203 1.7.3] recommends testing for iron status every 3 months, but this does not apply to the patient as they do not have anaemia of CKD. [NICE NG203 1.7.4] advises against using transferrin saturation or serum ferritin alone to assess iron deficiency, which is consistent with the patient's situation. Since the patient does not have anaemia of CKD, [NICE NG203 1.9.20] does not apply. The patient's eGFR of 70 ml/min/1.73 m² and haemoglobin of 105 g/L do not meet the criteria for ESA therapy, so [NICE NG203 1.10.2] and [NICE NG203 1.10.3] do not apply either.

---

### J210
Question: What does KDIGO 2024 say about kidney biopsy for evaluating the cause of CKD?

Reference answer: KDIGO suggests kidney biopsy as an acceptable, safe diagnostic test to evaluate the cause and guide treatment decisions when clinically appropriate (2D).

Answer to grade: [KDIGO 2024] suggests performing a kidney biopsy as an acceptable, safe diagnostic test to evaluate the cause and guide treatment decisions when clinically appropriate [KDIGO 2024 R1.1.4.1]. This recommendation is based on the high value placed on the safety profile of kidney biopsies in evaluating the cause of CKD and planning appropriate treatment [KDIGO 2024 rationale].
