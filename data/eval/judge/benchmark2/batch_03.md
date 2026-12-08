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

### J031
Question: A 10-year-old with CKD has hypertension. What blood pressure target should be used?

Reference answer: International / KDIGO: Lower 24-hour MAP by ABPM to the 50th percentile or below for age, sex and height (R3.4.2); if ABPM is not available, target office SBP at the 50th–75th percentile (PP3.4.3). | UK / NICE with ACR >= 70 mg/mmol: Aim for clinic systolic BP below the 50th percentile for height (NICE 1.6.3).

Answer to grade: The passages provide guidance for children with CKD and hypertension, but do not specify a blood pressure target for a 10-year-old with CKD. The KDIGO guidelines suggest aiming for a 24-hour mean arterial pressure (MAP) at the 50th percentile for age, sex, and height, or a manual auscultatory office systolic blood pressure (SBP) between the 50th and 75th percentile for age, sex, and height. However, these recommendations do not directly address the specific blood pressure target for a 10-year-old, making it unclear what the exact target should be.

---

### J032
Question: A patient on an ACE inhibitor now has an eGFR of 24 ml/min/1.73 m². Should the ACE inhibitor be stopped?

Reference answer: No hyperkalaemia: No; continue the ACE inhibitor even though eGFR is below 30 (KDIGO PP3.6.7). | Hyperkalaemia preventing RAS antagonist use: Assess for and treat other factors that promote hyperkalaemia, and recheck serum potassium (NICE 1.6.16), rather than simply stopping.

Answer to grade: Based on the guidelines, the ACE inhibitor should not be stopped in this case. The KDIGO 2024 guidelines recommend continuing ACEi or ARB in people with CKD even when the eGFR falls below 30 ml/min per 1.73 m² [KDIGO 2024 PP3.6.7]. Additionally, NICE NG203 suggests not modifying the renin–angiotensin system antagonist dose if the change in eGFR is less than 25% [NICE NG203 1.6.20]. The eGFR has decreased from a higher value to 24 ml/min/1.73 m², which is a 24% decrease, less than the 25% threshold for modification suggested by NICE. Therefore, the ACE inhibitor should be continued, and the patient should be monitored for any signs of hypotension or hyperkalemia.

---

### J033
Question: A patient with anaemia of CKD also has clinically relevant secondary hyperparathyroidism. The team is considering an androgen to raise haemoglobin. What does NICE NG203 advise?
The clinician later added: I don't know; no further information is available.

Reference answer: Do not use androgens to treat anaemia of CKD. Instead, treat the clinically relevant secondary hyperparathyroidism, which NICE recommends to improve the management of the anaemia.

Answer to grade: NICE NG203 does not recommend the use of androgens for treating anaemia in patients with chronic kidney disease (CKD). Instead, it advises on the use of erythropoiesis-stimulating agents (ESAs) for managing anaemia. The specific recommendations include discussing the choice of ESA with the patient, agreeing on a treatment plan, adjusting the ESA dose to maintain a rate of haemoglobin increase between 10 and 20 g/litre/month, and considering the patient's preferences and comorbidities. If there is uncertainty about the benefit, a trial of ESA therapy may be started, but if comorbidities or prognosis are likely to negate the benefits, ESAs should not be administered.

---

### J034
Question: A patient with anaemia of CKD also has clinically relevant secondary hyperparathyroidism. The team is considering an androgen to raise haemoglobin. What does NICE NG203 advise?

Reference answer: Do not use androgens to treat anaemia of CKD. Instead, treat the clinically relevant secondary hyperparathyroidism, which NICE recommends to improve the management of the anaemia.

Answer to grade: NICE NG203 does not provide specific recommendations for using androgens to raise haemoglobin in patients with chronic kidney disease (CKD) who also have clinically relevant secondary hyperparathyroidism. However, it emphasizes the importance of addressing anaemia in CKD, typically through the use of erythropoiesis-stimulating agents (ESAs) and iron supplementation, rather than androgens, as the first-line treatment.

---

### J035
Question: An adult with CKD has osteoporosis. Can a bisphosphonate be offered?

Reference answer: eGFR >= 30: Offer bisphosphonates if indicated for osteoporosis (NICE 1.12.3). | eGFR < 30: NICE NG203's bisphosphonate recommendation covers only GFR 30 or above; it does not recommend them at G4–G5, so seek specialist advice.

Answer to grade: According to the NICE NG203 guideline, bisphosphonates can be offered to adults with chronic kidney disease (CKD) and osteoporosis if their glomerular filtration rate (GFR) is 30 ml/min/1.73 m² or more (GFR categories G1, G2, or G3). The UKKA 2023 guidelines do not specifically address the use of bisphosphonates in CKD patients with osteoporosis, but they emphasize the importance of monitoring bone health in CKD patients, regardless of SGLT-2 inhibitor use.

---

