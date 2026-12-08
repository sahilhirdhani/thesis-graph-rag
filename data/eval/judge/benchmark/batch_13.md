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

### J181
Question: Should a patient with CKD and T2D who takes an SGLT2 inhibitor have routine early eGFR/potassium blood tests within 2 weeks?

Reference answer: SGLT2i alone, low hypovolemia risk: Routine early lab check not required (UKKA 1C). | Concurrent RASi start or high hypovolemia risk: Early clinical review / 1–2 week lab check advised.

Answer to grade: The provided guidelines do not specify the need for routine early eGFR or potassium blood tests within 2 weeks of initiating an SGLT2 inhibitor in patients with CKD and T2D. The guidelines suggest that initiating SGLT2i does not necessitate additional monitoring and that a decline in eGFR should be interpreted with caution, but they do not provide specific recommendations for early testing.

---

### J182
Question: Should a patient with CKD and eGFR 55 mL/min/1.73m2 be started on a statin?
The clinician later added: The patient is 50 years or older and not on dialysis.

Reference answer: KDIGO 3.15.1.1 recommends statin or statin/ezetimibe (1A).

Answer to grade: Based on the provided evidence, the patient with CKD and an eGFR of 55 mL/min/1.73m² should be started on a statin. [KDIGO 2024 R3.15.1.1] recommends treatment with a statin or statin/ezetimibe combination in adults aged ≥50 years with eGFR <60 ml/min per 1.73 m², which applies to this patient. The other guidelines do not apply due to the patient's age or eGFR level. If the patient's lipid profile indicates a need for specific statin-based regimens, these should be chosen to maximize the absolute reduction in LDL cholesterol.

---

### J183
Question: A patient with CKD G3a and T2D has eGFR 48 and UACR 350 mg/g. How many times per year should eGFR and UACR be monitored?

Reference answer: Stable G3a A3: ADA Fig 11.1 recommends 3 visits/year; NICE tailors frequency by GFR/ACR table.

Answer to grade: Based on the provided guidelines, eGFR and UACR should be monitored 1–4 times per year for a patient with CKD G3a and T2D. The exact frequency can be tailored according to specific factors, but the guidelines suggest an annual monitoring as a minimum.

---

### J184
Question: When starting an ACEi or ARB in a patient with diabetes and CKD, how soon should serum creatinine and potassium be monitored?
The clinician later added: For this patient: NICE NG203.

Reference answer: 1–2 weeks after starting/dose increase (p.37, 1.6.14).

Answer to grade: According to NICE NG203, when starting an ACEi or ARB in a patient with diabetes and CKD, the clinician should monitor serum creatinine and potassium levels 1–2 weeks after starting the medication and after each dose increase [NICE NG203 1.6.14]. Additionally, the clinician should monitor the eGFR to assess CKD progression, using a minimum of 3 GFR estimations over a period of not less than 90 days [NICE NG203 1.3.4]. If there is a decrease in eGFR or an increase in serum creatinine by less than 25% or 30% of baseline, respectively, the clinician should repeat the test in 1 to 2 weeks [NICE NG203 1.6.20]. The patient's eGFR decline and creatinine rise should be monitored to tailor the frequency of these tests [NICE NG203 1.3.2].

---

### J185
Question: A patient with CKD G4 (eGFR 22) has an eGFR estimated from serum creatinine alone. Should cystatin C be measured?

Reference answer: Extremes of muscle mass & clinical decision affected: KDIGO recommends eGFRcr-cys (1C); NICE advises caution with eGFRcr and reference mGFR if high accuracy needed.

Answer to grade: Given the patient's CKD stage G4 (eGFR 22), the KDIGO guidelines recommend using creatinine-based estimated glomerular filtration rate (eGFRcr). However, if eGFRcr is expected to be inaccurate due to factors such as very low muscle mass or high levels of inflammation, cystatin C should be measured to improve the accuracy of GFR estimation. In the absence of such factors, the initial test may be eGFRcr-cys, which combines creatinine and cystatin C measurements.

---

### J186
Question: A sexually active woman of childbearing potential with diabetes, hypertension, and CKD is being prescribed an ACE inhibitor. Is this appropriate?
The clinician later added: She is not pregnant and is using reliable contraception.

Reference answer: ACEi/ARB appropriate per ADA 11.4a & NICE 1.6.4.

