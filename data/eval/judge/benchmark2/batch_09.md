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

### J121
Question: According to UKKA 2023, what should people taking an SGLT2 inhibitor be told about Fournier's gangrene?

Reference answer: Following the MHRA warning, counsel everyone on the symptoms of Fournier's gangrene, and advise them to stop the SGLT2 inhibitor and seek urgent help if such symptoms develop.

Answer to grade: According to UKKA 2023, people taking an SGLT2 inhibitor should be counselled on the symptoms of Fournier's gangrene and advised to stop SGLT2 inhibitors and seek urgent help if they develop such symptoms. The guideline also suggests that all people are counselled on the risks of mycotic genital infections prior to initiation of SGLT2 inhibitors, as Fournier's gangrene is a rare condition associated with this risk.

---

### J122
Question: Per NICE NG203, how should a first eGFR result below 60 ml/min/1.73 m² in an adult who has never been tested before be confirmed?

Reference answer: Repeat the test within 2 weeks to confirm it, allowing for about ±5% biological and analytical variability of serum creatinine.

Answer to grade: [NICE NG203 1.1.8] recommends repeating the eGFR test within 2 weeks to confirm a result below 60 ml/min/1.73 m² in an adult who has never been tested before. If the patient has not been previously tested, this recommendation applies. If the patient has already been tested, the recommendation to repeat the test does not apply, and other monitoring strategies should be considered as outlined in [NICE NG203 1.3.2] and [NICE NG203 1.3.4].

---

### J123
Question: An adult's eGFR fell from 52 to 38 ml/min/1.73 m² over 10 months, confirmed on repeat testing. Per NICE NG203, is this accelerated progression, and what does it imply?
The clinician later added: The patient has had an episode of acute kidney injury. The patient has type 1 diabetes. The patient's urine albumin-to-creatinine ratio (ACR) is 24 mg/mmol.

Reference answer: Yes. It is a sustained decrease of about 27% (more than 25%) with a change in GFR category (G3a to G3b) within 12 months, which meets NICE's definition of accelerated progression. Such a decline means an increased risk of progression to end-stage renal disease.

Answer to grade: The patient's eGFR decline from 52 to 38 ml/min/1.73 m² over 10 months, combined with their type 1 diabetes and urine albumin-to-creatinine ratio (ACR) of 24 mg/mmol, does not meet the criteria for accelerated progression according to NICE NG203. However, NICE recommends monitoring eGFR and ACR for at least 3 years after acute kidney injury (AKI), even if eGFR has returned to baseline [NICE NG203 1.1.25]. This implies that the patient should continue to be monitored for the development or progression of chronic kidney disease (CKD). If the patient's ACR were higher, or if their eGFR continued to decline, NICE would recommend discussing with a nephrologist and potentially offering an ARB or ACE inhibitor [NICE NG203 1.6.8, 1.6.6].

---

### J124
Question: A patient with progressive, irreversible CKD has an eGFR of 14. When should pre-emptive kidney transplantation be planned or pursued, according to KDIGO 2024?

Reference answer: Adult: Planning for pre-emptive transplantation and/or dialysis access should already be under way (GFR below 15–20; PP5.4.3). | Child: Pursue pre-emptive living or deceased donor transplantation as the treatment of choice; timing usually at eGFR 5–15, depending on age, size and rate of progression (PP5.4.5).

Answer to grade: The evidence provided does not contain specific recommendations for when pre-emptive kidney transplantation should be planned or pursued for a patient with an eGFR of 14. The guideline text [KDIGO 2024 PP5.4.5] suggests that preemptive transplantation is generally considered for children with progressive and irreversible CKD, but does not provide a specific eGFR threshold for adults. Given the patient's eGFR of 14, which is in the G5 stage of CKD, it is advisable to refer the patient to nephrology for further evaluation and discussion on the timing of transplantation, as the decision would depend on factors such as the rate of progression, the patient's overall health, and other clinical considerations not addressed in the provided evidence.

---

### J125
Question: What does KDIGO 2024 advise about over-the-counter medicines and herbal remedies in people with CKD?

Reference answer: Review and limit the use of over-the-counter medicines and dietary or herbal remedies that may be harmful for people with CKD.

Answer to grade: KDIGO 2024 does not provide specific recommendations on over-the-counter medicines and herbal remedies for people with CKD. However, it advises that patients with CKD should be cautious when using such products and consult their healthcare provider due to the potential for adverse effects and drug interactions.

---

### J126
Question: A patient with diabetes and CKD (eGFR 40, uACR 30 mg/mmol) is on a maximum tolerated ACE inhibitor. Should an SGLT2 inhibitor be started, according to UKKA 2023?

