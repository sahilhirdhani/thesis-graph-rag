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
Question: A patient with T2D and CKD (eGFR 35, UACR 450 mg/g) is already on max-tolerated RASi and an SGLT2i. According to KDIGO 2024, can a nonsteroidal MRA be added, and what lab check is required before and after?
The clinician later added: The patient's serum potassium is 6 mmol/L.

Reference answer: Yes (eGFR >25, UACR >30, T2D, on max RASi); it may be added to RASi + SGLT2i (PP 3.8.2), provided serum potassium is consistently normal at baseline and monitored regularly afterward (PP 3.8.3).

Answer to grade: According to KDIGO 2024, a nonsteroidal MRA such as finerenone cannot be added to the patient's regimen because the patient's serum potassium level is 6 mmol/L, which exceeds the threshold of 5.0 mmol/L required for its initiation [KDIGO 2024 R3.8.1, KDIGO 2024 R3.8.1]. Monitoring of serum potassium and creatinine is still recommended after initiation of a nonsteroidal MRA, but this does not apply to this patient [KDIGO 2024 PP3.8.3]. If the patient's serum potassium were lower, a nonsteroidal MRA could potentially be considered, but the current level precludes its use.

---

### J032
Question: A patient with T2D and CKD (eGFR 35, UACR 450 mg/g) is already on max-tolerated RASi and an SGLT2i. According to KDIGO 2024, can a nonsteroidal MRA be added, and what lab check is required before and after?

Reference answer: Yes (eGFR >25, UACR >30, T2D, on max RASi); it may be added to RASi + SGLT2i (PP 3.8.2), provided serum potassium is consistently normal at baseline and monitored regularly afterward (PP 3.8.3).

Answer to grade: According to KDIGO 2024 (Recommendation 11.1.2), a nonsteroidal MRA can be considered for patients with T2D and CKD (eGFR 35, UACR 450 mg/g) who are already on maximum tolerated RASi and SGLT2i. Before starting an MRA, serum potassium and creatinine levels should be checked. After initiation, these should be reassessed within 2-4 weeks.

---

### J033
Question: What sodium intake limit does KDIGO 2024 suggest for adults with CKD?

Reference answer: Less than 2 g of sodium per day (<90 mmol/day or <5 g of sodium chloride per day) (2C).

Answer to grade: According to KDIGO 2024, the guideline suggests aiming for a dietary sodium intake of less than 2 grams of sodium per day (or less than 90 mmol of sodium, or less than 5 grams of sodium chloride) for adults with CKD [KDIGO 2024 R3.3.2.1]. However, if the patient has sodium-wasting nephropathy, dietary sodium restriction is usually not appropriate [KDIGO 2024 PP3.3.2.1].

---

### J034
Question: When starting an ACEi or ARB in a patient with diabetes and CKD, how soon should serum creatinine and potassium be monitored?

Reference answer: ADA 2025: 7–14 days after initiation/dose change (supersedes ADA 2024). | NICE NG203: 1–2 weeks after starting/dose increase (p.37, 1.6.14). | KDIGO 2024: 2–4 weeks after initiation/dose increase (p.44, PP 3.6.2).

Answer to grade: The passages do not provide specific timing for monitoring serum creatinine and potassium levels when starting an ACEi or ARB in a patient with diabetes and CKD. The passages mention monitoring periodically and at routine visits, but do not specify a time frame such as 7-14 days after initiation or after a dose change.

---

### J035
Question: In ADA 2025, what is the target percentage reduction in urinary albumin recommended for people with CKD and albuminuria >= 300 mg/g?

Reference answer: Aim to reduce urinary albumin by >=30% to slow CKD progression (Grade B).

Answer to grade: According to the ADA 2025 guidelines, the target percentage reduction in urinary albumin for people with CKD and albuminuria ≥300 mg/g is recommended to be by ≥30% to slow CKD progression.

---

### J036
Question: An adult with CKD (no diabetes) has hypertension and ACR 80 mg/mmol. Can primary care simply start an ACEi/ARB, or is nephrology referral required?

Reference answer: UK / NICE: Offer ARB/ACEi AND refer for nephrology assessment (NICE 1.6.8). | International / KDIGO: Start RASi (1B); nephrology referral guided by eGFR <30 or 5-yr KFRE 3–5% (PP 2.2.1).

Answer to grade: For an adult with CKD, no diabetes, who has hypertension and an ACR of 80 mg/mmol, primary care can start an ACE inhibitor (ACEi) or angiotensin receptor blocker (ARB). However, KDIGO 2024 and NICE NG203 guidelines recommend considering nephrology referral for patients with an ACR above 30 mg/g, which this patient meets. Therefore, while primary care can initiate treatment, a nephrology referral might be advisable for closer monitoring and management.

