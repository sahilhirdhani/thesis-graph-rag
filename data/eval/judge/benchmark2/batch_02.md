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

### J016
Question: A 34-year-old woman with type 2 diabetes and CKD (eGFR 50, uACR 40 mg/mmol) is about to start an SGLT2 inhibitor. According to UKKA 2023, what counselling should she receive about genital infections and pregnancy?
The clinician later added: The patient is not at increased risk of diabetic ketoacidosis.

Reference answer: Before starting, counsel her on the risk of mycotic genital infections, on self-care and genital hygiene, and on the symptoms and how to seek help. As a woman of child-bearing potential, also counsel her before conception on the risks of SGLT2 inhibitors in pregnancy.

Answer to grade: According to the UKKA 2023 guidelines, the patient should be advised on the signs and symptoms of diabetic ketoacidosis and instructed to temporarily withhold the SGLT-2 inhibitor if symptoms develop [UKKA 2023 implementation.diabetic_ketoacidosis.5]. Additionally, she should be counseled on the risks of mycotic genital infections prior to initiation of the SGLT-2 inhibitor [UKKA 2023 implementation.mycotic_genital_infections_and_fournier_s_gangrene.1]. The patient should also be educated on maintaining good genital hygiene [UKKA 2023 implementation.mycotic_genital_infections_and_fournier_s_gangrene.2]. Furthermore, she should be advised on the symptoms of Fournier's gangrene and instructed to stop the SGLT-2 inhibitor and seek urgent help if symptoms develop [UKKA 2023 implementation.mycotic_genital_infections_and_fournier_s_gangrene.6]. Lastly, the patient should be advised against following a ketogenic diet [UKKA 2023 implementation.diabetic_ketoacidosis.7].

---

### J017
Question: Does NICE NG203 recommend vitamin C, folic acid or carnitine supplements to help treat anaemia of CKD?

Reference answer: No. NICE says not to prescribe vitamin C, folic acid or carnitine as adjuvants specifically for treating anaemia of CKD.

Answer to grade: [NICE NG203 1.8.10] does not recommend the use of vitamin C, folic acid, or carnitine supplements to help treat anaemia of CKD. The guideline specifically advises against prescribing these supplements as adjuvants for this condition.

---

### J018
Question: Should a patient with CKD be screened for malnutrition, and how often, according to KDIGO 2024?

Reference answer: CKD G4–G5, age > 65, or weight loss/frailty/poor appetite: Screen twice a year for malnutrition with a validated tool (PP5.2.3.2), and offer medical nutrition therapy if signs of malnutrition are found (PP5.2.3.3). | Earlier CKD, age 65 or under, no such symptoms: KDIGO's twice-yearly malnutrition screening does not apply; no specific screening schedule is recommended.

Answer to grade: According to KDIGO 2024 (Recommendation 2.2.1), patients with CKD should be screened for malnutrition. Screening should be performed at least annually, or more frequently if there are clinical indications of malnutrition.

---

### J019
Question: According to ADA 2025, how often should UACR and eGFR be monitored in people with established CKD?

Reference answer: 1 to 4 times per year, depending on the stage of the kidney disease.

Answer to grade: [ADA 2025 11.1b] According to the ADA 2025 guidelines, UACR and eGFR should be monitored 1–4 times per year in people with established chronic kidney disease. This monitoring frequency depends on the stage of the kidney disease. If the patient's CKD stage is known, the specific monitoring frequency can be determined based on Figure 11.1 in the guidelines. If the stage is not known, the recommendation applies regardless of the stage, with a frequency of 1–4 times per year.

---

### J020
Question: Which HIF prolyl hydroxylase inhibitor does NICE NG203 recommend as an option for symptomatic anaemia caused by CKD in an adult?
The clinician later added: The patient is on maintenance dialysis.

Reference answer: Vadadustat is an option (NICE 1.8.9 / TA1035).

Answer to grade: [NICE NG203 1.8.9] recommends vadadustat as an option for treating symptomatic anaemia caused by CKD in adults having maintenance dialysis. Androgens are not recommended for this condition according to NICE NG203 [1.8.11].

---

### J021
Question: A patient with CKD needs a gadolinium-enhanced MRI. Is there a preferred type of gadolinium agent, according to KDIGO 2024?
The clinician later added: Her eGFR is < 30.

Reference answer: Preferentially use American College of Radiology group II or III gadolinium-based contrast agents (PP4.4.2.1).

Answer to grade: The evidence does not provide specific recommendations for gadolinium agents in patients with CKD who are undergoing an MRI, only for those with GFR <30 ml/min per 1.73 m². Since the patient's GFR is not provided, and the recommendation is only for GFR <30, it does not apply to this patient. Therefore, there is insufficient evidence to determine a preferred type of gadolinium agent for this patient.

---