Reference answer: Type 2 diabetes: Yes, initiate an SGLT2 inhibitor (eGFR 20–45; UKKA, 1A). | Type 1 diabetes: Do not start in primary care; consider referral to the specialist diabetes team, which alone should initiate it (eGFR >= 20 and uACR >= 25 despite max ACEi).

Answer to grade: [UKKA 2023 use.people_with_type_2_dm.1] recommends starting an SGLT2 inhibitor for this patient with diabetes and CKD (eGFR 40, uACR 30 mg/mmol). Since the patient meets the criteria of an eGFR between 20.0–45.0 mL/min/1.73m² and has type 2 diabetes, the guideline suggests initiating SGLT-2 inhibition. If the patient is already taking an SGLT2 inhibitor, [UKKA 2023 implementation.people_with_or_without_dm_excluding_type_1.4] recommends continuing it until the need for dialysis or kidney transplantation arises, provided the patient is not on dialysis or has undergone a kidney transplant.

---

### J127
Question: According to ADA 2025, how often should UACR and eGFR be monitored in people with established CKD?

Reference answer: 1 to 4 times per year, depending on the stage of the kidney disease.

Answer to grade: According to the ADA 2025 guidelines, UACR and eGFR should be monitored 1–4 times per year in people with established chronic kidney disease (CKD), depending on the stage of the kidney disease. This monitoring is important to enable timely diagnosis, monitor progression, detect superimposed kidney diseases, assess risk of complications, and determine the need for nephrology referral.

---

### J128
Question: A patient with diabetes and CKD (eGFR 40, uACR 30 mg/mmol) is on a maximum tolerated ACE inhibitor. Should an SGLT2 inhibitor be started, according to UKKA 2023?
The clinician later added: The patient has type 1 diabetes.

Reference answer: Do not start in primary care; consider referral to the specialist diabetes team, which alone should initiate it (eGFR >= 20 and uACR >= 25 despite max ACEi).

Answer to grade: According to the UKKA 2023 guidelines, an SGLT2 inhibitor should not be started for this patient with type 1 diabetes and chronic kidney disease (eGFR 40, uACR 30 mg/mmol). The guideline [UKKA 2023 use.people_without_dm.1] and [UKKA 2023 use.people_with_type_2_dm.1] both recommend initiating SGLT2 inhibition, but these recommendations are limited to patients with type 2 diabetes. Since the patient has type 1 diabetes, these recommendations do not apply. If the patient were to develop acute decompensated heart failure, the guideline [UKKA 2023 implementation.acute_decompensated_heart_failure.1] would suggest starting an SGLT2 inhibitor, but this is not applicable given the current information.

---

### J129
Question: Per NICE NG203, how should a first eGFR result below 60 ml/min/1.73 m² in an adult who has never been tested before be confirmed?

Reference answer: Repeat the test within 2 weeks to confirm it, allowing for about ±5% biological and analytical variability of serum creatinine.

Answer to grade: [NICE NG203 1.1.8] recommends repeating the eGFR test within 2 weeks to confirm a result below 60 ml/min/1.73 m² in an adult who has never been tested before. If the patient has not been previously tested, this recommendation applies. If the patient has been previously tested, the recommendation from [NICE NG203 1.3.4] suggests obtaining a minimum of 3 GFR estimations over a period of not less than 90 days to identify the rate of CKD progression, but this is more comprehensive and may not be necessary for a single initial test result.

---

### J130
Question: According to KDIGO 2024, can CKD be diagnosed from a single abnormal eGFR or ACR result?

Reference answer: No. Chronicity should not be assumed from a single abnormal eGFR or ACR, because it may reflect a recent AKI or acute kidney disease; chronicity requires at least 3 months.

Answer to grade: Insufficient evidence is provided to determine whether CKD can be diagnosed from a single abnormal eGFR or ACR result according to KDIGO 2024. The passages discuss the need for monitoring and changes in eGFR, but do not provide a clear stance on diagnosing CKD from a single abnormal result.

---

### J131
Question: A 30-year-old with IgA nephropathy has eGFR 85 and ACR 60 mg/mmol. Can the general CKD kidney-failure risk equation be relied on for his prognosis, according to KDIGO 2024?

Reference answer: Not reliably. Risk equations developed for CKD G3–G5 may not be valid in G1–G2 (his eGFR is 85), and for IgA nephropathy KDIGO advises using disease-specific, externally validated prediction equations.

Answer to grade: According to the KDIGO 2024 guidelines, the general CKD kidney-failure risk equation can be relied on for prognosis in a 30-year-old with IgA nephropathy and eGFR 85 and ACR 60 mg/mmol. The guidelines support the use of validated risk equations to estimate the absolute risk of kidney failure in people with CKD G3–G5, and the risk equations have been developed, externally validated, and implemented in various health systems. However, the guidelines also caution that these risk equations may not be accurate for individuals with earlier stages of CKD (G1–G2) who are at high risk of progression but low risk of kidney failure in the next 5 years.

