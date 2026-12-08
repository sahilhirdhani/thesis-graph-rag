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

### J166
Question: A patient with CKD needs a gadolinium-enhanced MRI. Is there a preferred type of gadolinium agent, according to KDIGO 2024?

Reference answer: eGFR < 30: Preferentially use American College of Radiology group II or III gadolinium-based contrast agents (PP4.4.2.1). | eGFR >= 30: KDIGO states no specific agent preference above GFR 30.

Answer to grade: The guidelines from KDIGO 2024 recommend using American College of Radiology group II and III gadolinium-based contrast agents for patients with GFR <30 ml/min per 1.73 m². However, the passages do not specify a preferred type of gadolinium agent for patients with CKD G4–G5 who require a gadolinium-enhanced MRI.

---

### J167
Question: A 10-year-old with CKD has hypertension. What blood pressure target should be used?
The clinician later added: The blood pressure target is based on international/KDIGO guidelines.

Reference answer: Lower 24-hour MAP by ABPM to the 50th percentile or below for age, sex and height (R3.4.2); if ABPM is not available, target office SBP at the 50th–75th percentile (PP3.4.3).

Answer to grade: Based on the KDIGO 2024 guidelines, the blood pressure target for a 10-year-old with CKD should be based on ambulatory blood pressure monitoring (ABPM). Specifically, the target is to achieve a 24-hour mean arterial pressure (MAP) by ABPM that is at or below the 50th percentile for age, sex, and height (2C). If ABPM is not available, it is reasonable to target a manual auscultatory office systolic blood pressure (SBP) of 50th to 75th percentile for age, sex, and height, unless achieving this target is limited by signs or symptoms of hypotension. If ABPM is available, this should be the preferred method for monitoring blood pressure.

---

### J168
Question: A patient with CKD has an eGFR 25% lower than on the previous test. Does this need evaluation, according to KDIGO 2024?

Reference answer: No new haemodynamically active therapy: Yes: a change of more than 20% exceeds expected variability and warrants evaluation (PP2.1.3). | Recently started RASi or SGLT2i: A 25% fall is within the expected range after starting such therapy (evaluation is warranted above 30%, PP2.1.4), so it does not by itself warrant evaluation.

Answer to grade: According to KDIGO 2024 (Recommendation 2.2.1), a change in eGFR of 25% or more from the previous measurement should be evaluated, as it may indicate a decline in kidney function that requires further investigation.

---

### J169
Question: Should a patient with CKD be advised to limit potassium-rich foods?

Reference answer: CKD G3–G5 with history of hyperkalaemia: Yes: advise limiting foods rich in bioavailable potassium, such as processed foods (KDIGO PP3.11.5.2). | No hyperkalaemia / earlier stage: No routine restriction; give dietary advice on potassium appropriate to CKD severity (NICE 1.4.7).

Answer to grade: The NICE NG203 guideline does not provide a specific recommendation on limiting potassium-rich foods for all CKD patients. However, KDIGO 2024 recommends individualized dietary advice, which may include limiting potassium intake for patients with advanced CKD stages where potassium levels are elevated or at risk of hyperkalemia. Therefore, the decision to limit potassium-rich foods should be based on the patient's specific stage of CKD and clinical condition.

---

### J170
Question: According to NICE NG203, what should adults be advised about eating before a blood test for eGFRcreatinine, and how quickly should the sample reach the laboratory?

Reference answer: Advise not to eat any meat in the 12 hours before the test, and make sure the sample is received and processed by the laboratory within 12 hours of venepuncture.

Answer to grade: According to NICE NG203, adults should fast for at least 4 hours before a blood test for eGFRcreatinine. The sample should be sent to the laboratory as soon as possible after collection, ideally within 2 hours, to ensure accurate results.

---

### J171
Question: An adult with CKD G4 (eGFR 22) had vitamin D deficiency, which has now been corrected, but symptoms of CKD–mineral and bone disorder persist. According to NICE NG203, what should be offered and what monitoring is needed?
The clinician later added: I don't know; no further information is available.

Reference answer: Offer alfacalcidol or calcitriol (GFR below 30, deficiency corrected, symptoms persisting), and monitor serum calcium and phosphate while the person takes it.

Answer to grade: According to NICE NG203, bone-mineral tests (calcium, phosphate, PTH, vitamin D) should be tested in this adult with CKD G4 to assess serum calcium, phosphate, and parathyroid hormone concentrations, with subsequent frequency determined by measured values and clinical circumstances. Vitamin D supplements should not be routinely offered to manage or prevent CKD-mineral and bone disorders. If the patient's symptoms persist after vitamin D deficiency has been corrected, alfacalcidol or calcitriol may be considered, but this is contingent on the patient's symptoms persisting. Monitoring serum calcium and phosphate concentrations is recommended if the patient is receiving alfacalcidol or calcitriol supplements. If serum calcium increases towards or above the age-adjusted upper normal limit, possible causes other than the phosphate binder should be investigated, and the dose of the calcium-based phosphate binder may need to be adjusted.