Answer to grade: Insufficient evidence to definitively determine the appropriateness of prescribing an ACE inhibitor in this case, as key information such as the patient's serum creatinine rise from baseline and serum potassium level is unknown. However, based on the available guidelines, if the patient's serum creatinine has not risen by more than 30% from baseline and her serum potassium is less than 5 mmol/L, the guidelines recommend aiming for an ACE inhibitor or ARB at the highest tolerated dose [KDIGO 2024 PP3.6.1]. If the serum creatinine has risen by more than 30% or the serum potassium is 5-6 mmol/L, the guidelines suggest continuing the ACE inhibitor or ARB while managing hyperkalemia with potassium-lowering measures [KDIGO 2024 PP3.6.3]. If the serum potassium is greater than 6 mmol/L, the guidelines recommend stopping the ACE inhibitor or ARB after other hyperkalemia-promoting medicines have been stopped [NICE NG203 1.6.18].

---

### J187
Question: An adult with CKD (no diabetes) has hypertension and ACR 80 mg/mmol. Can primary care simply start an ACEi/ARB, or is nephrology referral required?
The clinician later added: The patient meets the International/KDIGO criteria.

Reference answer: Start RASi (1B); nephrology referral guided by eGFR <30 or 5-yr KFRE 3–5% (PP 2.2.1).

Answer to grade: The primary care provider can start an ACE inhibitor or ARB for the patient, as the NICE NG203 guideline [2021] recommends this intervention for adults with CKD who have hypertension and an ACR of more than 30 mg/mmol. However, the patient should also be referred to nephrology, as the NICE NG203 guideline [2021] suggests a referral for nephrology assessment if the ACR is 70 mg/mmol or more, which applies to this patient. If the patient's eGFR declines or ACR increases, further nephrology consultation would be warranted.

---

### J188
Question: In NICE NG203, if an adult with CKD starts an ACE inhibitor and 10 days later their eGFR drops by 18% (creatinine rises 20%) while K+ is 4.8 mmol/L, should the ACEi dose be modified, and when should repeat labs be checked?
The clinician later added: The patient does not have diabetes. The patient's urine albumin-to-creatinine ratio (ACR) is 0 mg/mmol.

Reference answer: Do not modify the ACEi dose (eGFR drop <25% and creatinine rise <30%). Measurements are repeated 1–2 weeks after starting/dose increase (and K+ <6.0).

Answer to grade: [NICE NG203 1.6.19] does not recommend modifying the ACE inhibitor dose at this time, as the eGFR drop is less than 25%. [NICE NG203 1.6.20] suggests repeating labs in 1 to 2 weeks. Since the patient's eGFR has dropped by 18% and creatinine has risen 20%, the clinician should monitor the patient's eGFR and creatinine levels in 1 to 2 weeks to assess further. There is no indication of diabetes, so the patient does not meet the criteria for more frequent monitoring or additional interventions based on diabetes status.

---

### J189
Question: In ADA Standards of Care, should a GLP-1 receptor agonist be 'considered' or 'recommended' for a patient with T2D and CKD?

Reference answer: Current ADA 2025: ADA 2025 (11.5b) supersedes ADA 2024 (11.5c): GLP-1 RA with demonstrated benefit is recommended (Grade A).

Answer to grade: [ADA 2025 11.5b] recommends a GLP-1 receptor agonist for reducing cardiovascular risk and kidney disease progression in patients with T2D and CKD. [ADA 2024 11.5c] suggests considering a GLP-1 receptor agonist for cardiovascular risk reduction in the same patient population. If the patient has an eGFR ≥25 mL/min/1.73 m², [ADA 2025 11.5c] recommends a GLP-1 receptor agonist with demonstrated benefit in this population. If the eGFR is lower, dose adjustments may be necessary, and the recommendation from [ADA 2024 11.5c] to consider a GLP-1 receptor agonist still applies.

---

### J190
Question: Should a patient with CKD and active foot ulceration be initiated on an SGLT2 inhibitor?

Reference answer: Active foot disease present: UKKA (2B) advises avoiding initiation and withholding until foot complication resolves.

Answer to grade: The provided guidelines do not specifically address the use of SGLT2 inhibitors in patients with CKD and active foot ulceration. The guidelines focus on the use of SGLT2 inhibitors for reducing CKD progression and cardiovascular events in individuals with type 2 diabetes and CKD, but do not provide specific recommendations for patients with active foot ulcers.

---

### J191
Question: A patient with T2D and CKD (eGFR 35, UACR 450 mg/g) is already on max-tolerated RASi and an SGLT2i. According to KDIGO 2024, can a nonsteroidal MRA be added, and what lab check is required before and after?

Reference answer: Yes (eGFR >25, UACR >30, T2D, on max RASi); it may be added to RASi + SGLT2i (PP 3.8.2), provided serum potassium is consistently normal at baseline and monitored regularly afterward (PP 3.8.3).

