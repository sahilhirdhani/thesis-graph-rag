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

### J151
Question: A patient with CKD and atrial fibrillation needs anticoagulation. Should a NOAC or warfarin be used?
The clinician later added: The patient is in CKD G5 or on dialysis.

Reference answer: KDIGO's preference for NOACs is limited to G1–G4; at G5 there is no such recommendation, and any NOAC needs GFR-based dose adjustment with caution (PP3.16.2).

Answer to grade: The recommendation does not apply to this patient because they are in CKD G5 or on dialysis. Instead, the KDIGO 2024 guideline recommends using NOACs in preference to vitamin K antagonists (e.g., warfarin) for thromboprophylaxis in atrial fibrillation in people with CKD G1–G4. However, since the patient is in G5, NOACs are not indicated according to the guideline.

---

### J152
Question: A haemodialysis patient with anaemia of CKD has not reached the aspirational Hb range despite 320 IU/kg per week of subcutaneous epoetin; intercurrent illness and blood loss have been excluded, and a haematological disorder is suspected. Per NICE NG203, how is this classified and what should be considered?
The clinician later added: I don't know; no further information is available.

Reference answer: This is ESA resistance (aspirational Hb not achieved despite at least 300 IU/kg/week subcutaneous epoetin, after other causes are excluded). Consider referring to a haematology service, particularly because an underlying haematological disorder is suspected.

Answer to grade: Given the patient's haemoglobin level is below the aspirational range of 100 to 120 g/litre, [NICE NG203 1.9.11] recommends maintaining the aspirational Hb range between 100 and 120 g/litre for adults, young people, and children aged 2 years and over. If the patient's haemoglobin is <105 g/L, [NICE NG203 1.9.16] suggests investigating the cause and adjusting the ESA dose and frequency. However, since the patient's haemoglobin is <110 g/L, this recommendation does not apply. The patient's anaemia is being managed with ESA, and [NICE NG203 1.9.7] advises agreeing the route of ESA administration considering the patient's preferences, efficacy, and cost. If a haematological disorder is suspected, [NICE NG203 1.7.3] recommends testing to diagnose iron deficiency and determine potential responsiveness to iron therapy every 3 months, as the patient is on ESA and has haemodialysis. The patient's iron status should be monitored using serum ferritin, percentage of hypochromic red blood cells, or reticulocyte Hb content, as appropriate. If the patient's eGFR is not known, further monitoring and testing may be necessary depending on the actual eGFR value.

---

### J153
Question: An adult's eGFR fell from 52 to 38 ml/min/1.73 m² over 10 months, confirmed on repeat testing. Per NICE NG203, is this accelerated progression, and what does it imply?
The clinician later added: The patient has had an episode of acute kidney injury. The patient does not have diabetes. The patient's urine albumin-to-creatinine ratio (ACR) is 24 mg/mmol.

Reference answer: Yes. It is a sustained decrease of about 27% (more than 25%) with a change in GFR category (G3a to G3b) within 12 months, which meets NICE's definition of accelerated progression. Such a decline means an increased risk of progression to end-stage renal disease.

Answer to grade: The patient's eGFR decline from 52 to 38 ml/min/1.73 m² over 10 months, confirmed on repeat testing, and the history of acute kidney injury (AKI) meet the criteria for monitoring as per NICE NG203 [NICE NG203 1.1.25]. This implies the need to monitor the patient's eGFR and albumin-to-creatinine ratio (ACR) for at least 3 years after AKI, even if eGFR has returned to baseline. However, since the patient's ACR is 24 mg/mmol, which is below the threshold of 30 mg/mmol required for further intervention, the recommendations for initiating an ARB or ACE inhibitor do not apply to this patient [NICE NG203 1.6.8, NICE NG203 1.6.6].

---

### J154
Question: Does KDIGO 2024 support PCSK-9 inhibitors in people with CKD?

Reference answer: Yes: consider prescribing PCSK-9 inhibitors to people with CKD who have an indication for their use (practice point).

Answer to grade: The evidence provided does not directly address the use of PCSK-9 inhibitors in people with CKD. The guideline text suggests considering PCSK-9 inhibitors for people with CKD who have an indication for their use, but it does not provide specific recommendations for initiating or offering these inhibitors. The guidelines focus more on statin therapy and do not provide detailed guidance on PCSK-9 inhibitors.

---

### J155
Question: An adult with anaemia of CKD is not yet on any anaemia treatment. Should an erythropoiesis-stimulating agent be started?

