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

### J046
Question: According to NICE NG203, what should adults be advised about eating before a blood test for eGFRcreatinine, and how quickly should the sample reach the laboratory?

Reference answer: Advise not to eat any meat in the 12 hours before the test, and make sure the sample is received and processed by the laboratory within 12 hours of venepuncture.

Answer to grade: Insufficient evidence is provided regarding specific dietary advice for adults before a blood test for eGFRcreatinine. NICE NG203 advises against eating meat in the 12 hours before the test, while KDIGO suggests a longer fasting period, up to 12 hours, after consuming meat or fish. However, the passages do not provide clear guidance on the exact timing or the need for fasting beyond avoiding meat. Additionally, the passages do not specify how quickly the sample should reach the laboratory, only that it should be processed within 12 hours of venepuncture.

---

### J047
Question: Should a patient with CKD be advised to limit potassium-rich foods?

Reference answer: CKD G3–G5 with history of hyperkalaemia: Yes: advise limiting foods rich in bioavailable potassium, such as processed foods (KDIGO PP3.11.5.2). | No hyperkalaemia / earlier stage: No routine restriction; give dietary advice on potassium appropriate to CKD severity (NICE 1.4.7).

Answer to grade: For patients with CKD stages G3–G5 who have a history of hyperkalemia or are at risk, limiting the intake of foods rich in bioavailable potassium, such as processed foods, is advised. However, for individuals in early stages of CKD, high intake of naturally potassium-rich foods like fruits and vegetables may be protective and not recommended to be restricted. The focus should be on limiting highly processed foods rather than unprocessed plant-based foods, which may have lower bioavailable potassium.

---

### J048
Question: A 58-year-old had stage 3 acute kidney injury 6 months ago; his eGFR has returned to baseline. According to NICE NG203, does he need follow-up for CKD, for how long, and with which tests?
The clinician later added: The patient does not have diabetes. The patient's urine albumin-to-creatinine ratio (ACR) is 2 mg/mmol.

Reference answer: Yes. Monitor for development or progression of CKD for at least 3 years after AKI, and longer because it was stage 3 AKI, even though eGFR has recovered. Previous AKI is a risk factor for which NICE offers CKD testing with eGFRcreatinine and ACR.

Answer to grade: According to NICE NG203, the patient needs follow-up for CKD. The patient should undergo a urine albumin-to-creatinine ratio (ACR) test to detect proteinuria, as he has a history of acute kidney injury. Monitoring should include obtaining a minimum of 3 GFR estimations over a period of not less than 90 days to identify the rate of CKD progression. The patient should be monitored for at least 3 years after the acute kidney injury, even if his eGFR has returned to baseline. If the patient's ACR increases or his eGFR declines, he should be referred for nephrology assessment and offered an angiotensin-converting enzyme (ACE) inhibitor or angiotensin II receptor blocker (ARB) (if ACR is 70 mg/mmol or more).

---

### J049
Question: Should serum calcium, phosphate and parathyroid hormone be measured in an adult with CKD?

Reference answer: eGFR >= 30: Do not routinely measure calcium, phosphate, PTH or vitamin D (NICE 1.12.1). | eGFR < 30: Measure serum calcium, phosphate and PTH; set later frequency by the results and clinical circumstances, seeking specialist opinion if in doubt (NICE 1.12.2).

Answer to grade: According to the NICE NG203 guideline, serum calcium, phosphate, and parathyroid hormone levels should be measured in adults with chronic kidney disease to monitor for secondary hyperparathyroidism, which is common in CKD stages 3 to 5. This monitoring is crucial for managing bone and mineral metabolism disorders.

---

### J050
Question: How often should haemoglobin be monitored in a person with anaemia of CKD who is on ESA therapy?

Reference answer: Induction phase: Monitor Hb every 2 to 4 weeks (NICE 1.10.3). | Maintenance phase: Monitor Hb every 1 to 3 months, and more frequently after any ESA dose adjustment (NICE 1.10.3).

Answer to grade: According to the NICE guideline NG203, haemoglobin should be monitored every 2 to 4 weeks during the induction phase of ESA therapy and every 1 to 3 months during the maintenance phase. This monitoring frequency is specifically for individuals with anaemia of chronic kidney disease who are on ESA therapy.

---

### J051
Question: What does KDIGO 2024 say about kidney biopsy for evaluating the cause of CKD?

Reference answer: KDIGO suggests kidney biopsy as an acceptable, safe diagnostic test to evaluate the cause and guide treatment decisions when clinically appropriate (2D).

Answer to grade: According to the KDIGO 2024 guidelines, a kidney biopsy is suggested as an acceptable, safe diagnostic test to evaluate the cause of chronic kidney disease (CKD) and guide treatment decisions when clinically appropriate [KDIGO 2024 R1.1.4.1, p.35]. The guidelines emphasize the importance of considering the potential benefits and harms, including the low risk of complications associated with the procedure [KDIGO 2024 rationale, p.60]. However, the decision to pursue a biopsy should be a shared decision, taking into account the probability of obtaining useful information and the potential impact on prognosis and treatment planning [KDIGO 2024 rationale, p.58].

