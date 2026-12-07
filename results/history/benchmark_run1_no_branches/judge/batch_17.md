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

### J241
Question: A patient with CKD and diabetes is on a maximum-tolerated ACE inhibitor. Should an ARB be added for additional albuminuria reduction?
The clinician later added: The patient does not have diabetes. The patient's serum potassium is 4 mmol/L. The patient does not have symptomatic hypotension.

Reference answer: Any persistent albuminuria: Both NICE and ADA forbid dual ACEi+ARB; instead add SGLT2i / ns-MRA if eligible.

Answer to grade: Since the patient does not have diabetes and the serum creatinine rise percentage is unknown, the recommendation to add an ARB for additional albuminuria reduction does not apply. The patient is already on a maximum-tolerated ACE inhibitor, and the guidelines suggest continuing this therapy unless there is a significant increase in serum creatinine (≥30%) within 4 weeks. If the creatinine rise is less than 30%, the current therapy should be continued. If the creatinine rise is ≥30%, further monitoring and potential dose adjustment or addition of an ARB may be considered, but this is contingent on the actual creatinine rise percentage.

---

### J242
Question: Should a patient with CKD and cardiovascular disease receive low-dose aspirin?

Reference answer: Established ischemic CVD: Both KDIGO and NICE support low-dose aspirin / antiplatelet (monitor bleeding risk if multiple agents). | No established CVD: Secondary prevention indication not met.

Answer to grade: According to the NICE NG203 guideline, low-dose aspirin may be considered for the prevention of cardiovascular events in adults with a history of cardiovascular disease, including those with CKD (NICE NG203, Recommendation 1.1.1). However, the decision should be made on an individual basis, considering the patient's overall risk and potential benefits.

---

### J243
Question: A patient with CKD and T2D is starting an SGLT2 inhibitor. Should their other diabetes medications be reduced?
The clinician later added: The patient's current eGFR is 36 mL/min/1.73m². The patient's HbA1c is 46.4 mmol/mol. The patient is taking insulin.

Reference answer: On metformin/DPP4i/GLP-1 only: No dose adjustment needed (UKKA 1C). | On SU/insulin with HbA1c <58 & eGFR >45: Reduce SU by 50% or insulin by 20%.

Answer to grade: The patient's insulin dose should be considered for reduction to mitigate the risk of hypoglycaemia, as their eGFR is 36 mL/min/1.73m² and they are currently taking insulin [UKKA 2023 implementation.hypoglycaemia.1]. If the patient is taking a sulfonylurea or a meglitinide, their dose should also be considered for reduction by 50% [UKKA 2023 implementation.hypoglycaemia.2], but this does not apply to this patient as these medications are not being used. If the patient's eGFR were higher, the recommendations for reducing insulin or sulfonylurea doses by 20% or 50% would apply [UKKA 2023 implementation.hypoglycaemia.1, UKKA 2023 implementation.hypoglycaemia.2].

---

### J244
Question: According to ADA 2025, how often should UACR and eGFR be assessed in a patient with type 2 diabetes for screening?

Reference answer: Assess spot UACR and eGFR in all people with type 2 diabetes regardless of treatment (annual screening; Grade B).

Answer to grade: [ADA 2025 11.1a] According to the ADA 2025 guidelines, UACR and eGFR should be assessed in all people with type 2 diabetes regardless of treatment. [ADA 2025 11.1b] For individuals with established chronic kidney disease, monitoring should occur 1 to 4 times per year depending on the stage of kidney disease. If the patient has established chronic kidney disease, the frequency of assessment should be 1 to 4 times per year. If the patient does not have established chronic kidney disease, the assessment should be performed at the initial screening and may be repeated based on clinical judgment.

---

### J245
Question: Should a patient with CKD and T2D who takes an SGLT2 inhibitor have routine early eGFR/potassium blood tests within 2 weeks?

Reference answer: SGLT2i alone, low hypovolemia risk: Routine early lab check not required (UKKA 1C). | Concurrent RASi start or high hypovolemia risk: Early clinical review / 1–2 week lab check advised.

Answer to grade: According to the UK Kidney Association 2023 SGLT2 inhibitor guideline, it is recommended to monitor eGFR and potassium levels in patients with CKD and T2D who are taking SGLT2 inhibitors, but the timing is not specifically detailed to within 2 weeks. However, NICE NG203 does not provide specific recommendations for the timing of these tests within the first 2 weeks. Therefore, while monitoring is advised, the exact timing is not clearly defined by these guidelines.

---

### J246
Question: According to NICE NG203, at what serum potassium level should a renin-angiotensin system antagonist be stopped in adults with CKD?

Reference answer: Stop RAS antagonists if serum potassium increases to 6.0 mmol/litre or more and other hyperkalemia-promoting medicines have been discontinued.

Answer to grade: [NICE NG203 1.6.15 2021, p.37] According to NICE NG203, a renin-angiotensin system antagonist should not be started in adults with CKD if their pretreatment serum potassium concentration is greater than 5.0 mmol/litre. [NICE NG203 1.6.18 2014, p.37] If the serum potassium concentration increases to 6.0 mmol/litre or more and other medicines known to promote hyperkalaemia have been discontinued, renin-angiotensin system antagonists should be stopped.