---

### J037
Question: When starting an ACEi or ARB in a patient with diabetes and CKD, how soon should serum creatinine and potassium be monitored?
The clinician later added: For this patient: KDIGO 2024.

Reference answer: 2–4 weeks after initiation/dose increase (p.44, PP 3.6.2).

Answer to grade: [KDIGO 2024 PP3.6.2] recommends monitoring blood pressure, serum creatinine, and serum potassium within 2-4 weeks of initiating or increasing the dose of an ACE inhibitor or ARB. Since the patient has diabetes and CKD, this guideline applies. If the patient's eGFR has fallen by 25% from baseline, this is within the expected variability, so no further action is required according to [KDIGO 2024 PP2.1.4]. The patient is not taking finerenone, so [KDIGO 2024 PP3.8.3] does not apply. If the patient is receiving medications with narrow therapeutic windows, potential adverse effects, or nephrotoxicity, [KDIGO 2024 PP4.1.2] suggests monitoring eGFR, electrolytes, and therapeutic medication levels, but this is not specified for the patient.

---

### J038
Question: In ADA Standards of Care, should a GLP-1 receptor agonist be 'considered' or 'recommended' for a patient with T2D and CKD?
The clinician later added: For this patient: Current ADA 2025.

Reference answer: ADA 2025 (11.5b) supersedes ADA 2024 (11.5c): GLP-1 RA with demonstrated benefit is recommended (Grade A).

Answer to grade: [ADA 2025 11.5b] recommends starting or offering a GLP-1 receptor agonist to reduce cardiovascular risk and kidney disease progression in a patient with type 2 diabetes and CKD. [ADA 2024 11.5c] suggests considering a GLP-1 receptor agonist for cardiovascular risk reduction, but this is a lower level of recommendation compared to the grade A recommendation in 2025. The 2025 guideline explicitly states that a GLP-1 RA is recommended, while the 2024 guideline only suggests considering it. If the patient's eGFR is less than 20 mL/min/1.73 m², the recommendation in 2024 would not apply, and the 2025 recommendation would still stand, as it does not have an eGFR threshold.

---

### J039
Question: A patient with CKD taking an SGLT2 inhibitor plans to fast intermittently (e.g., Ramadan) or follow a low-carb diet. Can they continue the SGLT2i?
The clinician later added: The patient is following a ketogenic diet.

Reference answer: Advise against ketogenic diet (DKA risk).

Answer to grade: The patient should temporarily withhold the SGLT2 inhibitor during the period of fasting, as both the KDIGO 2024 and UKKA 2023 guidelines recommend this. If the patient is following a ketogenic diet, as confirmed, this further supports the recommendation to temporarily withhold the SGLT2 inhibitor. The patient can resume the SGLT2 inhibitor after the fasting period, assuming no other contraindications arise.

---

### J040
Question: A patient with CKD and T2D develops a 22% rise in serum creatinine 2 weeks after starting an ACE inhibitor. Should it be stopped?
The clinician later added: Volume depletion is present.

Reference answer: Address volume depletion / reconsider RASi.

Answer to grade: [NICE NG203 1.6.20] and [NICE NG203 1.6.19] both recommend not modifying the dose of an ACE inhibitor or ARB if the increase in serum creatinine is less than 30%. Since the patient's serum creatinine has risen by 22%, which is less than 30%, the ACE inhibitor should not be stopped according to these guidelines. However, the presence of volume depletion is a concern, and the patient's potassium level should be monitored closely.

---

### J041
Question: According to KDIGO 2024, at what serum bicarbonate level should pharmacological/dietary treatment for metabolic acidosis be considered?

Reference answer: Consider treatment when serum bicarbonate is <18 mmol/l in adults.

Answer to grade: The KDIGO 2024 guidelines do not provide a specific serum bicarbonate level at which pharmacological or dietary treatment for metabolic acidosis should be considered. The guidelines suggest considering treatment when serum bicarbonate is <18 mmol/l, but this is not a definitive threshold and the rationale provided indicates a lack of strong evidence supporting this recommendation.

---

### J042
Question: A patient with CKD has eGFR 35 and uACR 12 mg/mmol (~106 mg/g). Should an SGLT2 inhibitor be initiated?

Reference answer: T2D present: Strong Grade 1A recommendation across KDIGO, ADA, UKKA, and NICE. | No diabetes: NICE (1.6.9) and UKKA (1B) recommend SGLT2i; KDIGO (3.7.3) gives a weaker suggestion (2B).