---

### J052
Question: A 58-year-old had stage 3 acute kidney injury 6 months ago; his eGFR has returned to baseline. According to NICE NG203, does he need follow-up for CKD, for how long, and with which tests?

Reference answer: Yes. Monitor for development or progression of CKD for at least 3 years after AKI, and longer because it was stage 3 AKI, even though eGFR has recovered. Previous AKI is a risk factor for which NICE offers CKD testing with eGFRcreatinine and ACR.

Answer to grade: Insufficient evidence is provided to determine the specific follow-up requirements for the patient. According to [NICE NG203 1.1.25], the patient should be monitored for at least 3 years after acute kidney injury stage 3. However, the guidelines do not specify the exact tests or frequency of follow-up for a patient whose eGFR has returned to baseline.

---

### J053
Question: An adult with CKD G2 is starting a new long-term medicine. Does kidney function need closer monitoring because of it?

Reference answer: Calcineurin inhibitor, lithium or long-term NSAID: Yes: monitor GFR at least annually (NICE 1.1.20), with electrolytes and drug levels where indicated (KDIGO PP4.1.2). | Medicine without nephrotoxicity or a narrow therapeutic window: No extra monitoring is required because of the medicine; continue routine CKD monitoring.

Answer to grade: The provided guidelines do not specifically address the need for closer monitoring of kidney function when starting a new long-term medicine in an adult with CKD G2. While the guidelines mention monitoring in those with chronic use of NSAIDs and other risk factors for CKD progression, they do not provide a clear recommendation for all new long-term medications in CKD G2 patients.

---

### J054
Question: A patient with anaemia of CKD also has clinically relevant secondary hyperparathyroidism. The team is considering an androgen to raise haemoglobin. What does NICE NG203 advise?
The clinician later added: The patient does not have iron deficiency.

Reference answer: Do not use androgens to treat anaemia of CKD. Instead, treat the clinically relevant secondary hyperparathyroidism, which NICE recommends to improve the management of the anaemia.

Answer to grade: NICE NG203 does not recommend the use of androgens to treat anaemia in patients with anaemia of CKD [NICE NG203 1.8.11]. Instead, it advises on the use of erythropoiesis-stimulating agents (ESAs) for anaemia correction. The specific recommendations for ESAs include agreeing on the route of administration and treatment plan, adjusting the ESA dose to maintain a rate of haemoglobin increase between 10 and 20 g/litre/month, and considering the person's preferences and comorbidities. If there is uncertainty about the benefit, a trial of ESA therapy may be started [NICE NG203 1.8.5], but if comorbidities or prognosis are likely to negate the benefits, ESAs should not be administered [NICE NG203 1.8.4].

---

### J055
Question: Should a patient with CKD be advised to limit potassium-rich foods?

Reference answer: CKD G3–G5 with history of hyperkalaemia: Yes: advise limiting foods rich in bioavailable potassium, such as processed foods (KDIGO PP3.11.5.2). | No hyperkalaemia / earlier stage: No routine restriction; give dietary advice on potassium appropriate to CKD severity (NICE 1.4.7).

Answer to grade: [NICE NG203 1.4.7] advises offering dietary advice about potassium intake appropriate to the severity of CKD. If the patient has CKD G3a, G3b, G4, or G5 and a history of hyperkalemia or is during a disease period where hyperkalemia risk is a concern, [KDIGO 2024 PP3.11.5.2] recommends advising on limiting the intake of foods rich in bioavailable potassium, such as processed foods. If the patient has emergent hyperkalemia, [KDIGO 2024 PP3.11.5.1] suggests an individualized approach including dietary and pharmacologic interventions. Otherwise, the general recommendation is to offer dietary advice appropriate to the severity of CKD.

---

### J056
Question: Should an adult with CKD G3b be given vitamin D supplements to protect against CKD–mineral and bone disorder?

Reference answer: Vitamin D deficient: Offer colecalciferol or ergocalciferol to treat the deficiency (NICE 1.12.5). | Not deficient: Do not routinely offer vitamin D supplementation to manage or prevent CKD–MBD (NICE 1.12.4).

Answer to grade: Based on the guidelines, vitamin D supplements should not be routinely offered to manage or prevent CKD-mineral and bone disorders in this patient with CKD G3b [NICE NG203 1.12.4]. However, if the patient has vitamin D deficiency, vitamin D supplements (colecalciferol or ergocalciferol) should be offered [NICE NG203 1.12.5]. The recommendation to use alfacalcidol or calcitriol [NICE NG203 1.12.6] does not apply to this patient as the eGFR is not below 30 mL/min/1.73m². The NICE guideline [NICE NG203 1.12.4] overrides the recommendation to offer vitamin D supplements if the patient does not have vitamin D deficiency.

---

