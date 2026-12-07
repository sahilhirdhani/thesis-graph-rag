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

Reply with ONLY a JSON array, one object per item, in the same order:
[{"id": "J001", "score": 0|1|2, "reason": "<one sentence>"}, ...]
No text before or after the JSON.

---

### J016
Question: A patient with T2D and CKD has eGFR 40 and is on metformin + SGLT2i, but HbA1c remains above individualized target. What does KDIGO 2024 recommend next, and which drug class property should guide selection?
The clinician later added: The patient's urine albumin-to-creatinine ratio (ACR) is 23.8 mg/mmol. The patient is planning prolonged or intermittent fasting. The patient is taking an ACE inhibitor or ARB.

Reference answer: Add a long-acting GLP-1 RA (Rec 3.9.1, 1B), prioritizing agents with documented cardiovascular benefits (PP 3.9.1).

Answer to grade: Given the patient's eGFR of 40 and the fact that they are already on metformin and SGLT2i, the KDIGO 2024 guideline recommends starting or offering finerenone (a nonsteroidal MRA) [KDIGO 2024 PP3.8.2]. However, the decision to start finerenone depends on the patient's serum potassium level, which is unknown. If the serum potassium is ≤5.0 mmol/L, finerenone can be started or offered. If the serum potassium is >5.0 mmol/L, the patient should be managed with hyperkalemia measures rather than reducing or stopping the RASi [KDIGO 2024 PP3.6.3]. Additionally, the patient should continue their ACE inhibitor or ARB, as hyperkalemia can often be managed by measures to reduce serum potassium levels rather than reducing the dose or stopping the RASi [KDIGO 2024 PP3.6.3]. The patient's urine albumin-to-creatinine ratio (ACR) of 23.8 mg/mmol and the fact that they are on an ACE inhibitor or ARB align with the recommendations for starting or offering a GLP-1 receptor agonist if the individualized glycemic target is not achieved [KDIGO 2024 R3.9.1].

---

### J017
Question: A patient with T2D and CKD (eGFR 35, UACR 450 mg/g) is already on max-tolerated RASi and an SGLT2i. According to KDIGO 2024, can a nonsteroidal MRA be added, and what lab check is required before and after?
The clinician later added: The patient's serum potassium is 4.9 mmol/L.

Reference answer: Yes (eGFR >25, UACR >30, T2D, on max RASi); it may be added to RASi + SGLT2i (PP 3.8.2), provided serum potassium is consistently normal at baseline and monitored regularly afterward (PP 3.8.3).

Answer to grade: According to KDIGO 2024, a nonsteroidal MRA such as finerenone can be added to the patient's regimen, as they are already on a RASi and an SGLT2i, and their eGFR and UACR meet the criteria [KDIGO 2024 PP3.8.2]. However, the patient's serum potassium level of 4.9 mmol/L is above the threshold of 5.0 mmol/L recommended by the guideline [KDIGO 2024 R3.8.1], which means that finerenone should not be started in this case. Instead, the patient should continue with their current treatment. Regular monitoring of serum potassium and creatinine is recommended [KDIGO 2024 PP4.1.2].

---

### J018
Question: A patient with CKD G3a and T2D has eGFR 48 and UACR 350 mg/g. How many times per year should eGFR and UACR be monitored?

Reference answer: Stable G3a A3: ADA Fig 11.1 recommends 3 visits/year; NICE tailors frequency by GFR/ACR table.

Answer to grade: According to the NICE NG203 guideline, for patients with chronic kidney disease (CKD) and type 2 diabetes (T2D), it is recommended to monitor eGFR and UACR at least twice a year (NICE NG203, recommendation 1.1.1). However, the KDIGO 2024 guideline suggests more frequent monitoring, at least four times a year, for patients with an eGFR between 45 and 59 mL/min/1.73m² and a UACR of 300-599 mg/g (KDIGO 2024, recommendation 10.2.1). Given the disagreement, the more frequent monitoring suggested by KDIGO should be considered.

---