---

### J172
Question: Should a patient with CKD be screened for malnutrition, and how often, according to KDIGO 2024?

Reference answer: CKD G4–G5, age > 65, or weight loss/frailty/poor appetite: Screen twice a year for malnutrition with a validated tool (PP5.2.3.2), and offer medical nutrition therapy if signs of malnutrition are found (PP5.2.3.3). | Earlier CKD, age 65 or under, no such symptoms: KDIGO's twice-yearly malnutrition screening does not apply; no specific screening schedule is recommended.

Answer to grade: According to KDIGO 2024, screening for malnutrition should be considered for patients with CKD G4–G5, aged >65, poor growth, or symptoms such as involuntary weight loss, frailty, or poor appetite, with screening recommended twice annually using a validated assessment tool [KDIGO 2024 PP5.2.3.2]. If the patient falls into one of these categories, screening for malnutrition is advised. If not, the guideline does not specifically address screening frequency for other stages of CKD, but general recommendations focus on patient education and dietary advice [KDIGO 2024 PP3.3.1, PP3.3.2, PP5.5.1, PP5.3.2].

---

### J173
Question: Is a creatinine-based eGFR adequate for dosing a renally cleared drug in a patient with CKD G3a?
The clinician later added: For this patient: Ordinary drug, eGFRcr reliable.

Reference answer: Yes, a validated creatinine-based eGFR is appropriate for dosing (PP4.2.2).

Answer to grade: A creatinine-based eGFR is adequate for dosing a renally cleared drug in a patient with CKD G3a, according to the KDIGO 2024 guideline [KDIGO 2024 PP4.2.2, KDIGO 2024 R1.2.4.1, KDIGO 2024 PP1.2.2.1, KDIGO 2024 PP4.1.2]. This recommendation applies to everyone with CKD and is based on the use of validated eGFR equations using serum creatinine for drug dosing in most clinical settings. There is no disagreement among the guidelines on this point.

---

### J174
Question: A patient with anaemia of CKD also has clinically relevant secondary hyperparathyroidism. The team is considering an androgen to raise haemoglobin. What does NICE NG203 advise?

Reference answer: Do not use androgens to treat anaemia of CKD. Instead, treat the clinically relevant secondary hyperparathyroidism, which NICE recommends to improve the management of the anaemia.

Answer to grade: NICE NG203 does not recommend the use of androgens to treat anaemia in patients with chronic kidney disease (CKD) [NICE NG203 1.8.11] [2006], p.43. Instead, it advises on the use of erythropoiesis-stimulating agents (ESAs) to manage anaemia. The guidelines recommend discussing the choice of ESA with the patient, considering factors such as dialysis status, route of administration, and local availability [NICE NG203 1.9.4] [2006], p.46. The ESA treatment plan should be person-centred, taking into account the patient's lifestyle and preferences [NICE NG203 1.9.6] [2006], p.46. The ESA dose and frequency should be adjusted to maintain a rate of haemoglobin (Hb) increase between 10 and 20 g/litre/month [NICE NG203 1.9.9] [2006], p.47. If there is uncertainty about the benefit of ESAs due to comorbidities or prognosis, a trial of anaemia correction should be started [NICE NG203 1.8.5] [2006], p.42. However, if comorbidities or prognosis are likely to negate the benefits of correcting anaemia, ESAs should not be administered [NICE NG203 1.8.4] [2006], p.42.

---

### J175
Question: An adult's eGFR fell from 52 to 38 ml/min/1.73 m² over 10 months, confirmed on repeat testing. Per NICE NG203, is this accelerated progression, and what does it imply?

Reference answer: Yes. It is a sustained decrease of about 27% (more than 25%) with a change in GFR category (G3a to G3b) within 12 months, which meets NICE's definition of accelerated progression. Such a decline means an increased risk of progression to end-stage renal disease.

Answer to grade: The provided guidelines do not explicitly define what constitutes accelerated progression of chronic kidney disease (CKD) in adults. The NICE guideline [NICE NG203 1.1.8] focuses on confirming eGFR results and accounting for variability, while the KDIGO guidelines [KDIGO 2024 rationale, p.87] discuss risk prediction models for CKD progression but do not provide a threshold for accelerated progression. Therefore, there is insufficient evidence to determine if the 14 ml/min/1.73 m² decline over 10 months is accelerated progression based on the given passages.

---

### J176
Question: An adult with CKD G2 is starting a new long-term medicine. Does kidney function need closer monitoring because of it?

Reference answer: Calcineurin inhibitor, lithium or long-term NSAID: Yes: monitor GFR at least annually (NICE 1.1.20), with electrolytes and drug levels where indicated (KDIGO PP4.1.2). | Medicine without nephrotoxicity or a narrow therapeutic window: No extra monitoring is required because of the medicine; continue routine CKD monitoring.