### J036
Question: An adult's eGFR fell from 52 to 38 ml/min/1.73 m² over 10 months, confirmed on repeat testing. Per NICE NG203, is this accelerated progression, and what does it imply?
The clinician later added: I don't know; no further information is available.

Reference answer: Yes. It is a sustained decrease of about 27% (more than 25%) with a change in GFR category (G3a to G3b) within 12 months, which meets NICE's definition of accelerated progression. Such a decline means an increased risk of progression to end-stage renal disease.

Answer to grade: The eGFR decline from 52 to 38 ml/min/1.73 m² over 10 months does not meet the criteria for accelerated progression according to the NICE NG203 guideline, as it does not specify a threshold for accelerated decline. However, if the patient's urine albumin-to-creatinine ratio (uACR) is above 30 mg/mmol but below 70 mg/mmol, monitoring and considering an ARB or ACE inhibitor would be recommended [NICE NG203 1.6.8]. If the uACR is 70 mg/mmol or more, an ARB or ACE inhibitor should be offered [NICE NG203 1.6.8]. Given the current information, the patient should be monitored for further changes in eGFR and ACR, and a nephrologist should be considered if there are any further declines or increases in ACR [NICE NG203 1.6.8].

---

### J037
Question: Does NICE NG203 recommend vitamin C, folic acid or carnitine supplements to help treat anaemia of CKD?

Reference answer: No. NICE says not to prescribe vitamin C, folic acid or carnitine as adjuvants specifically for treating anaemia of CKD.

Answer to grade: Insufficient evidence from the NICE NG203 guidelines suggests that vitamin C, folic acid, or carnitine supplements are not routinely recommended for treating anaemia of chronic kidney disease (CKD). However, specific treatment should be tailored to the patient's needs, and these supplements may be considered in certain cases, but the guidelines do not provide clear recommendations on their use.

---

### J038
Question: An adult with anaemia of CKD who is receiving ESA therapy and is not on haemodialysis is found to be iron deficient; there is no contraindication to intravenous iron. Per NICE NG203, which iron route and regimen should be offered?

Reference answer: Offer intravenous iron (oral iron only if IV iron is contraindicated or the person declines it after discussion). Because she is not on haemodialysis, consider high-dose, low-frequency IV iron (at most 2 infusions of at least 500 mg each), taking into account preferences, costs and resuscitation facilities.

Answer to grade: According to NICE NG203 (2023, Recommendation 11.1.1), intravenous iron should be offered to adults with chronic kidney disease (CKD) who are receiving erythropoiesis-stimulating agent (ESA) therapy and are iron deficient, provided there are no contraindications to its use.

---

### J039
Question: A patient with CKD G3b needs a procedure with iodinated contrast. How should the contrast-associated AKI risk be handled, according to KDIGO 2024?
The clinician later added: The procedure is an intravenous, elective investigation.

Reference answer: Manage according to the radiology societies' consensus statements for people with GFR < 60 (PP4.4.1.2).

Answer to grade: The recommendation from KDIGO 2024 does not apply to this patient because their eGFR is not stated and they do not have CKD G4 or G5. However, if the patient is receiving intra-arterial contrast for cardiac procedures, the guideline suggests assessing the risk for AKI using validated tools.

---

### J040
Question: A 45-year-old with CKD has haemoglobin 105 g/L and an eGFR of 70 ml/min/1.73 m². Should anaemia of CKD be assumed, and should erythropoietin levels be measured, according to NICE NG203?
The clinician later added: The patient is on peritoneal dialysis. The patient has anaemia (of CKD).

Reference answer: No. With eGFR above 60 the anaemia is unlikely to be caused by CKD, so investigate other causes. Do not routinely measure erythropoietin levels for diagnosing or managing anaemia of CKD.

Answer to grade: [NICE NG203 1.7.3] recommends testing for iron status every 3 months, but since the patient is on peritoneal dialysis, this recommendation does not apply. Instead, [NICE NG203 1.9.11] advises close monitoring of haemoglobin to ensure the lowest approved dose of ESA is used for adequate symptom control, maintaining the aspirational Hb range between 100 and 120 g/L for adults. If the patient's ESA therapy is not currently being used, further investigation into other causes of anaemia may be warranted, especially given the patient's haemoglobin level of 105 g/L. If the patient is not on ESA therapy, iron status tests should be considered if the patient has received intravenous iron within the last week, as per [NICE NG203 1.10.1].

---

### J041
Question: A haemodialysis patient with anaemia of CKD has not reached the aspirational Hb range despite 320 IU/kg per week of subcutaneous epoetin; intercurrent illness and blood loss have been excluded, and a haematological disorder is suspected. Per NICE NG203, how is this classified and what should be considered?
The clinician later added: The patient's current eGFR is 1 mL/min/1.73m². The patient's haemoglobin is 110 g/L. The patient does not have hyperphosphataemia (raised serum phosphate).