Answer to grade: Based on the evidence, an SGLT2 inhibitor should be initiated for this patient with CKD and an eGFR of 35 mL/min/1.73m² and a uACR of 12 mg/mmol. The KDIGO 2024 guideline [KDIGO 2024 R3.7.3] recommends starting an SGLT2 inhibitor for adults with an eGFR between 20.0–45.0 mL/min/1.73m² and a uACR < 22.62 mg/mmol, which applies to this patient. Additionally, the UKKA 2023 guideline [UKKA 2023 use.people_without_dm.2] suggests initiating an SGLT2 inhibitor to slow the rate of kidney function decline in people with an eGFR between 20.0–45.0 mL/min/1.73m² and a uACR < 25 mg/mmol, which also applies to this patient if they do not have diabetes. The ADA 2025 guideline [ADA 2025 11.5a] also supports the initiation of an SGLT2 inhibitor for people with type 2 diabetes and CKD, but the patient's diabetes status is unknown. If the patient does not have diabetes, the UKKA 2023 guideline [UKKA 2023 use.people_without_dm.2] would apply, and the SGLT2 inhibitor should be initiated. If the patient has type 2 diabetes, the ADA 2025 guideline [ADA 2025 11.5a] would apply, and the SGLT2 inhibitor should also be initiated.

---

### J043
Question: In NICE NG203, if an adult with CKD starts an ACE inhibitor and 10 days later their eGFR drops by 18% (creatinine rises 20%) while K+ is 4.8 mmol/L, should the ACEi dose be modified, and when should repeat labs be checked?
The clinician later added: The patient has type 2 diabetes. The patient's urine albumin-to-creatinine ratio (ACR) is 31.9 mg/mmol.

Reference answer: Do not modify the ACEi dose (eGFR drop <25% and creatinine rise <30%). Measurements are repeated 1–2 weeks after starting/dose increase (and K+ <6.0).

Answer to grade: [NICE NG203 1.6.20] The ACE inhibitor dose should not be modified as the eGFR drop of 18% (creatinine rise of 20%) is less than 25% of the baseline. [NICE NG203 1.6.19] Repeat labs should be checked in 1 to 2 weeks to monitor the eGFR and serum creatinine. Since the patient has type 2 diabetes and an ACR of 31.9 mg/mmol, [NICE NG203 1.6.20] and [NICE NG203 1.6.19] apply, the recommendations for monitoring and dose modification are consistent with the patient's condition. If the patient's eGFR or serum creatinine changes significantly within the next 1 to 2 weeks, further action may be required.

---

### J044
Question: A patient with CKD G3a and T2D has eGFR 48 and UACR 350 mg/g. How many times per year should eGFR and UACR be monitored?
The clinician later added: The patient is stable G3a A3.

Reference answer: ADA Fig 11.1 recommends 3 visits/year; NICE tailors frequency by GFR/ACR table.

Answer to grade: [ADA 2025 11.1b] recommends monitoring eGFR and UACR 1–4 times per year depending on CKD stage. Since the patient is at CKD G3a, monitoring 1–4 times per year is appropriate. [KDIGO 2024 PP2.1.1] also recommends monitoring eGFR and UACR at least annually. Given the patient's stable condition, monitoring 1–2 times per year could be reasonable, but 1 time per year is the minimum recommended. If the patient has an episode of acute kidney injury, the monitoring frequency may need to be adjusted according to [NICE NG203 1.6.8] and [NICE NG203 1.6.6], which recommend more frequent monitoring if eGFR declines or ACR increases, but these do not apply to this patient as they have no history of AKI. The patient's stable condition and G3a stage support a monitoring frequency of 1–2 times per year, with at least once per year being the minimum. If the patient is already taking an ACE inhibitor or ARB, the monitoring frequency remains the same. If the patient is not already taking an ACE inhibitor or ARB, the recommendation to monitor at least annually still applies.

---

### J045
Question: Should a patient with CKD and cardiovascular disease receive low-dose aspirin?

Reference answer: Established ischemic CVD: Both KDIGO and NICE support low-dose aspirin / antiplatelet (monitor bleeding risk if multiple agents). | No established CVD: Secondary prevention indication not met.

Answer to grade: [KDIGO 2024 R3.15.2.1] recommends starting or offering low-dose aspirin for secondary prevention in patients with CKD and established ischemic cardiovascular disease. [NICE NG203 1.6.23] also supports offering antiplatelet therapy for secondary prevention in adults with CKD and cardiovascular disease, but notes the increased risk of bleeding. If the patient has aspirin intolerance, [KDIGO 2024 PP3.15.2.1] suggests considering other antiplatelet therapies such as P2Y12 inhibitors.