Answer to grade: According to KDIGO 2024, a nonsteroidal MRA such as finerenone can be added to the patient's regimen, as they are already on a RASi and an SGLT2i and meet the criteria for T2D and CKD [KDIGO 2024 PP3.8.2]. However, serum potassium levels should be monitored before and after starting finerenone, as this is recommended for patients receiving medications with potential adverse effects, including nonsteroidal MRAs [KDIGO 2024 PP4.1.2]. If the patient's serum potassium level is ≤5.0 mmol/L, finerenone can be considered [KDIGO 2024 R3.8.1].

---

### J192
Question: According to KDIGO 2024, what weekly duration of moderate-intensity physical activity is recommended for adults with CKD?

Reference answer: At least 150 minutes per week of moderate-intensity physical activity, compatible with cardiovascular and physical tolerance (1D).

Answer to grade: [KDIGO 2024 R3.2.2.1] recommends that adults with CKD undertake moderate-intensity physical activity for a cumulative duration of at least 150 minutes per week, or to a level compatible with their cardiovascular and physical tolerance. This recommendation applies to the patient regardless of their specific weekly duration of moderate-intensity physical activity. If the patient has a higher risk of falls, [KDIGO 2024 PP3.2.2.3] advises on the intensity of physical activity and the type of exercises, but this does not apply to the patient as their fall risk is unknown.

---

### J193
Question: A patient with CKD and diabetes is on a maximum-tolerated ACE inhibitor. Should an ARB be added for additional albuminuria reduction?

Reference answer: Any persistent albuminuria: Both NICE and ADA forbid dual ACEi+ARB; instead add SGLT2i / ns-MRA if eligible.

Answer to grade: Based on the evidence, an ARB should be considered for addition to the ACE inhibitor in this patient with CKD and diabetes, as the patient has moderately increased albuminuria (uACR ≥ 33.94 mg/mmol) and is already on a maximum-tolerated ACE inhibitor. [ADA 2025 11.4a] If the patient has hypertension, an ARB can be added to further reduce albuminuria. [KDIGO 2024 PP3.6.1] However, if the patient has a serum potassium level >5.0 mmol/L, the ARB should be stopped or the dose reduced to manage hyperkalemia. [NICE NG203 1.6.18]

---

### J194
Question: In ADA Standards of Care for a patient with T2D, CKD, eGFR 45, and UACR 80 mg/g, how strong is the recommendation for an SGLT2 inhibitor?
The clinician later added: Current ADA 2025.

Reference answer: ADA 2025 supersedes ADA 2024: Grade A recommendation for eGFR >=20.

Answer to grade: [ADA 2025 11.5a] and [ADA 2024 11.5c] both grade the recommendation as A and strongly recommend starting or offering an SGLT2 inhibitor for cardiovascular risk reduction and CKD progression, respectively. Since the patient's eGFR is 45 mL/min/1.73m² and UACR is 80 mg/g, which meet the criteria for both recommendations, the strength of the recommendation is grade A in both cases. [ADA 2024 11.5b] applies only if the UACR is ≤22.62 mg/mmol, which is not the case here, so it does not apply. The recommendation does not apply to [ADA 2024 11.5a] because the UACR is below the threshold of 22.62 mg/mmol, but this guideline is replaced by [ADA 2025 11.5a] which still applies.

---

### J195
Question: A patient with T2D and CKD has eGFR 40 and is on metformin + SGLT2i, but HbA1c remains above individualized target. What does KDIGO 2024 recommend next, and which drug class property should guide selection?
The clinician later added: The patient's urine albumin-to-creatinine ratio (ACR) is 0 mg/mmol. The patient is planning prolonged or intermittent fasting. The patient is not taking an ACE inhibitor or ARB.

Reference answer: Add a long-acting GLP-1 RA (Rec 3.9.1, 1B), prioritizing agents with documented cardiovascular benefits (PP 3.9.1).

Answer to grade: Given the patient's eGFR of 40 mL/min/1.73m², HbA1c above the individualized target, and the presence of T2D and CKD, the KDIGO 2024 guideline recommends starting a GLP-1 receptor agonist (long-acting) [KDIGO 2024 R3.9.1] if the current glycemic targets are not achieved despite metformin and SGLT2i use. Additionally, the guideline suggests starting an SGLT2 inhibitor [KDIGO 2024 R3.7.3] if the patient has not achieved the individualized glycemic target. However, due to the patient's planned prolonged fasting, the SGLT2 inhibitor should be temporarily withheld [KDIGO 2024 PP3.7.2]. The property of the drug class that should guide selection is the potential benefits on kidney function and cardiovascular outcomes, as highlighted by the guideline rationale.