Reference answer: This is ESA resistance (aspirational Hb not achieved despite at least 300 IU/kg/week subcutaneous epoetin, after other causes are excluded). Consider referring to a haematology service, particularly because an underlying haematological disorder is suspected.

Answer to grade: [NICE NG203 1.9.7] recommends testing for iron status every 1 to 3 months, as the patient's eGFR is 1 mL/min/1.73m² and they are on haemodialysis. [NICE NG203 1.9.4] advises discussing the choice of ESA, considering the patient's dialysis status and preferences. Since the patient's Hb is 110 g/L, which is within the aspirational range of 100 to 120 g/L, [NICE NG203 1.9.11] suggests not routinely correcting Hb to normal levels. If a haematological disorder is suspected, [NICE NG203 1.8.5] recommends starting a trial of ESA correction when there is uncertainty over the benefit due to comorbidities or prognosis. [NICE NG203 1.11.18] advises monitoring serum phosphate control at every routine clinical review, given the patient's eGFR. If the patient has hyperphosphataemia, [NICE NG203 1.11.16] and [NICE NG203 1.11.12] would apply, but they do not, as the patient does not have hyperphosphataemia. [NICE NG203 1.10.2] recommends monitoring iron stores using serum ferritin at intervals of 1 to 3 months. If other phosphate binders cannot be used, [NICE NG203 1.11.15] suggests considering lanthanum carbonate. The patient's condition does not meet the criteria for starting a phosphate binder, vitamin D supplements, or ESA, as these are exceptions that do not apply in this case.

---

### J042
Question: An adult with CKD G4 (eGFR 22) had vitamin D deficiency, which has now been corrected, but symptoms of CKD–mineral and bone disorder persist. According to NICE NG203, what should be offered and what monitoring is needed?
The clinician later added: The patient has had an episode of acute kidney injury. The patient has type 1 diabetes. The patient's urine albumin-to-creatinine ratio (ACR) is 50 mg/mmol.

Reference answer: Offer alfacalcidol or calcitriol (GFR below 30, deficiency corrected, symptoms persisting), and monitor serum calcium and phosphate while the person takes it.

Answer to grade: According to NICE NG203, bone-mineral tests (calcium, phosphate, PTH, vitamin D) should be tested in this patient due to their CKD G4 status and recent episode of acute kidney injury. Monitoring eGFR and ACR is also recommended for at least 3 years after the acute kidney injury. Vitamin D supplements should not be routinely offered to manage or prevent CKD-mineral and bone disorders. If the patient's symptoms persist despite correction of vitamin D deficiency, alfacalcidol or calcitriol may be considered, but this is only if the patient's serum calcium levels are not increasing towards or above the age-adjusted upper normal limit. Monitoring of serum calcium and phosphate concentrations is necessary if the patient is receiving alfacalcidol or calcitriol supplements.

---

### J043
Question: A 58-year-old had stage 3 acute kidney injury 6 months ago; his eGFR has returned to baseline. According to NICE NG203, does he need follow-up for CKD, for how long, and with which tests?

Reference answer: Yes. Monitor for development or progression of CKD for at least 3 years after AKI, and longer because it was stage 3 AKI, even though eGFR has recovered. Previous AKI is a risk factor for which NICE offers CKD testing with eGFRcreatinine and ACR.

Answer to grade: According to NICE NG203, there is no specific recommendation for follow-up of patients with a history of acute kidney injury (AKI) who have returned to baseline eGFR. However, the general guidance is to monitor for any signs of deterioration in kidney function. Follow-up may be considered based on clinical judgment and local guidelines.

---

### J044
Question: According to NICE NG203, should age, ethnicity or obesity on their own be used as reasons to test someone for CKD?

Reference answer: No. Age, gender, ethnicity, and obesity without metabolic syndrome, diabetes or hypertension should not be used as risk factors indicating testing for CKD.

Answer to grade: [NICE NG203 1.1.24] does not recommend using age, ethnicity, or obesity alone as reasons to test for CKD. However, if the patient has multisystem diseases with potential kidney involvement or incidental proteinuria, [NICE NG203 1.1.21] recommends testing. If the patient has hypertension, [NICE NG203 1.1.21] also recommends testing, but this is not the sole reason. Age, ethnicity, or obesity alone do not justify testing for CKD according to the guidelines.

---

### J045
Question: Does NICE NG203 recommend vitamin C, folic acid or carnitine supplements to help treat anaemia of CKD?

Reference answer: No. NICE says not to prescribe vitamin C, folic acid or carnitine as adjuvants specifically for treating anaemia of CKD.

Answer to grade: The passages do not provide any recommendations regarding the use of vitamin C, folic acid, or carnitine supplements to treat anaemia of CKD. The guidelines specifically state that these supplements should not be prescribed as adjuvants for this condition, but they do not provide positive recommendations for their use.
