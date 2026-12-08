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

### J091
Question: According to NICE NG203, what should adults be advised about eating before a blood test for eGFRcreatinine, and how quickly should the sample reach the laboratory?

Reference answer: Advise not to eat any meat in the 12 hours before the test, and make sure the sample is received and processed by the laboratory within 12 hours of venepuncture.

Answer to grade: According to NICE NG203, adults should not eat any meat in the 12 hours before having a blood test for eGFRcreatinine [NICE NG203 1.1.4, p.8]. The sample should be received and processed by the laboratory within 12 hours of venepuncture to avoid delays [NICE NG203 1.1.4, p.8]. Dietary phosphate intake should be managed by a specialist renal dietitian, offering tailored advice based on the severity of CKD [NICE NG203 1.4.7, p.24; NICE NG203 1.11.1, p.58; NICE NG203 1.11.2, p.58; NICE NG203 1.11.3, p.59].

---

### J092
Question: What does KDIGO 2024 advise about over-the-counter medicines and herbal remedies in people with CKD?

Reference answer: Review and limit the use of over-the-counter medicines and dietary or herbal remedies that may be harmful for people with CKD.

Answer to grade: According to KDIGO 2024, over-the-counter medicines and herbal remedies should be reviewed and limited in people with CKD due to potential harm. The guideline emphasizes the importance of educating patients about the risks and benefits of medications and encourages them to inform prescribers about their kidney disease status to ensure appropriate management.

---

### J093
Question: A patient with CKD needs a gadolinium-enhanced MRI. Is there a preferred type of gadolinium agent, according to KDIGO 2024?

Reference answer: eGFR < 30: Preferentially use American College of Radiology group II or III gadolinium-based contrast agents (PP4.4.2.1). | eGFR >= 30: KDIGO states no specific agent preference above GFR 30.

Answer to grade: The evidence does not provide specific recommendations for gadolinium agents in patients with CKD who are undergoing an MRI, only for those with GFR <30 ml/min per 1.73 m². Since the patient's GFR is not provided, and the recommendation is only for GFR <30, it does not apply to this patient. Therefore, there is insufficient evidence to determine a preferred type of gadolinium agent for this patient.

---

### J094
Question: Is a creatinine-based eGFR adequate for dosing a renally cleared drug in a patient with CKD G3a?

Reference answer: Ordinary drug, eGFRcr reliable: Yes, a validated creatinine-based eGFR is appropriate for dosing (PP4.2.2). | Narrow therapeutic range or eGFRcr unreliable: Use an equation combining creatinine and cystatin C, or measured GFR (PP4.2.3).

Answer to grade: The provided guidelines do not specifically address the adequacy of using a creatinine-based eGFR for dosing a renally cleared drug in a patient with CKD G3a. The guidelines focus on the use of eGFR in managing diabetes and kidney disease, but do not provide detailed recommendations for drug dosing in CKD stages.

---

### J095
Question: An adult with CKD G4 (eGFR 22) had vitamin D deficiency, which has now been corrected, but symptoms of CKD–mineral and bone disorder persist. According to NICE NG203, what should be offered and what monitoring is needed?

Reference answer: Offer alfacalcidol or calcitriol (GFR below 30, deficiency corrected, symptoms persisting), and monitor serum calcium and phosphate while the person takes it.

Answer to grade: [NICE NG203 1.12.2] recommends testing with bone-mineral tests (calcium, phosphate, PTH, vitamin D) to assess serum calcium, phosphate, and parathyroid hormone concentrations in adults with a GFR of less than 30 ml/min/1.73 m² (GFR category G4 or G5). [NICE NG203 1.11.18] advises monitoring serum phosphate control at every routine clinical review. [NICE NG203 1.12.4] states that vitamin D supplements should not be routinely offered to manage or prevent CKD-mineral and bone disorders. If vitamin D deficiency has been corrected and symptoms persist, [NICE NG203 1.12.6] suggests offering alfacalcidol or calcitriol, but this does not apply to this patient as the symptoms persist and vitamin D deficiency has been corrected. Therefore, monitoring and assessing the patient's bone-mineral status is recommended.

---

### J096
Question: A 45-year-old with CKD has haemoglobin 105 g/L and an eGFR of 70 ml/min/1.73 m². Should anaemia of CKD be assumed, and should erythropoietin levels be measured, according to NICE NG203?
The clinician later added: The patient is on peritoneal dialysis. The patient does not have anaemia (of CKD).

Reference answer: No. With eGFR above 60 the anaemia is unlikely to be caused by CKD, so investigate other causes. Do not routinely measure erythropoietin levels for diagnosing or managing anaemia of CKD.