Reference answer: Iron deficient: Offer iron therapy first, before discussing ESA therapy (oral trial first unless on haemodialysis); then review the response and offer an ESA if still needed (NICE 1.9.21–1.9.22). | Iron replete: Offer an ESA if the person is likely to benefit in quality of life and physical function (NICE 1.9.1).

Answer to grade: Based on the evidence, an erythropoiesis-stimulating agent (ESA) should be started if the patient is likely to benefit in terms of quality of life and physical function [NICE NG203 1.9.1]. However, if there is uncertainty over whether comorbidities or prognosis would negate the benefit from ESAs, a trial of anaemia correction should be started [NICE NG203 1.8.5]. Conversely, if comorbidities or prognosis are likely to negate the benefits of correcting anaemia, ESAs need not be administered [NICE NG203 1.8.4]. The choice of ESA and its administration should be person-centred, considering the patient's lifestyle and preferences [NICE NG203 1.9.6, 1.9.7].

---

### J156
Question: A patient with diabetes and CKD (eGFR 40, uACR 30 mg/mmol) is on a maximum tolerated ACE inhibitor. Should an SGLT2 inhibitor be started, according to UKKA 2023?

Reference answer: Type 2 diabetes: Yes, initiate an SGLT2 inhibitor (eGFR 20–45; UKKA, 1A). | Type 1 diabetes: Do not start in primary care; consider referral to the specialist diabetes team, which alone should initiate it (eGFR >= 20 and uACR >= 25 despite max ACEi).

Answer to grade: According to the UK Kidney Association 2023 guideline, an SGLT2 inhibitor should be considered in patients with diabetes and chronic kidney disease (CKD) with an eGFR of 30-59 mL/min/1.73 m², regardless of the presence of albuminuria. Since the patient's eGFR is 40 mL/min/1.73 m² and uACR is 30 mg/mmol, which is within the range of microalbuminuria, an SGLT2 inhibitor can be started.

---

### J157
Question: What does KDIGO 2024 advise about over-the-counter medicines and herbal remedies in people with CKD?

Reference answer: Review and limit the use of over-the-counter medicines and dietary or herbal remedies that may be harmful for people with CKD.

Answer to grade: [KDIGO 2024 PP4.1.3] advises to avoid or do not use nephrotoxic drugs, including over-the-counter medicines and dietary or herbal remedies that may be harmful for people with CKD. [KDIGO 2024 PP4.1.1] emphasizes the need to consider the benefits versus potential harms when prescribing potentially nephrotoxic medications. If the patient has any specific over-the-counter medicines or herbal remedies, these should be reviewed and limited as necessary.

---

### J158
Question: Per NICE NG203, how should a first eGFR result below 60 ml/min/1.73 m² in an adult who has never been tested before be confirmed?

Reference answer: Repeat the test within 2 weeks to confirm it, allowing for about ±5% biological and analytical variability of serum creatinine.

Answer to grade: According to NICE NG203, a first eGFR result below 60 ml/min/1.73 m² in an adult who has never been tested before should be confirmed using a repeat test. This is to ensure the accuracy of the initial result.

---

### J159
Question: A 79-year-old with CKD G5 (eGFR 11) tells you he does not want dialysis or a transplant. What does KDIGO 2024 advise?
The clinician later added: The patient's 2-year kidney failure risk (KFRE) is 12%. The patient's 5-year kidney failure risk (KFRE) is 4%.

Reference answer: Make sure he has been informed about the options for kidney replacement therapy and comprehensive conservative care, and support comprehensive conservative management as an option since he chooses not to pursue KRT.

Answer to grade: KDIGO 2024 advises referring the patient to nephrology due to a 2-year kidney failure risk of 12%, which is above the threshold of 10% for determining the timing of multidisciplinary care [KDIGO 2024 PP2.2.2]. The patient should also be encouraged to participate in multidisciplinary care, including physical activity, optimal BMI, and smoking cessation [KDIGO 2024 PP3.2.1]. Comprehensive treatment strategies should be implemented to reduce the risks of CKD progression and its associated complications [KDIGO 2024 PP3.1.1]. If the patient chooses not to pursue kidney replacement therapy, support for comprehensive conservative management should be provided [KDIGO 2024 PP5.5.2].

---

### J160
Question: An adult with anaemia of CKD who is receiving ESA therapy and is not on haemodialysis is found to be iron deficient; there is no contraindication to intravenous iron. Per NICE NG203, which iron route and regimen should be offered?