---

### J132
Question: A 79-year-old with CKD G5 (eGFR 11) tells you he does not want dialysis or a transplant. What does KDIGO 2024 advise?
The clinician later added: The patient's 2-year kidney failure risk (KFRE) is 8%. The patient's 5-year kidney failure risk (KFRE) is 2%.

Reference answer: Make sure he has been informed about the options for kidney replacement therapy and comprehensive conservative care, and support comprehensive conservative management as an option since he chooses not to pursue KRT.

Answer to grade: KDIGO 2024 advises referring the patient to a multidisciplinary care team, which includes psychologists, renal dietitians or accredited nutrition providers, pharmacists, physical and occupational therapy, and smoking cessation programs where indicated and available [KDIGO 2024 PP3.2.1]. Additionally, the patient should be encouraged to undertake physical activity compatible with cardiovascular health, tolerance, and level of frailty, achieve an optimal body mass index, and not use tobacco products [KDIGO 2024 PP3.1.1]. Since the patient does not want dialysis or a transplant, comprehensive conservative management should be supported as an option [KDIGO 2024 PP5.5.2]. If the patient shows signs of malnutrition, appropriate medical nutrition therapy should be enabled, ideally under the supervision of renal dietitians or accredited nutrition providers [KDIGO 2024 PP5.2.3.3].

---

### J133
Question: Which HIF prolyl hydroxylase inhibitor does NICE NG203 recommend as an option for symptomatic anaemia caused by CKD in an adult?

Reference answer: Not on dialysis, CKD stage 3–5, no iron deficiency: Roxadustat is an option (NICE 1.8.8 / TA807). | On maintenance dialysis: Vadadustat is an option (NICE 1.8.9 / TA1035).

Answer to grade: Insufficient evidence is provided to determine which HIF prolyl hydroxylase inhibitor NICE NG203 specifically recommends for symptomatic anaemia caused by CKD in adults. The passages mention vadadustat and roxadustat, but do not explicitly state a recommendation for one over the other.

---

### J134
Question: A 58-year-old had stage 3 acute kidney injury 6 months ago; his eGFR has returned to baseline. According to NICE NG203, does he need follow-up for CKD, for how long, and with which tests?
The clinician later added: The patient does not have diabetes. The patient's urine albumin-to-creatinine ratio (ACR) is 16.5 mg/mmol.

Reference answer: Yes. Monitor for development or progression of CKD for at least 3 years after AKI, and longer because it was stage 3 AKI, even though eGFR has recovered. Previous AKI is a risk factor for which NICE offers CKD testing with eGFRcreatinine and ACR.

Answer to grade: [NICE NG203 1.1.21] grade [2021], p.13: The patient should undergo follow-up for CKD, as he has a history of acute kidney injury. [NICE NG203 1.3.4] grade [2008, amended 2014], p.21: A minimum of 3 GFR estimations should be obtained over a period of not less than 90 days to identify the rate of CKD progression. [NICE NG203 1.3.2] grade [2021], p.18: The frequency of eGFR monitoring should be tailored according to the underlying cause, rate of eGFR decline, comorbidities, and treatment changes. [NICE NG203 1.3.6] grade [2008, amended 2014], p.21: The current rate of GFR decline should be extrapolated to assess CKD progression and plan interventions. If the patient's eGFR has returned to baseline, the follow-up period for CKD should be for at least 3 years after the acute kidney injury, even if the eGFR has returned to baseline. If the patient's muscle mass is extreme, [NICE NG203 1.1.3] grade [2008], p.8: the eGFR should be interpreted with caution, as muscle mass can overestimate or underestimate the GFR.

---

### J135
Question: An adult with anaemia of CKD who is receiving ESA therapy and is not on haemodialysis is found to be iron deficient; there is no contraindication to intravenous iron. Per NICE NG203, which iron route and regimen should be offered?
The clinician later added: I don't know; no further information is available.

Reference answer: Offer intravenous iron (oral iron only if IV iron is contraindicated or the person declines it after discussion). Because she is not on haemodialysis, consider high-dose, low-frequency IV iron (at most 2 infusions of at least 500 mg each), taking into account preferences, costs and resuscitation facilities.

Answer to grade: Based on the NICE NG203 guidelines, for an adult with anaemia of CKD who is receiving ESA therapy and is iron deficient, IV iron therapy should be offered. [NICE NG203 1.9.20] If IV iron is contraindicated or the patient declines IV iron after discussion, oral iron therapy can be considered. [NICE NG203 1.9.24]
