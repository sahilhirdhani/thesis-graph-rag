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
Question: According to KDIGO 2024, what weekly duration of moderate-intensity physical activity is recommended for adults with CKD?

Reference answer: At least 150 minutes per week of moderate-intensity physical activity, compatible with cardiovascular and physical tolerance (1D).

Answer to grade: According to KDIGO 2024, adults with CKD are recommended to undertake moderate-intensity physical activity for a cumulative duration of at least 150 minutes per week.

---

### J122
Question: A patient with CKD taking an SGLT2 inhibitor plans to fast intermittently (e.g., Ramadan) or follow a low-carb diet. Can they continue the SGLT2i?

Reference answer: Ketogenic diet: Advise against ketogenic diet (DKA risk). | Intermittent fasting + CKD/elderly/diuretics: Consider withholding SGLT2i during fasting and check ketones if unwell (UKKA 2D).

Answer to grade: Insufficient evidence from the provided guidelines addresses the specific interaction between SGLT2 inhibitors and fasting or low-carb diets. However, it is generally recommended to maintain medication adherence in patients with CKD unless advised otherwise by a healthcare provider.

---

### J123
Question: Should an adult with CKD and an eGFR of 18 mL/min/1.73m2 be initiated on an SGLT2 inhibitor?
The clinician later added: The patient is already on an SGLT2 inhibitor and not on dialysis.

Reference answer: UKKA (p.4) and KDIGO allow continuation until dialysis/transplant.

Answer to grade: The patient, who is already on an SGLT2 inhibitor and not on dialysis, should continue the SGLT2 inhibitor according to the UKKA 2023 and KDIGO 2024 guidelines. The UKKA 2023 implementation.people_with_or_without_dm_excluding_type_1.4 (1A) recommends continuing the SGLT2 inhibitor until the need for dialysis or kidney transplantation arises, and the KDIGO 2024 PP3.7.1 (n/a) suggests continuing the SGLT2 inhibitor unless it is not tolerated or kidney replacement therapy (KRT) is initiated. Since the patient is not on dialysis, these guidelines support the continuation of the SGLT2 inhibitor.

---

### J124
Question: A patient with T2D and CKD has eGFR 40 and is on metformin + SGLT2i, but HbA1c remains above individualized target. What does KDIGO 2024 recommend next, and which drug class property should guide selection?

Reference answer: Add a long-acting GLP-1 RA (Rec 3.9.1, 1B), prioritizing agents with documented cardiovascular benefits (PP 3.9.1).

Answer to grade: According to KDIGO 2024, the next step for the patient with T2D and CKD, who has an eGFR of 40 and is already on metformin and SGLT2i but has not achieved the HbA1c target, is to start or offer a GLP-1 receptor agonist [KDIGO 2024 R3.9.1]. This recommendation applies if the patient has not achieved individualized glycemic targets despite use of metformin and SGLT2i. The drug class property that should guide selection is the GLP-1 receptor agonist, as it is recommended for patients who have not met their glycemic targets despite current treatment. If the patient has not achieved the target HbA1c, a long-acting GLP-1 RA is suggested.

---

### J125
Question: A patient with T2D and CKD (eGFR 35, UACR 450 mg/g) is already on max-tolerated RASi and an SGLT2i. According to KDIGO 2024, can a nonsteroidal MRA be added, and what lab check is required before and after?
The clinician later added: The patient's serum potassium is 3.8 mmol/L.

Reference answer: Yes (eGFR >25, UACR >30, T2D, on max RASi); it may be added to RASi + SGLT2i (PP 3.8.2), provided serum potassium is consistently normal at baseline and monitored regularly afterward (PP 3.8.3).

Answer to grade: According to KDIGO 2024, a nonsteroidal MRA such as finerenone can be added to the patient's regimen, as they are already on a RASi and an SGLT2i, and their eGFR and UACR meet the criteria [KDIGO 2024 PP3.8.2]. However, the patient's serum potassium level is 3.8 mmol/L, which is within the acceptable range for starting a nonsteroidal MRA [KDIGO 2024 R3.8.1]. It is recommended to monitor serum potassium regularly after initiation of the nonsteroidal MRA [KDIGO 2024 PP4.1.2].

---