---

### J247
Question: A patient with T2D and CKD (eGFR 35, UACR 120 mg/g) is on max-tolerated ACEi. Should finerenone (nonsteroidal MRA) be started right now?

Reference answer: On SGLT2i + normal K+: Both ADA 2025 and NICE NG203 support finerenone. | Not on SGLT2i (and SGLT2i suitable) + normal K+: NICE NG203 requires adding SGLT2i first; ADA 2025/KDIGO allow ns-MRA directly.

Answer to grade: [ADA 2025 11.5c] recommends starting finerenone in this patient due to their eGFR of 35 mL/min/1.73m² and UACR of 120 mg/g, as long as the patient's potassium levels are monitored. [KDIGO 2024 R3.8.1] also supports the use of finerenone in this scenario, provided the patient's potassium level is within normal limits. However, [NICE NG203 1.6.10] suggests finerenone should be added to optimised standard care, which includes an SGLT2 inhibitor, and it is not clear if the patient is already on one. [KDIGO 2024 PP3.8.2] recommends finerenone in combination with an ACE inhibitor and an SGLT2 inhibitor, but it is unknown if the patient is on an SGLT2 inhibitor. Therefore, if the patient is already on an SGLT2 inhibitor, finerenone can be started; if not, it should be considered as part of a combination therapy. The decision should also consider the patient's potassium levels, as finerenone can cause hyperkalemia.

---

### J248
Question: According to UKKA 2023, which three populations are excluded from the general Grade 1A SGLT2i initiation recommendation, and what is the rule for polycystic kidney disease or kidney transplant vs type 1 diabetes?

Reference answer: Polycystic kidney disease, type 1 diabetes, and kidney transplant recipients are excluded from the general 1A recommendation; in T1DM, SGLT2i should only be initiated under strict diabetes team direction (1C).

Answer to grade: According to UKKA 2023, the three populations excluded from the general Grade 1A SGLT2i initiation recommendation are people with polycystic kidney disease, type 1 diabetes, and a kidney transplant. For polycystic kidney disease or kidney transplant versus type 1 diabetes, the guideline states that SGLT2i should not be initiated in people with type 1 diabetes, while the recommendation for polycystic kidney disease or kidney transplant is that SGLT2i does not apply to this patient due to the exclusion.

---

### J249
Question: Should a patient with CKD and cardiovascular disease receive low-dose aspirin?

Reference answer: Established ischemic CVD: Both KDIGO and NICE support low-dose aspirin / antiplatelet (monitor bleeding risk if multiple agents). | No established CVD: Secondary prevention indication not met.

Answer to grade: [KDIGO 2024 R3.15.2.1] recommends starting or offering low-dose aspirin for secondary prevention in patients with CKD and established ischemic cardiovascular disease. [NICE NG203 1.6.23] also supports offering antiplatelet therapy for secondary prevention in adults with CKD and cardiovascular disease, but notes the increased risk of bleeding. If the patient has aspirin intolerance, [KDIGO 2024 PP3.15.2.1] suggests considering other antiplatelet therapies such as P2Y12 inhibitors.

---

### J250
Question: A patient with CKD and T2D develops a 22% rise in serum creatinine 2 weeks after starting an ACE inhibitor. Should it be stopped?
The clinician later added: The patient's urine albumin-to-creatinine ratio (ACR) is 0 mg/mmol. The patient has hypertension. The patient's current eGFR is 12 mL/min/1.73m².

Reference answer: No volume depletion & K+ < 6.0: Both ADA 2025 and NICE NG203 agree: continue RASi without dose reduction. | Volume depletion present: Address volume depletion / reconsider RASi.

Answer to grade: The recommendation does not apply to this patient because the patient's urine albumin-to-creatinine ratio (ACR) is 0 mg/mmol, which does not meet the criteria for starting an ACE inhibitor or ARB as per the guidelines. However, if the patient's serum potassium level is < 5 mmol/L, the ACE inhibitor or ARB should not be changed, and the creatinine rise should be monitored. If the serum potassium level is ≥ 5 mmol/L, the ACE inhibitor or ARB should not be started, and the patient should be monitored.

---

### J251
Question: Should a patient with CKD and T2D who takes an SGLT2 inhibitor have routine early eGFR/potassium blood tests within 2 weeks?
The clinician later added: The eGFR has fallen by 22.5% from baseline.

Reference answer: SGLT2i alone, low hypovolemia risk: Routine early lab check not required (UKKA 1C). | Concurrent RASi start or high hypovolemia risk: Early clinical review / 1–2 week lab check advised.

Answer to grade: The patient should have a repeat eGFR within 2 weeks to exclude acute deterioration, as per [NICE NG203 1.3.4]. Given the 22.5% drop in eGFR from baseline, this is particularly important to rule out acute kidney injury or other causes of acute GFR decline. If an ACE inhibitor or ARB is started or its dose increased, further monitoring of serum potassium and eGFR should be considered [NICE NG203 1.6.14], but this is not the case here. The patient's eGFR drop is significant but does not exceed the threshold for more frequent monitoring [KDIGO 2024 PP2.1.3], so routine early checks are not required unless there are other specific indications.