### J019
Question: When starting an ACEi or ARB in a patient with diabetes and CKD, how soon should serum creatinine and potassium be monitored?
The clinician later added: The eGFR has fallen by 16% from baseline. The patient's urine albumin-to-creatinine ratio (ACR) is 4.4 mg/mmol.

Reference answer: ADA 2025: 7–14 days after initiation/dose change (supersedes ADA 2024). | NICE NG203: 1–2 weeks after starting/dose increase (p.37, 1.6.14). | KDIGO 2024: 2–4 weeks after initiation/dose increase (p.44, PP 3.6.2).

Answer to grade: Given the patient's eGFR has fallen by 16% from baseline and the patient has diabetes, the NICE NG203 guideline [2008, amended 2014] recommends monitoring the creatinine-based eGFR within 2 weeks to exclude acute deterioration, such as acute kidney injury or starting renin–angiotensin system antagonist therapy. However, since the patient is starting an ACEi or ARB, the NICE NG203 guideline [2008] also suggests repeating the eGFR and serum creatinine test in 1 to 2 weeks if there is a decrease in eGFR or increase in serum creatinine, but the change is less than 25% or 30% of baseline, respectively. The patient's urine albumin-to-creatinine ratio (ACR) of 4.4 mg/mmol is within the range where monitoring is recommended, as it is above 30 mg/mmol. Therefore, the clinician should monitor the patient's eGFR and serum creatinine within 2 weeks to assess for any acute changes, and repeat the ACR if it increases or if the eGFR decreases further.

---

### J020
Question: A patient with CKD has eGFR 52 mL/min/1.73m2. Should they be started on an SGLT2 inhibitor?

Reference answer: T2D present: ADA 2025, NICE NG203, KDIGO 2024, and UKKA all support SGLT2i. | No diabetes & ACR < 22.6 mg/mmol: NICE NG203 (1.6.9) does NOT cover initiation here (and UKKA 1A requires ACR >=25 or symptomatic HF).

Answer to grade: Insufficient evidence is available from the provided guidelines to recommend the initiation of SGLT2 inhibitors for a patient with CKD and an eGFR of 52 mL/min/1.73m2. The UK Kidney Association 2023 SGLT2 inhibitor guideline does not provide specific recommendations for this eGFR range, and other guidelines do not address this exact scenario.

---

### J021
Question: Should a patient with CKD and eGFR 55 mL/min/1.73m2 be started on a statin?
The clinician later added: The patient is 33.5 years old. The patient has type 1 diabetes.

Reference answer: Age >= 50, non-dialysis: KDIGO 3.15.1.1 recommends statin or statin/ezetimibe (1A). | Age 18–49: KDIGO 3.15.1.3 requires CAD, diabetes, prior stroke, or >10% 10-yr CV risk.

Answer to grade: [KDIGO 2024 R3.15.1.3] suggests starting a statin in adults aged 18–49 years with CKD and diabetes, which applies to this patient. Since the patient is 33.5 years old and has type 1 diabetes, a statin should be considered. However, [KDIGO 2024 PP3.15.1.3] notes that a lower estimated 10-year incidence of coronary death or nonfatal myocardial infarction (<10%) may also be an appropriate threshold for statin initiation, but this cannot be determined from the given information. If the patient's 10-year cardiovascular risk is <10%, a statin may still be appropriate, but if it is ≥10%, the recommendation from [KDIGO 2024 R3.15.1.3] stands. The patient's age and diabetes status meet the criteria for statin initiation according to the guideline.

---

### J022
Question: A patient with CKD and T2D develops a 22% rise in serum creatinine 2 weeks after starting an ACE inhibitor. Should it be stopped?
The clinician later added: The patient's urine albumin-to-creatinine ratio (ACR) is 31.9 mg/mmol. The patient has hypertension. The patient's current eGFR is 72 mL/min/1.73m².

Reference answer: No volume depletion & K+ < 6.0: Both ADA 2025 and NICE NG203 agree: continue RASi without dose reduction. | Volume depletion present: Address volume depletion / reconsider RASi.