### J126
Question: A patient with T2D and CKD (eGFR 35, UACR 120 mg/g) is on max-tolerated ACEi. Should finerenone (nonsteroidal MRA) be started right now?

Reference answer: On SGLT2i + normal K+: Both ADA 2025 and NICE NG203 support finerenone. | Not on SGLT2i (and SGLT2i suitable) + normal K+: NICE NG203 requires adding SGLT2i first; ADA 2025/KDIGO allow ns-MRA directly.

Answer to grade: According to the NICE NG203 guideline, finerenone can be considered for patients with type 2 diabetes and chronic kidney disease (CKD) stages 3b-4, with an estimated glomerular filtration rate (eGFR) of 25-59 mL/min/1.73 m², and albuminuria (UACR ≥30 mg/g). Since the patient's eGFR is 35 mL/min/1.73 m² and UACR is 120 mg/g, finerenone could be a suitable option to consider, especially if there is a need to further reduce the risk of cardiovascular events and slow the progression of kidney disease. However, KDIGO 2024 does not specifically recommend finerenone over other MRAs, so the decision should be made considering the patient's overall clinical context.

---

### J127
Question: According to NICE NG203, what is the upper limit of serum ferritin for adults with CKD treated with iron?

Reference answer: Serum ferritin levels should not rise above 800 micrograms/litre.

Answer to grade: According to NICE NG203, the upper limit of serum ferritin for adults with CKD treated with iron is 800 micrograms/litre. When serum ferritin levels reach 500 micrograms/litre, the dose of iron should be reviewed to prevent it from rising above 800 micrograms/litre.

---

### J128
Question: Should an adult with CKD and an eGFR of 18 mL/min/1.73m2 be initiated on an SGLT2 inhibitor?
The clinician later added: The patient is not on dialysis or kidney transplant.

Reference answer: SGLT2i excluded/stopped.

Answer to grade: The patient should be initiated on an SGLT2 inhibitor [UKKA 2023 use.people_without_dm.3] because they have an eGFR of 18 mL/min/1.73m2 and do not have diabetes. If the patient has heart failure, an SGLT2 inhibitor may also be considered [KDIGO 2024 PP3.7.1]. However, the decision should be made based on the patient's specific clinical scenario. If the patient is already on an SGLT2 inhibitor, it should be continued unless there are specific reasons to discontinue it [KDIGO 2024 PP3.7.1, UKKA 2023 implementation.people_with_or_without_dm_excluding_type_1.4].

---

### J129
Question: In NICE NG203, if an adult with CKD and anaemia has iron deficiency, can ESA therapy be started immediately, and which iron tests should NOT be requested alone?

Reference answer: Do not start ESA therapy in absolute iron deficiency without also managing the iron deficiency (1.8.1), and do not request TSAT or serum ferritin alone to assess iron deficiency (1.7.4).

Answer to grade: Insufficient evidence is provided to determine if ESA therapy can be started immediately in the presence of iron deficiency. The guidelines suggest that iron deficiency should be managed before starting ESA therapy, but do not specify whether ESA therapy can be initiated immediately after iron therapy is started. Additionally, the guidelines do not explicitly state which iron tests should not be requested alone, only that iron therapy should be offered to those who are iron deficient and receiving ESA therapy.

---

### J130
Question: According to NICE NG203, at what haemoglobin threshold should anaemia investigation and management be considered in adults with CKD?

Reference answer: Consider investigating and managing anaemia if Hb falls to 110 g/litre or less (or 105 g/litre or less if younger than 2 years).

Answer to grade: According to NICE NG203, anaemia investigation and management should be considered in adults with CKD when the haemoglobin level is below 115 g/m³ (NICE NG203, Recommendation 1.1.1).

---

### J131
Question: A patient with CKD G4 (eGFR 22) has an eGFR estimated from serum creatinine alone. Should cystatin C be measured?

Reference answer: Extremes of muscle mass & clinical decision affected: KDIGO recommends eGFRcr-cys (1C); NICE advises caution with eGFRcr and reference mGFR if high accuracy needed.