### J057
Question: An adult's eGFR fell from 52 to 38 ml/min/1.73 m² over 10 months, confirmed on repeat testing. Per NICE NG203, is this accelerated progression, and what does it imply?

Reference answer: Yes. It is a sustained decrease of about 27% (more than 25%) with a change in GFR category (G3a to G3b) within 12 months, which meets NICE's definition of accelerated progression. Such a decline means an increased risk of progression to end-stage renal disease.

Answer to grade: The eGFR decline from 52 to 38 ml/min/1.73 m² over 10 months is considered accelerated progression according to NICE NG203 [NICE NG203 1.6.8]. This decline implies the need for monitoring eGFR and ACR, and if the patient has a urine albumin-to-creatinine ratio (uACR) of 30-69 mg/mmol, they should be referred for nephrology assessment and offered an ARB or an ACE inhibitor [NICE NG203 1.6.8]. If the uACR is 70 mg/mmol or more, the same interventions should be considered [NICE NG203 1.6.8]. However, since the patient's uACR is not known, the recommendation to refer for nephrology assessment and offer an ARB or an ACE inhibitor applies only if the uACR is 30-69 mg/mmol or 70 mg/mmol or more [NICE NG203 1.6.8].

---

### J058
Question: An adult's eGFR fell from 52 to 38 ml/min/1.73 m² over 10 months, confirmed on repeat testing. Per NICE NG203, is this accelerated progression, and what does it imply?
The clinician later added: The patient has had an episode of acute kidney injury. The patient has type 2 diabetes. The patient's urine albumin-to-creatinine ratio (ACR) is 24 mg/mmol.

Reference answer: Yes. It is a sustained decrease of about 27% (more than 25%) with a change in GFR category (G3a to G3b) within 12 months, which meets NICE's definition of accelerated progression. Such a decline means an increased risk of progression to end-stage renal disease.

Answer to grade: The patient's eGFR decline from 52 to 38 ml/min/1.73 m² over 10 months, combined with their type 2 diabetes and urine albumin-to-creatinine ratio (ACR) of 24 mg/mmol, meets the criteria for accelerated progression as per NICE NG203 [1.1.25]. This decline should be monitored, and the patient should be referred for nephrology assessment. The patient does not meet the criteria for the interventions recommended in NICE NG203 [1.6.8] and [1.6.6] due to their diabetes and ACR level. The decline in eGFR and the presence of diabetes imply a need for closer monitoring and potential intervention to manage the progression of chronic kidney disease.

---

### J059
Question: A patient with anaemia of CKD has Hb 72 g/L. Should a red cell transfusion be given?
The clinician later added: The patient is a transplant candidate.

Reference answer: Avoid transfusion if possible (NICE 1.9.2); if clinically indicated, weigh the risks and benefits, including the effect on a future transplant.

Answer to grade: The patient's Hb level of 72 g/L is below the threshold for routine investigation and management of anaemia in CKD as per NICE NG203 [NICE NG203 1.7.1]. However, given the patient's anaemia and transplant candidacy, a trial of erythropoiesis-stimulating agent (ESA) therapy should be considered [NICE NG203 1.9.1, NICE NG203 1.9.9]. If ESA therapy is initiated, the dose and frequency should be adjusted to maintain a rate of Hb increase between 10 and 20 g/litre/month [NICE NG203 1.9.9]. Blood transfusion should generally be avoided if possible in this patient, given their transplant candidacy [NICE NG203 1.9.2].

---

### J060
Question: A haemodialysis patient with anaemia of CKD has not reached the aspirational Hb range despite 320 IU/kg per week of subcutaneous epoetin; intercurrent illness and blood loss have been excluded, and a haematological disorder is suspected. Per NICE NG203, how is this classified and what should be considered?
The clinician later added: The patient's current eGFR is 1 mL/min/1.73m². The patient's haemoglobin is 110 g/L. The patient has hyperphosphataemia (raised serum phosphate).

Reference answer: This is ESA resistance (aspirational Hb not achieved despite at least 300 IU/kg/week subcutaneous epoetin, after other causes are excluded). Consider referring to a haematology service, particularly because an underlying haematological disorder is suspected.

Answer to grade: The patient's haemoglobin level of 110 g/L is within the aspirational range of 100 to 120 g/L for adults with chronic kidney disease (CKD) [NICE NG203 1.9.1, 1.9.7, 1.9.11]. Given that the patient has not reached the aspirational Hb range despite 320 IU/kg per week of subcutaneous epoetin, and considering the patient's haemoglobin is 110 g/L, the recommendation is to continue the current ESA dose and monitor the Hb level [NICE NG203 1.9.11]. If the patient's haemoglobin level remains below the aspirational range, consider adjusting the ESA dose and frequency [NICE NG203 1.9.9]. If a haematological disorder is suspected, further investigations should be conducted, and the ESA dose may need to be adjusted accordingly [NICE NG203 1.9.4]. If the patient has hyperphosphataemia, consider the use of sevelamer carbonate or switching to sevelamer carbonate alone [NICE NG203 1.11.10].