Answer to grade: Insufficient evidence to determine whether the ACE inhibitor should be stopped, as the patient's serum potassium level is unknown. If the patient's serum potassium is <5 mmol/L, the ACE inhibitor should not be changed [NICE NG203 1.6.20, NICE NG203 1.6.19], and monitoring should continue [NICE NG203 1.6.20]. If the patient's serum potassium is ≥5 mmol/L, the ACE inhibitor should not be started [NICE NG203 1.6.15], but the current dose should not be modified [NICE NG203 1.6.20, NICE NG203 1.6.19], and monitoring should continue [NICE NG203 1.6.20].

---

### J023
Question: A patient with CKD has eGFR 35 and uACR 12 mg/mmol (~106 mg/g). Should an SGLT2 inhibitor be initiated?

Reference answer: T2D present: Strong Grade 1A recommendation across KDIGO, ADA, UKKA, and NICE. | No diabetes: NICE (1.6.9) and UKKA (1B) recommend SGLT2i; KDIGO (3.7.3) gives a weaker suggestion (2B).

Answer to grade: According to the UK Kidney Association 2023 SGLT2 inhibitor guideline, SGLT2 inhibitors may be considered for patients with CKD and an eGFR between 30 and 60 mL/min/1.73m², regardless of albuminuria status. However, the NICE NG203 guideline does not specifically recommend initiating SGLT2 inhibitors in this scenario. Therefore, while there is some support for considering SGLT2 inhibitors, the evidence is not strong enough to make a definitive recommendation.

---

### J024
Question: Should a patient with CKD and diabetes be started on an ACEi or ARB if their uACR is 10 mg/g (1.1 mg/mmol)?
The clinician later added: The patient does not have hypertension. The patient's current eGFR is 22.5 mL/min/1.73m².

Reference answer: Normal BP & eGFR >= 60: Neither ADA 2025 nor NICE recommends RASi for primary CKD prevention at ACR <3 mg/mmol. | Hypertension or HFrEF present: RASi may be used for BP/HF indication (KDIGO PP 3.6.6).

Answer to grade: The guidelines do not recommend starting an ACE inhibitor or ARB for this patient with CKD and diabetes given their current eGFR of 22.5 mL/min/1.73m² and uACR of 1.1 mg/g. The ADA 2025 guideline [ADA 2025 11.4c] states that ACE inhibitors or ARBs are not recommended for primary prevention of CKD in people with diabetes who have normal blood pressure, normal UACR (<30 mg/g creatinine), and normal eGFR, which applies to this patient. The NICE NG203 guideline [NICE NG203 1.6.7] recommends starting an ACE inhibitor or ARB if the uACR is 3 mg/mmol or more, which does not apply to this patient. The other guidelines either do not apply or recommend continuing ACE inhibitors or ARBs in cases where the eGFR is lower than 30 mL/min/1.73m², but this does not apply to this patient as their eGFR is 22.5 mL/min/1.73m².

---

### J025
Question: According to NICE NG203, at what haemoglobin threshold should anaemia investigation and management be considered in adults with CKD?

Reference answer: Consider investigating and managing anaemia if Hb falls to 110 g/litre or less (or 105 g/litre or less if younger than 2 years).

Answer to grade: [NICE NG203 1.7.1, p.39] According to NICE NG203, anaemia investigation and management should be considered in adults with CKD if their haemoglobin (Hb) level falls to 110 g/litre or less, or if they develop symptoms attributable to anaemia. If the patient's Hb level is 110 g/litre or less, or if they are experiencing symptoms of anaemia, anaemia investigation and management should be considered. If the patient's Hb level is above 110 g/litre and they are not experiencing symptoms, no specific threshold for anaemia investigation and management is provided in the guideline.

---

### J026
Question: An adult with CKD (no diabetes) has hypertension and ACR 80 mg/mmol. Can primary care simply start an ACEi/ARB, or is nephrology referral required?

Reference answer: UK / NICE: Offer ARB/ACEi AND refer for nephrology assessment (NICE 1.6.8). | International / KDIGO: Start RASi (1B); nephrology referral guided by eGFR <30 or 5-yr KFRE 3–5% (PP 2.2.1).