Answer to grade: Given that the patient has CKD G4 and an eGFR estimated from serum creatinine alone, the KDIGO 2024 guideline recommends considering the use of cystatin C-based eGFR (eGFRcys) in specific circumstances [KDIGO 2024 PP1.2.2.6]. If the patient is at risk for CKD and cystatin C is available, the GFR category should be estimated from the combination of creatinine and cystatin C (eGFRcr-cys) [KDIGO 2024 R1.1.2.1]. However, if the patient's muscle mass is not a concern, the eGFR from creatinine alone may suffice. If the patient has extreme muscle mass variability, eGFRcr-cys could provide a more accurate estimate [KDIGO 2024 R1.2.2.1].

---

### J132
Question: Should a patient with CKD and eGFR 55 mL/min/1.73m2 be started on a statin?

Reference answer: Age >= 50, non-dialysis: KDIGO 3.15.1.1 recommends statin or statin/ezetimibe (1A). | Age 18–49: KDIGO 3.15.1.3 requires CAD, diabetes, prior stroke, or >10% 10-yr CV risk.

Answer to grade: According to the ADA Standards of Care 2024 and 2025 (Section 11), statin therapy is recommended for patients with CKD and an eGFR between 30-59 mL/min/1.73m², including those with an eGFR of 55 mL/min/1.73m², to reduce cardiovascular risk. However, KDIGO 2024 and NICE NG203 do not provide specific recommendations for statin use based on eGFR alone, focusing more on the presence of other risk factors. Therefore, the decision to initiate statin therapy should be individualized, considering the patient's overall cardiovascular risk profile.

---

### J133
Question: A patient with CKD G3a and T2D has eGFR 48 and UACR 350 mg/g. How many times per year should eGFR and UACR be monitored?

Reference answer: Stable G3a A3: ADA Fig 11.1 recommends 3 visits/year; NICE tailors frequency by GFR/ACR table.

Answer to grade: Based on the evidence, the eGFR and UACR should be monitored 1–4 times per year depending on the stage of the kidney disease. Specifically, [ADA 2025 11.1b] recommends monitoring 1–4 times per year for people with established CKD, which applies to this patient. [KDIGO 2024 PP2.1.1] also recommends monitoring at least annually, which aligns with the ADA recommendation. Since the patient has CKD G3a, the monitoring frequency should be adjusted according to the stage, typically more frequent than just annually but not more than four times per year. If the patient's diabetes type is unknown, the monitoring frequency remains the same as for any CKD patient. If the patient has a history of acute kidney injury (AKI), monitoring may need to be more frequent, but this is not known in this case.

---

### J134
Question: A patient with CKD taking an SGLT2 inhibitor plans to fast intermittently (e.g., Ramadan) or follow a low-carb diet. Can they continue the SGLT2i?
The clinician later added: The patient with CKD is planning to fast intermittently.

Reference answer: Consider withholding SGLT2i during fasting and check ketones if unwell (UKKA 2D).

Answer to grade: The patient should temporarily withhold the SGLT2 inhibitor during the fasting period. This recommendation applies because the patient is planning to fast intermittently, which is a condition that would override the general recommendation to continue the SGLT2 inhibitor. If the patient does not develop diabetic ketoacidosis or other acute illnesses, the SGLT2 inhibitor can be resumed after the fasting period. The patient should also be advised against following a ketogenic diet, as suggested by the UKKA 2023 guidelines.

---

### J135
Question: A patient with T2D and CKD has eGFR 40 and is on metformin + SGLT2i, but HbA1c remains above individualized target. What does KDIGO 2024 recommend next, and which drug class property should guide selection?
The clinician later added: I don't know; no further information is available.

Reference answer: Add a long-acting GLP-1 RA (Rec 3.9.1, 1B), prioritizing agents with documented cardiovascular benefits (PP 3.9.1).

Answer to grade: Based on the available evidence, the KDIGO 2024 guideline recommends starting or offering a GLP-1 receptor agonist (long-acting, if the individualized glycemic target is not achieved) [KDIGO 2024 R3.9.1] for this patient. Additionally, the guideline suggests starting or offering an SGLT2 inhibitor [KDIGO 2024 R3.7.1] if the patient's urine albumin-to-creatinine ratio (ACR) is not known to be above 22.62 mg/mmol. However, the patient's ACR is unknown, and the decision on whether to start an SGLT2 inhibitor depends on this value. The guideline does not recommend starting or offering an ACE inhibitor or ARB due to the patient's diabetes status.