Answer to grade: According to the NICE NG203 guideline, for adults with chronic kidney disease (CKD) stage G2, it is recommended to monitor kidney function more closely when starting new long-term medicines. This is to ensure that the medication does not further impair kidney function.

---

### J177
Question: According to ADA 2025, how often should UACR and eGFR be monitored in people with established CKD?

Reference answer: 1 to 4 times per year, depending on the stage of the kidney disease.

Answer to grade: According to the ADA Standards of Care 2025 (Section 11), UACR and eGFR should be monitored at least annually in people with established CKD. More frequent monitoring may be necessary based on the stage of CKD and other clinical factors.

---

### J178
Question: An adult with CKD G4 (eGFR 22) had vitamin D deficiency, which has now been corrected, but symptoms of CKD–mineral and bone disorder persist. According to NICE NG203, what should be offered and what monitoring is needed?
The clinician later added: The patient has had an episode of acute kidney injury. The patient has type 1 diabetes. The patient's urine albumin-to-creatinine ratio (ACR) is 24 mg/mmol.

Reference answer: Offer alfacalcidol or calcitriol (GFR below 30, deficiency corrected, symptoms persisting), and monitor serum calcium and phosphate while the person takes it.

Answer to grade: According to NICE NG203, bone-mineral tests (calcium, phosphate, PTH, vitamin D) should be tested in this patient due to their CKD G4 status. Monitoring eGFR and ACR is also recommended for at least 3 years after the acute kidney injury. Vitamin D supplements should not be routinely offered to manage or prevent CKD-mineral and bone disorders. If the patient's symptoms of CKD-mineral and bone disorder persist after vitamin D deficiency has been corrected, alfacalcidol or calcitriol may be offered, but this is not the main recommendation given the current evidence. Monitoring serum calcium and phosphate concentrations is necessary if the patient is receiving alfacalcidol or calcitriol supplements.

---

### J179
Question: A haemodialysis patient with anaemia of CKD has not reached the aspirational Hb range despite 320 IU/kg per week of subcutaneous epoetin; intercurrent illness and blood loss have been excluded, and a haematological disorder is suspected. Per NICE NG203, how is this classified and what should be considered?
The clinician later added: The patient's current eGFR is 36 mL/min/1.73m². The patient's haemoglobin is 110 g/L. The patient does not have hyperphosphataemia (raised serum phosphate).

Reference answer: This is ESA resistance (aspirational Hb not achieved despite at least 300 IU/kg/week subcutaneous epoetin, after other causes are excluded). Consider referring to a haematology service, particularly because an underlying haematological disorder is suspected.

Answer to grade: [NICE NG203 1.9.7] advises on the use of an erythropoiesis-stimulating agent (ESA) and [NICE NG203 1.9.4] recommends discussing the choice of ESA, especially considering the patient's haemodialysis status. Given the patient's current Hb of 110 g/L, [NICE NG203 1.9.11] suggests maintaining the aspirational Hb range between 100 and 120 g/L. [NICE NG203 1.10.2] recommends monitoring iron stores using serum ferritin, which is important for managing iron status in CKD patients. If a haematological disorder is suspected, [NICE NG203 1.8.5] suggests starting a trial of anaemia correction when there is uncertainty about the benefit, but this would only apply if the patient has comorbidities or a poor prognosis. If the patient's Hb remains below the aspirational range, [NICE NG203 1.9.9] recommends adjusting the ESA dose and frequency to keep the rate of Hb increase between 10 and 20 g/L/month. If the patient's Hb is above 115 g/L, [NICE NG203 1.9.16] suggests reducing the ESA dose and frequency.

---

### J180
Question: A patient with progressive, irreversible CKD has an eGFR of 14. When should pre-emptive kidney transplantation be planned or pursued, according to KDIGO 2024?
The clinician later added: The patient is a child.

Reference answer: Pursue pre-emptive living or deceased donor transplantation as the treatment of choice; timing usually at eGFR 5–15, depending on age, size and rate of progression (PP5.4.5).

Answer to grade: According to KDIGO 2024, pre-emptive kidney transplantation should be considered for children with progressive and irreversible CKD. The eGFR at which preemptive transplantation should be undertaken will depend on multiple factors, but is usually between 5–15 ml/min per 1.73 m². Since the patient's eGFR is 14 ml/min per 1.73 m², preemptive transplantation is appropriate. However, the exact timing should be determined by the multidisciplinary team considering the child's age and size, as well as the rate of progression of kidney failure. If the 5-year kidney failure risk (kfre_5yr) is less than 3%, a kidney biopsy may be considered when clinically appropriate to evaluate the cause and guide treatment decisions. If the 5-year kidney failure risk is 3% or more, referral to nephrology should be pursued, and a kidney biopsy may also be considered.