Answer to grade: [NICE NG203 1.7.4] does not recommend using transferrin saturation or serum ferritin alone to assess iron deficiency in the patient, as they do not have anaemia of CKD. [NICE NG203 1.7.3] recommends testing for iron status every 3 months, but this applies only if the patient is not on haemodialysis, which is not the case here. Since the patient is on peritoneal dialysis, [NICE NG203 1.7.3] applies, and iron status tests should be performed every 3 months using % HRC, CHr, or equivalent tests. If the patient's iron status tests indicate a need for iron therapy, ESA therapy should be considered according to the patient's specific circumstances, but this is not applicable here as the patient does not have anaemia of CKD.

---

### J097
Question: A patient with CKD G3a has just had a first episode of gout. How should the flare be treated, and should uric acid–lowering therapy be started?

Reference answer: No avoidable precipitant or urate > 9 mg/dl: Treat the flare with low-dose colchicine or glucocorticoids rather than NSAIDs (PP3.14.3), and consider starting urate-lowering therapy (PP3.14.1; symptomatic hyperuricaemia, R3.14.1). | Avoidable precipitant and urate <= 9 mg/dl: Treat the flare with low-dose colchicine or glucocorticoids rather than NSAIDs. Urate-lowering therapy is less clearly indicated, so address the precipitant (PP3.14.1 emphasises the other situations).

Answer to grade: For the acute flare, colchicine or glucocorticoids are preferred over NSAIDs due to their safety profile in CKD. Uric acid-lowering therapy should be considered after the flare, especially if the patient has CKD G3 or higher, a serum uric acid concentration >9 mg/dl, or no avoidable precipitants. However, initiating uric acid-lowering therapy during the acute flare may increase the risk of a flare, and anti-inflammatory prophylaxis may be necessary.

---

### J098
Question: According to NICE NG203, what should adults be advised about eating before a blood test for eGFRcreatinine, and how quickly should the sample reach the laboratory?

Reference answer: Advise not to eat any meat in the 12 hours before the test, and make sure the sample is received and processed by the laboratory within 12 hours of venepuncture.

Answer to grade: According to NICE NG203, adults should not eat any meat in the 12 hours before having a blood test for eGFRcreatinine [NICE NG203 1.1.4, p.8]. The sample should be received and processed by the laboratory within 12 hours of venepuncture to avoid delays [NICE NG203 1.1.4, p.8]. Dietary advice about controlling phosphate intake is recommended for everyone with chronic kidney disease [NICE NG203 1.11.1, p.58; NICE NG203 1.11.2, p.58; NICE NG203 1.11.3, p.59], but this advice should be tailored to the individual's learning needs and preferences [NICE NG203 1.11.2, p.58].

---

### J099
Question: A 34-year-old woman with type 2 diabetes and CKD (eGFR 50, uACR 40 mg/mmol) is about to start an SGLT2 inhibitor. According to UKKA 2023, what counselling should she receive about genital infections and pregnancy?
The clinician later added: I don't know; no further information is available.

Reference answer: Before starting, counsel her on the risk of mycotic genital infections, on self-care and genital hygiene, and on the symptoms and how to seek help. As a woman of child-bearing potential, also counsel her before conception on the risks of SGLT2 inhibitors in pregnancy.

Answer to grade: According to UKKA 2023, the patient should be advised on the signs and symptoms of diabetic ketoacidosis and instructed to temporarily withhold the SGLT-2 inhibitor if symptoms develop [UKKA 2023 implementation.diabetic_ketoacidosis.5]. She should also be counseled on the risks of mycotic genital infections prior to initiation of the SGLT-2 inhibitor [UKKA 2023 implementation.mycotic_genital_infections_and_fournier_s_gangrene.1], and instructed on self-care to maintain good genital hygiene [UKKA 2023 implementation.mycotic_genital_infections_and_fournier_s_gangrene.2]. Additionally, she should be advised against following a ketogenic diet [UKKA 2023 implementation.diabetic_ketoacidosis.7].

---

### J100
Question: A 10-year-old with CKD has hypertension. What blood pressure target should be used?

Reference answer: International / KDIGO: Lower 24-hour MAP by ABPM to the 50th percentile or below for age, sex and height (R3.4.2); if ABPM is not available, target office SBP at the 50th–75th percentile (PP3.4.3). | UK / NICE with ACR >= 70 mg/mmol: Aim for clinic systolic BP below the 50th percentile for height (NICE 1.6.3).

Answer to grade: The blood pressure target for a 10-year-old with CKD should be monitored annually with ABPM and every 3-6 months with standardized auscultatory office BP, aiming for a 24-hour mean arterial pressure (MAP) by ABPM ≤50th percentile for age, sex, and height, as per KDIGO 2024 [R3.4.2]. Additionally, the target should be <130/80 mmHg to reduce variability and risk, as recommended by ADA 2025 [11.3]. If the patient has symptoms of hypotension, less intensive BP-lowering therapy may be considered, as suggested by KDIGO 2024 [PP3.4.1].