### J022
Question: A 79-year-old with CKD G5 (eGFR 11) tells you he does not want dialysis or a transplant. What does KDIGO 2024 advise?
The clinician later added: The patient's 2-year kidney failure risk (KFRE) is 8%. The patient's 5-year kidney failure risk (KFRE) is 4%.

Reference answer: Make sure he has been informed about the options for kidney replacement therapy and comprehensive conservative care, and support comprehensive conservative management as an option since he chooses not to pursue KRT.

Answer to grade: KDIGO 2024 advises referring the patient to nephrology due to a 5-year kidney failure risk of 4%, which falls within the 3%–5% threshold for referral. The patient should also be encouraged to engage in multidisciplinary care, including physical activity, smoking cessation, and access to a patient-centered care team. Since the patient has chosen not to pursue kidney replacement therapy (KRT), support for comprehensive conservative management is recommended. If the patient shows signs of malnutrition, appropriate medical nutrition therapy should be enabled, ideally under the supervision of a renal dietitian.

---

### J023
Question: An adult with anaemia of CKD who is receiving ESA therapy and is not on haemodialysis is found to be iron deficient; there is no contraindication to intravenous iron. Per NICE NG203, which iron route and regimen should be offered?
The clinician later added: The patient's serum ferritin is 960 micrograms/L. The patient does not have anaemia (of CKD).

Reference answer: Offer intravenous iron (oral iron only if IV iron is contraindicated or the person declines it after discussion). Because she is not on haemodialysis, consider high-dose, low-frequency IV iron (at most 2 infusions of at least 500 mg each), taking into account preferences, costs and resuscitation facilities.

Answer to grade: [NICE NG203 1.9.25] recommends considering high-dose low-frequency IV iron (max 2 infusions, min 500 mg each for adults) for iron repletion, given that the patient does not have haemodialysis and is an adult. [NICE NG203 1.9.24] suggests offering oral iron therapy only if IV iron is contraindicated or the patient declines IV iron after discussion. Since the patient's serum ferritin is 960 micrograms/L, which exceeds the threshold of 800 micrograms/L, the dose of iron therapy should be reviewed. If the patient is already taking IV iron and the dose needs to be adjusted, the dose should be reduced when the serum ferritin reaches 500 micrograms/L, as per [NICE NG203 1.8.2].

---

### J024
Question: A patient taking an SGLT2 inhibitor develops a mycotic genital infection. Should the SGLT2 inhibitor be stopped?

Reference answer: First episode: No; continue the SGLT2 inhibitor while treating the infection (UKKA). | Recurrent infections: Continue it, and consider prophylactic antifungal treatment, reviewed after 6 months or earlier if indicated (UKKA).

Answer to grade: The SGLT2 inhibitor should continue to be used. According to the UKKA 2023 guidelines, SGLT2 inhibitors can be continued during the treatment of mycotic genital infections [UKKA 2023 implementation.mycotic_genital_infections_and_fournier_s_gangrene.5]. Additionally, the KDIGO 2024 guidelines suggest continuing SGLT2 inhibitors unless they are not tolerated or kidney replacement therapy (KRT) is initiated [KDIGO 2024 PP3.7.1]. There is no evidence that the current mycotic genital infection necessitates discontinuation of the SGLT2 inhibitor.

---

### J025
Question: An adult with CKD has persistent invisible haematuria. What follow-up does NICE NG203 recommend?
The clinician later added: No proteinuria.

Reference answer: Investigate for urinary tract malignancy if in an appropriate age group, and follow up annually with repeat haematuria, ACR, GFR and BP testing while the haematuria persists (1.1.18–1.1.19).

Answer to grade: The evidence does not provide the patient's current eGFR or information about a rapid or sustained decline in eGFR. However, NICE NG203 recommends that all adults with CKD who have persistent invisible haematuria should be offered a renal ultrasound scan. If the patient's eGFR is less than 30 mL/min/1.73m², the ultrasound is also recommended if there are symptoms of urinary tract obstruction, a family history of polycystic kidney disease and the patient is older than 20, or if a renal biopsy is planned.

---

### J026
Question: A haemodialysis patient with anaemia of CKD has not reached the aspirational Hb range despite 320 IU/kg per week of subcutaneous epoetin; intercurrent illness and blood loss have been excluded, and a haematological disorder is suspected. Per NICE NG203, how is this classified and what should be considered?
The clinician later added: The patient's current eGFR is 1 mL/min/1.73m². The patient's haemoglobin is 84 g/L. The patient does not have hyperphosphataemia (raised serum phosphate).

Reference answer: This is ESA resistance (aspirational Hb not achieved despite at least 300 IU/kg/week subcutaneous epoetin, after other causes are excluded). Consider referring to a haematology service, particularly because an underlying haematological disorder is suspected.