Reference answer: Offer intravenous iron (oral iron only if IV iron is contraindicated or the person declines it after discussion). Because she is not on haemodialysis, consider high-dose, low-frequency IV iron (at most 2 infusions of at least 500 mg each), taking into account preferences, costs and resuscitation facilities.

Answer to grade: According to NICE NG203, for adults with anaemia of CKD who are receiving ESA therapy and are not on haemodialysis, intravenous iron therapy should be offered if they are iron deficient and oral iron therapy is not tolerated or target Hb levels are not reached within 3 months. This is based on [NICE NG203 1.9.23, p.55].

---

### J161
Question: An 86-year-old with CKD G4 and anaemia of CKD has several serious comorbidities. Should ESA treatment be given?
The clinician later added: Comorbidities/prognosis clearly negate benefit.

Reference answer: ESAs need not be administered (NICE 1.8.4).

Answer to grade: Given the patient's comorbidities and prognosis clearly negating the benefit of ESA treatment, [NICE NG203 1.8.4] and [NICE NG203 1.8.5] both apply. [NICE NG203 1.8.4] advises against using ESAs if comorbidities or prognosis are likely to negate the benefits, which is the case here. [NICE NG203 1.8.5] suggests starting a trial when there is uncertainty, but the clinician's assessment of the patient's prognosis negates this recommendation. Therefore, ESA treatment should not be given to this patient.

---

### J162
Question: An adult with CKD G2 is starting a new long-term medicine. Does kidney function need closer monitoring because of it?
The clinician later added: Closer monitoring of kidney function is needed due to the use of a calcineurin inhibitor.

Reference answer: Yes: monitor GFR at least annually (NICE 1.1.20), with electrolytes and drug levels where indicated (KDIGO PP4.1.2).

Answer to grade: Closer monitoring of kidney function is needed due to the use of a calcineurin inhibitor, as per the NICE NG203 guideline [NICE NG203 1.1.20, p.13]. This guideline recommends monitoring GFR at least annually in adults taking medicines that can adversely affect kidney function, such as calcineurin inhibitors. According to the ADA 2025 [ADA 2025 11.1b, p.1] and KDIGO 2024 [KDIGO 2024 PP2.1.1, p.40] guidelines, monitoring eGFR and ACR should be done 1–4 times per year depending on CKD stage, but the use of a calcineurin inhibitor necessitates more frequent monitoring as per the NICE guideline.

---

### J163
Question: A patient with CKD has an eGFR 25% lower than on the previous test. Does this need evaluation, according to KDIGO 2024?

Reference answer: No new haemodynamically active therapy: Yes: a change of more than 20% exceeds expected variability and warrants evaluation (PP2.1.3). | Recently started RASi or SGLT2i: A 25% fall is within the expected range after starting such therapy (evaluation is warranted above 30%, PP2.1.4), so it does not by itself warrant evaluation.

Answer to grade: The passages do not provide specific guidance on evaluating a change in eGFR of 25% in a patient with CKD. The KDIGO 2024 guidelines suggest evaluating a change of >20%, but this is not exactly the 25% change mentioned in the question. There is no direct recommendation for a 25% decline in eGFR.

---

### J164
Question: According to UKKA 2023, what should people taking an SGLT2 inhibitor be told about Fournier's gangrene?

Reference answer: Following the MHRA warning, counsel everyone on the symptoms of Fournier's gangrene, and advise them to stop the SGLT2 inhibitor and seek urgent help if such symptoms develop.

Answer to grade: The evidence provided does not contain specific recommendations regarding Fournier's gangrene for patients taking SGLT2 inhibitors. The guidelines focus on diabetic ketoacidosis and sick-day guidance, but do not address Fournier's gangrene directly. Therefore, there is insufficient evidence to provide specific advice on Fournier's gangrene for this patient.

---

### J165
Question: A 10-year-old with CKD has hypertension. What blood pressure target should be used?
The clinician later added: The patient has an ACR of >= 70 mg/mmol.

Reference answer: Aim for clinic systolic BP below the 50th percentile for height (NICE 1.6.3).

Answer to grade: Given the patient's age and ACR of >= 70 mg/mmol, the NICE guideline [NG203 1.6.3] recommends aiming for a clinic systolic blood pressure below the 50th percentile for height. The ADA guideline [2025 11.3] suggests a target of <130/80 mmHg, but this applies to everyone with CKD, not specifically to children. The KDIGO guideline [2024 R3.4.2] recommends a 24-hour MAP by ABPM <=50th percentile for age, sex, and height, but this is only applicable if ABPM is available. Since the patient's age and ACR are known, the NICE guideline is the most specific recommendation for this patient.