---

### J252
Question: When starting an ACEi or ARB in a patient with diabetes and CKD, how soon should serum creatinine and potassium be monitored?
The clinician later added: The eGFR has fallen by 27.5% from baseline. The patient's urine albumin-to-creatinine ratio (ACR) is 2 mg/mmol.

Reference answer: ADA 2025: 7–14 days after initiation/dose change (supersedes ADA 2024). | NICE NG203: 1–2 weeks after starting/dose increase (p.37, 1.6.14). | KDIGO 2024: 2–4 weeks after initiation/dose increase (p.44, PP 3.6.2).

Answer to grade: Given the patient's eGFR has fallen by 27.5% from baseline and the patient has diabetes, the recommendations from [KDIGO 2024 R1.4.1] and [NICE NG203 1.3.4] apply. [KDIGO 2024 R1.4.1] suggests using point-of-care testing (POCT) for creatinine where access to a laboratory is limited or POCT facilitates the clinical pathway. [NICE NG203 1.3.4] recommends obtaining a minimum of 3 GFR estimations over a period of not less than 90 days to identify the rate of CKD progression. If the patient's eGFR continues to decline, repeat the GFR within 2 weeks to exclude causes of acute deterioration, such as acute kidney injury or starting renin–angiotensin system antagonist therapy. Monitoring serum creatinine and potassium should be done if the patient experiences a significant change in eGFR or if hyperkalaemia-promoting factors are assessed or treated. If the patient has unexplained proteinuria or is at risk for CKD due to other factors, further testing for CKD using eGFRcreatinine and ACR should be offered.

---

### J253
Question: An adult with CKD G3b (eGFR 38) asks what daily dietary protein intake they should follow.

Reference answer: If metabolically unstable or frail: Both KDIGO (PP 3.3.1.3/3.3.1.5) and NICE avoid protein restriction. | If metabolically stable adult: Genuine disagreement remains at the 0.8 g/kg/day boundary (KDIGO suggests 0.8 g/kg/d; NICE advises against <0.6–0.8 g/kg/d). Preserve uncertainty and cite both.

Answer to grade: The recommended daily dietary protein intake for an adult with CKD G3b (eGFR 38) is 0.8 g/kg/day, as per the ADA 2025 guidelines [ADA 2025 11.8]. This recommendation is based on the fact that the patient is not on dialysis and has a moderate stage of CKD. The KDIGO 2024 guidelines also suggest maintaining a protein intake of 0.8 g/kg body weight/day [KDIGO 2024 R3.3.1.1]. However, if the patient is willing and able and at risk of kidney failure, a very low-protein diet (0.3-0.4 g/kg body weight/d) supplemented with essential amino acids or ketoacid analogs (up to 0.6 g/kg body weight/d) may be considered under close supervision [KDIGO 2024 PP3.3.1.2], but this is not the primary recommendation for this patient.

---

### J254
Question: Should a patient with CKD and eGFR 55 mL/min/1.73m2 be started on a statin?
The clinician later added: The patient is 14.4 years old. The patient does not have diabetes.

Reference answer: Age >= 50, non-dialysis: KDIGO 3.15.1.1 recommends statin or statin/ezetimibe (1A). | Age 18–49: KDIGO 3.15.1.3 requires CAD, diabetes, prior stroke, or >10% 10-yr CV risk.

Answer to grade: The guideline recommendations do not apply to this patient due to their young age. The recommendations for statin use in chronic kidney disease (CKD) are either for adults aged 50 years or older [KDIGO 2024 R3.15.1.1, KDIGO 2024 R3.15.1.2], or for adults aged 18 to 49 years with specific risk factors [KDIGO 2024 R3.15.1.3, KDIGO 2024 PP3.15.1.3]. Since the patient is 14.4 years old and does not have diabetes, none of these recommendations apply.

---

### J255
Question: A patient with CKD and T2D is starting an SGLT2 inhibitor. Should their other diabetes medications be reduced?
The clinician later added: The patient's current eGFR is 54 mL/min/1.73m². The patient's HbA1c is 69.6 mmol/mol. The patient is not taking insulin.

Reference answer: On metformin/DPP4i/GLP-1 only: No dose adjustment needed (UKKA 1C). | On SU/insulin with HbA1c <58 & eGFR >45: Reduce SU by 50% or insulin by 20%.

Answer to grade: The patient's other diabetes medications should not be reduced. According to the UKKA 2023 guidelines, starting an SGLT2 inhibitor in a patient taking only metformin, pioglitazone, DPP-4i, or GLP-1 RA does not require dose adjustments [UKKA 2023 implementation.hypoglycaemia.4]. If the patient were taking a sulfonylurea or meglitinide, their dose would need to be reduced by 50% if their HbA1c was below 58 mmol/mol and eGFR was greater than 45 mL/min/1.73 m², but this does not apply to the current patient. Similarly, insulin dose reduction is not necessary given the patient's current HbA1c and lack of insulin use.