Answer to grade: Given the patient's current eGFR of 1 mL/min/1.73m², the patient is in G5 CKD, and the NICE NG203 guideline recommends monitoring iron status tests every 1 to 3 months [NICE NG203 1.10.2]. The patient's haemoglobin level of 84 g/L is below the aspirational range, and the patient is already on epoetin, which suggests ESA resistance [NICE NG203 1.10.4]. The guideline also suggests considering the use of lanthanum carbonate if other phosphate binders cannot be used [NICE NG203 1.11.15], but this does not apply as the patient does not have hyperphosphataemia. The patient's ESA dose should be adjusted to keep the rate of Hb increase between 10 and 20 g/litre/month [NICE NG203 1.9.9]. If there is uncertainty over whether comorbidities or prognosis would negate the benefit of ESAs, a trial of anaemia correction should be started [NICE NG203 1.8.5]. However, if the patient is likely to benefit in terms of quality of life and physical function, ESAs should be offered [NICE NG203 1.9.1]. The patient's ESA dose should be increased or decreased based on the Hb level, and the cause of the low Hb should be investigated [NICE NG203 1.9.16].

---

### J027
Question: Should a patient with CKD be screened for malnutrition, and how often, according to KDIGO 2024?
The clinician later added: The patient with earlier CKD is 65 or under and has no symptoms of malnutrition.

Reference answer: KDIGO's twice-yearly malnutrition screening does not apply; no specific screening schedule is recommended.

Answer to grade: According to KDIGO 2024, screening for malnutrition should be considered for patients with CKD G4–G5, aged >65, poor growth, or symptoms such as involuntary weight loss, frailty, or poor appetite, with screening recommended twice annually using a validated assessment tool [KDIGO 2024 PP5.2.3.2]. If the patient falls into one of these categories, screening for malnutrition is advised. If not, the guideline does not specifically address screening frequency for other stages of CKD, but general recommendations focus on patient education and dietary advice [KDIGO 2024 PP3.3.1, PP3.3.2, PP5.5.1, PP5.3.2].

---

### J028
Question: A 58-year-old had stage 3 acute kidney injury 6 months ago; his eGFR has returned to baseline. According to NICE NG203, does he need follow-up for CKD, for how long, and with which tests?
The clinician later added: The patient has type 2 diabetes. The patient's urine albumin-to-creatinine ratio (ACR) is 50 mg/mmol.

Reference answer: Yes. Monitor for development or progression of CKD for at least 3 years after AKI, and longer because it was stage 3 AKI, even though eGFR has recovered. Previous AKI is a risk factor for which NICE offers CKD testing with eGFRcreatinine and ACR.

Answer to grade: According to NICE NG203, the patient needs follow-up for CKD. A urine albumin-to-creatinine ratio (ACR) test should be performed, and a repeat test in a subsequent early morning sample is recommended to confirm the result [NICE NG203 1.1.12]. The patient should be monitored for at least 3 years after the acute kidney injury, even if the eGFR has returned to baseline [NICE NG203 1.1.21]. The frequency of monitoring should be tailored according to the underlying cause, rate of eGFR decline, comorbidities, and other factors [NICE NG203 1.3.2]. If the ACR is 70 mg/mmol or more, the patient should be referred for nephrology assessment and offered an angiotensin receptor blocker (ARB) or an angiotensin-converting enzyme inhibitor (ACE inhibitor) [NICE NG203 1.6.8].

---

### J029
Question: A haemodialysis patient with anaemia of CKD has not reached the aspirational Hb range despite 320 IU/kg per week of subcutaneous epoetin; intercurrent illness and blood loss have been excluded, and a haematological disorder is suspected. Per NICE NG203, how is this classified and what should be considered?

Reference answer: This is ESA resistance (aspirational Hb not achieved despite at least 300 IU/kg/week subcutaneous epoetin, after other causes are excluded). Consider referring to a haematology service, particularly because an underlying haematological disorder is suspected.

Answer to grade: According to NICE NG203 (2023), this scenario would classify the patient's anaemia as refractory or unresponsive to standard therapy. The guideline recommends considering additional factors such as iron status, vitamin B12 and folate levels, and the presence of chronic inflammation. Further investigation and management, including possible adjustments in epoetin dose or the addition of intravenous iron, should be considered.

---

### J030
Question: A patient with diabetes and CKD (eGFR 40, uACR 30 mg/mmol) is on a maximum tolerated ACE inhibitor. Should an SGLT2 inhibitor be started, according to UKKA 2023?
The clinician later added: The patient has type 2 diabetes.

Reference answer: Yes, initiate an SGLT2 inhibitor (eGFR 20–45; UKKA, 1A).

Answer to grade: [UKKA 2023 use.people_with_type_2_dm.1] recommends starting an SGLT2 inhibitor in this patient with type 2 diabetes and chronic kidney disease (eGFR 40, uACR 30 mg/mmol). If the patient has acute decompensated heart failure, [UKKA 2023 implementation.acute_decompensated_heart_failure.1] would also recommend starting an SGLT2 inhibitor, but this condition is not known for this patient.