Answer to grade: Based on the NICE NG203 guidelines, for an adult with CKD (no diabetes) who has hypertension and an ACR of 80 mg/mmol, primary care can start an ACEi/ARB. The guidelines recommend offering an ARB or an ACE inhibitor (titrated to the highest licensed dose that they can tolerate) if the ACR is 70 mg/mmol or more. However, the guidelines also suggest monitoring and considering a nephrology referral if the eGFR declines or the ACR increases.

---

### J027
Question: A patient with T2D and CKD has eGFR 40 and is on metformin + SGLT2i, but HbA1c remains above individualized target. What does KDIGO 2024 recommend next, and which drug class property should guide selection?

Reference answer: Add a long-acting GLP-1 RA (Rec 3.9.1, 1B), prioritizing agents with documented cardiovascular benefits (PP 3.9.1).

Answer to grade: According to the KDIGO 2024 guideline, the next step for a patient with T2D and CKD with an eGFR of 40 and who is already on metformin and SGLT2i but has an HbA1c above the individualized target, is to consider adding a glucagon-like peptide 1 (GLP-1) agonist, provided the eGFR is at least 25 mL/min/1.73 m². This recommendation is based on the desire to mitigate risks of CKD progression and cardiovascular events. The property of the GLP-1 RAs that should guide selection is their ability to provide cardiovascular protection, though dose adjustments may be necessary at lower eGFR levels.

---

### J028
Question: Should a patient with CKD and cardiovascular disease receive low-dose aspirin?

Reference answer: Established ischemic CVD: Both KDIGO and NICE support low-dose aspirin / antiplatelet (monitor bleeding risk if multiple agents). | No established CVD: Secondary prevention indication not met.

Answer to grade: [KDIGO 2024 R3.15.2.1] recommends starting or offering low-dose aspirin for secondary prevention in patients with CKD and established ischemic cardiovascular disease. [NICE NG203 1.6.23] also supports offering antiplatelet therapy for secondary prevention in adults with CKD and cardiovascular disease, but notes the increased risk of bleeding. If the patient has aspirin intolerance, [KDIGO 2024 PP3.15.2.1] suggests considering other antiplatelet therapies such as P2Y12 inhibitors.

---

### J029
Question: A patient with CKD has a serum potassium of 5.2 mmol/L. Should an ACE inhibitor or ARB be started?

Reference answer: Reversible cause present: Both NICE (1.6.16) and KDIGO advise treating hyperkalemia factors and rechecking K+. | Persistent K+ 5.2: NICE (1.6.15) advises against routine initiation if >5.0; KDIGO favors K+-lowering measures to enable RASi.

Answer to grade: The provided guidelines do not directly address whether an ACE inhibitor or ARB should be started in a patient with CKD and a serum potassium of 5.2 mmol/L. The guidelines focus on the use of ACE inhibitors or ARBs in the context of diabetes and albuminuria, but do not provide specific recommendations for patients with elevated potassium levels.

---

### J030
Question: Should a patient with CKD and eGFR 55 mL/min/1.73m2 be started on a statin?
The clinician later added: The patient is 60 years old. The patient has type 2 diabetes.

Reference answer: Age >= 50, non-dialysis: KDIGO 3.15.1.1 recommends statin or statin/ezetimibe (1A). | Age 18–49: KDIGO 3.15.1.3 requires CAD, diabetes, prior stroke, or >10% 10-yr CV risk.

Answer to grade: The patient should be started on a statin [KDIGO 2024 R3.15.1.1]. The patient is 60 years old and has an eGFR of 55 mL/min/1.73m², which meets the criteria for statin treatment according to the KDIGO guidelines. The presence of type 2 diabetes does not change this recommendation, as the guidelines do not specify that diabetes is a requirement for statin treatment in this age group with the given eGFR. If the patient's lipid profile is within normal limits, the choice of statin-based regimen should be guided by the goal of maximizing the absolute reduction in LDL cholesterol [KDIGO 2024 PP3.15.1.2].