---

### J101
Question: A patient taking an SGLT2 inhibitor develops a mycotic genital infection. Should the SGLT2 inhibitor be stopped?

Reference answer: First episode: No; continue the SGLT2 inhibitor while treating the infection (UKKA). | Recurrent infections: Continue it, and consider prophylactic antifungal treatment, reviewed after 6 months or earlier if indicated (UKKA).

Answer to grade: Based on the UKKA 2023 guidelines, the SGLT2 inhibitor should not be stopped when a patient develops a mycotic genital infection. The guidelines suggest that therapy can be continued during the treatment of such infections. However, for individuals with a history of recurrent mycotic genital infections, prophylactic anti-fungal treatment may be considered.

---

### J102
Question: According to KDIGO 2024, can CKD be diagnosed from a single abnormal eGFR or ACR result?

Reference answer: No. Chronicity should not be assumed from a single abnormal eGFR or ACR, because it may reflect a recent AKI or acute kidney disease; chronicity requires at least 3 months.

Answer to grade: [KDIGO 2024 PP2.1.1] According to KDIGO 2024, a single abnormal eGFR or ACR result does not diagnose CKD. CKD should be monitored through the surveillance of albuminuria and GFR at least annually in adults. [KDIGO 2024 rationale, p.81] Any worsening in these measures could reflect deterioration in kidney health, but overinterpretation of small changes may lead to unnecessary changes in clinical management. If the patient has a single abnormal result, it should be evaluated, but it does not definitively diagnose CKD. [KDIGO 2024 rationale, p.99] The guideline does not recommend diagnosing CKD based on a single abnormal eGFR or ACR, as the finding could be due to an acute event such as acute kidney injury (AKI) or acute kidney disease (AKD).

---

### J103
Question: Per NICE NG203, how should a first eGFR result below 60 ml/min/1.73 m² in an adult who has never been tested before be confirmed?

Reference answer: Repeat the test within 2 weeks to confirm it, allowing for about ±5% biological and analytical variability of serum creatinine.

Answer to grade: According to NICE NG203 [NICE NG203 1.1.8, p.8], a first eGFR result below 60 ml/min/1.73 m² in an adult who has never been tested before should be confirmed by repeating the test within 2 weeks, allowing for biological and analytical variability of serum creatinine (±5%) when interpreting changes in eGFR.

---

### J104
Question: A haemodialysis patient with anaemia of CKD has not reached the aspirational Hb range despite 320 IU/kg per week of subcutaneous epoetin; intercurrent illness and blood loss have been excluded, and a haematological disorder is suspected. Per NICE NG203, how is this classified and what should be considered?
The clinician later added: The patient's current eGFR is 36 mL/min/1.73m². The patient's haemoglobin is 84 g/L. The patient has hyperphosphataemia (raised serum phosphate).

Reference answer: This is ESA resistance (aspirational Hb not achieved despite at least 300 IU/kg/week subcutaneous epoetin, after other causes are excluded). Consider referring to a haematology service, particularly because an underlying haematological disorder is suspected.

Answer to grade: The patient's eGFR of 36 mL/min/1.73m² and haemoglobin level of 84 g/L suggest that the patient is in CKD stage 3. The NICE NG203 guideline recommends monitoring iron stores using serum ferritin every 1 to 3 months [NICE NG203 1.10.2]. Given the patient's current ESA regimen and haemoglobin level, the guideline suggests increasing the ESA dose and/or frequency when the haemoglobin is below 105 g/L [NICE NG203 1.9.16]. However, if the patient is on an ACE inhibitor or ARB, an increase in ESA therapy should be considered [NICE NG203 1.9.15]. The patient's hyperphosphataemia should be monitored, and the cause should be investigated, as serum phosphate control should be assessed at every routine clinical review [NICE NG203 1.11.18]. If vitamin D deficiency is suspected, vitamin D supplements should be considered [NICE NG203 1.12.5], but this recommendation does not apply if the patient does not have vitamin D deficiency. The patient's preferences should be taken into account when prescribing phosphate binders [NICE NG203 1.11.7].

---

### J105
Question: Is a creatinine-based eGFR adequate for dosing a renally cleared drug in a patient with CKD G3a?

Reference answer: Ordinary drug, eGFRcr reliable: Yes, a validated creatinine-based eGFR is appropriate for dosing (PP4.2.2). | Narrow therapeutic range or eGFRcr unreliable: Use an equation combining creatinine and cystatin C, or measured GFR (PP4.2.3).

Answer to grade: According to the NICE NG203 guideline, a creatinine-based eGFR can be used for dosing renally cleared drugs in patients with CKD G3a. However, the KDIGO 2024 guideline recommends using a more accurate eGFR equation, such as the CKD-EPI equation, for more precise dosing adjustments.
