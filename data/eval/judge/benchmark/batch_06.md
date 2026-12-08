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

### J076
Question: A patient with CKD and T2D develops a 22% rise in serum creatinine 2 weeks after starting an ACE inhibitor. Should it be stopped?

Reference answer: No volume depletion & K+ < 6.0: Both ADA 2025 and NICE NG203 agree: continue RASi without dose reduction. | Volume depletion present: Address volume depletion / reconsider RASi.

Answer to grade: Based on the guidelines provided, the ACE inhibitor should not be stopped in this case. The rise in serum creatinine by 22% is less than the 30% threshold mentioned in both the KDIGO and NICE guidelines. Additionally, the ADA guidelines support the continued use of ACE inhibitors and ARBs for increases in serum creatinine up to 30% in the absence of volume depletion. Therefore, the ACE inhibitor can be continued, and the patient should be monitored closely.

---

### J077
Question: In NICE NG203, if an adult with CKD starts an ACE inhibitor and 10 days later their eGFR drops by 18% (creatinine rises 20%) while K+ is 4.8 mmol/L, should the ACEi dose be modified, and when should repeat labs be checked?
The clinician later added: The patient does not have diabetes. The patient's urine albumin-to-creatinine ratio (ACR) is 84 mg/mmol.

Reference answer: Do not modify the ACEi dose (eGFR drop <25% and creatinine rise <30%). Measurements are repeated 1–2 weeks after starting/dose increase (and K+ <6.0).

Answer to grade: [NICE NG203 1.6.20] The ACE inhibitor dose should not be modified as the eGFR drop is less than 25%. [NICE NG203 1.6.19] Repeat labs should be checked in 1 to 2 weeks. Since the patient's urine albumin-to-creatinine ratio (ACR) is 84 mg/mmol, which is above 30 mg/mmol, the patient should be monitored according to the recommendations for CKD progression. If the patient's ACR increases or eGFR declines further, a nephrology assessment should be considered.

---

### J078
Question: A patient with CKD has a serum potassium of 5.2 mmol/L. Should an ACE inhibitor or ARB be started?

Reference answer: Reversible cause present: Both NICE (1.6.16) and KDIGO advise treating hyperkalemia factors and rechecking K+. | Persistent K+ 5.2: NICE (1.6.15) advises against routine initiation if >5.0; KDIGO favors K+-lowering measures to enable RASi.

Answer to grade: The provided guidelines do not directly address whether an ACE inhibitor or ARB should be started in a patient with CKD and a serum potassium of 5.2 mmol/L. The guidelines focus on the use of ACE inhibitors or ARBs in the context of diabetes and albuminuria, but do not provide specific recommendations for patients with elevated potassium levels.

---

### J079
Question: In ADA 2025, what is the target percentage reduction in urinary albumin recommended for people with CKD and albuminuria >= 300 mg/g?

Reference answer: Aim to reduce urinary albumin by >=30% to slow CKD progression (Grade B).

Answer to grade: [ADA 2025 11.7] recommends aiming for a reduction of urinary albumin by ≥30% in people with CKD and albuminuria ≥300 mg/g to slow CKD progression. This target applies directly to the patient in question, as their uACR is ≥33.94 mg/mmol, which is above the threshold of 300 mg/g. If the patient's albuminuria is already reduced by ≥30%, no further reduction is specifically recommended by this guideline.

---

### J080
Question: A patient with CKD G4 (eGFR 22) has an eGFR estimated from serum creatinine alone. Should cystatin C be measured?
The clinician later added: The patient's eGFR is estimated from serum creatinine alone, and there are extremes of muscle mass which may affect the clinical decision.

Reference answer: KDIGO recommends eGFRcr-cys (1C); NICE advises caution with eGFRcr and reference mGFR if high accuracy needed.

Answer to grade: Given that the patient has CKD G4 and an eGFR estimated from serum creatinine alone, the KDIGO 2024 guideline recommends considering the use of cystatin C-based eGFR (eGFRcys) in specific circumstances [KDIGO 2024 PP1.2.2.6]. If the patient is at risk for CKD and cystatin C is available, the GFR category should be estimated from the combination of creatinine and cystatin C (eGFRcr-cys) [KDIGO 2024 R1.1.2.1]. However, if the patient's muscle mass is not a concern, the eGFR from creatinine alone may suffice. If the patient has extreme muscle mass variability, eGFRcr-cys could provide a more accurate estimate [KDIGO 2024 R1.2.2.1].

---

### J081
Question: Should a patient with CKD and cardiovascular disease receive low-dose aspirin?

Reference answer: Established ischemic CVD: Both KDIGO and NICE support low-dose aspirin / antiplatelet (monitor bleeding risk if multiple agents). | No established CVD: Secondary prevention indication not met.

Answer to grade: The guidelines provide strong recommendations for the use of low-dose aspirin in patients with CKD and established ischemic cardiovascular disease for secondary prevention. However, there is insufficient evidence to support the use of low-dose aspirin in patients with CKD without prior ischemic cardiovascular disease for primary prevention. The guidelines suggest that the balance of benefits and risks is uncertain in this population, and large RCTs are ongoing.

---

### J082
Question: A patient with T2D and CKD has eGFR 40 and is on metformin + SGLT2i, but HbA1c remains above individualized target. What does KDIGO 2024 recommend next, and which drug class property should guide selection?
The clinician later added: The patient's urine albumin-to-creatinine ratio (ACR) is 23.8 mg/mmol. The patient is planning prolonged or intermittent fasting. The patient is taking an ACE inhibitor or ARB.

Reference answer: Add a long-acting GLP-1 RA (Rec 3.9.1, 1B), prioritizing agents with documented cardiovascular benefits (PP 3.9.1).

Answer to grade: Based on the evidence, the KDIGO 2024 guideline recommends withholding the SGLT2 inhibitor during prolonged fasting [KDIGO 2024 PP3.7.2]. Additionally, the guideline suggests starting or offering finerenone (a nonsteroidal MRA) in combination with an ACE inhibitor or ARB [KDIGO 2024 PP3.8.2]. If the patient's serum potassium level is <5.0 mmol/L, the clinician should aim for an ACE inhibitor or ARB at the highest approved dose that is tolerated [KDIGO 2024 PP3.6.1]. If the serum potassium level is ≥5.0 mmol/L, the clinician should manage hyperkalemia with potassium-lowering measures rather than reducing or stopping the RASi [KDIGO 2024 PP3.6.3]. A GLP-1 receptor agonist may also be started or offered if the individualized glycemic target is not achieved [KDIGO 2024 R3.9.1].

---

### J083
Question: According to UKKA 2023, which three populations are excluded from the general Grade 1A SGLT2i initiation recommendation, and what is the rule for polycystic kidney disease or kidney transplant vs type 1 diabetes?

Reference answer: Polycystic kidney disease, type 1 diabetes, and kidney transplant recipients are excluded from the general 1A recommendation; in T1DM, SGLT2i should only be initiated under strict diabetes team direction (1C).

Answer to grade: According to UKKA 2023, the three populations excluded from the general Grade 1A SGLT2i initiation recommendation are people with polycystic kidney disease, type 1 diabetes, and a kidney transplant. For polycystic kidney disease or kidney transplant versus type 1 diabetes, the guideline states that SGLT2i should not be initiated in people with type 1 diabetes, while the recommendation for polycystic kidney disease or kidney transplant is that SGLT2i does not apply to this patient due to the exclusion.

---

### J084
Question: A patient with CKD and T2D develops a 22% rise in serum creatinine 2 weeks after starting an ACE inhibitor. Should it be stopped?

Reference answer: No volume depletion & K+ < 6.0: Both ADA 2025 and NICE NG203 agree: continue RASi without dose reduction. | Volume depletion present: Address volume depletion / reconsider RASi.

Answer to grade: According to KDIGO 2024 (Recommendation 10.1.2), a 25% increase in serum creatinine should prompt a review, but a 22% rise may not necessarily warrant discontinuation of the ACE inhibitor. The rise could be due to transient factors, and the drug should be re-evaluated in a few weeks. However, NICE NG203 does not provide specific guidance on this exact scenario, so the decision should be made considering the overall clinical context.

---

### J085
Question: A patient with T2D and CKD has eGFR 40 and is on metformin + SGLT2i, but HbA1c remains above individualized target. What does KDIGO 2024 recommend next, and which drug class property should guide selection?

Reference answer: Add a long-acting GLP-1 RA (Rec 3.9.1, 1B), prioritizing agents with documented cardiovascular benefits (PP 3.9.1).

Answer to grade: According to the KDIGO 2024 guideline, the next step for a patient with T2D and CKD with an eGFR of 40 and who is already on metformin and SGLT2i but has an HbA1c above the individualized target, is to consider adding a glucagon-like peptide 1 (GLP-1) agonist, provided the eGFR is at least 25 mL/min/1.73 m². This recommendation is based on the desire to mitigate risks of CKD progression and cardiovascular events. The property of the GLP-1 RAs that should guide selection is their ability to provide cardiovascular protection, though dose adjustments may be necessary at lower eGFR levels.

---

### J086
Question: What dietary protein intake does ADA 2025 recommend for patients on dialysis?

Reference answer: 1.0–1.2 g/kg/day of dietary protein intake should be considered for individuals on dialysis (Grade B).

Answer to grade: According to the ADA 2025 guidelines, for individuals on dialysis, protein intake of 1.0–1.2 g/kg/day should be considered. This recommendation is based on the need to address protein-energy wasting, which is a significant issue for some patients on dialysis.

---

### J087
Question: According to KDIGO 2024, when should an adult with CKD and proteinuria avoid a low-protein diet, and what high-protein threshold should be avoided?

Reference answer: Avoid low/very low-protein diets in metabolically unstable people (and consider higher targets in older adults with frailty/sarcopenia); avoid high protein intake >1.3 g/kg/day.

Answer to grade: According to KDIGO 2024, an adult with CKD and proteinuria should avoid a low-protein diet, as the guideline states to avoid high protein intake >1.3 g/kg/day in adults at risk of progression [KDIGO 2024 PP3.3.1.1]. The guideline also suggests maintaining a protein intake of 0.8 g/kg body weight/day in adults with CKD G3–G5, but this applies only if the patient's CKD stage is G3a, G3b, G4, or G5 [KDIGO 2024 R3.3.1.1]. If the patient is metabolically unstable, a low- or very low-protein diet should be avoided [KDIGO 2024 PP3.3.1.3]. The guideline does not specify a high-protein threshold beyond 1.3 g/kg/day, but it suggests considering a very low-protein diet (0.3-0.4 g/kg body weight/d) supplemented with essential amino acids or ketoacid analogs under close supervision if the patient is willing and able and at risk of kidney failure [KDIGO 2024 PP3.3.1.2].

---

### J088
Question: Should a patient with CKD and eGFR 55 mL/min/1.73m2 be started on a statin?

Reference answer: Age >= 50, non-dialysis: KDIGO 3.15.1.1 recommends statin or statin/ezetimibe (1A). | Age 18–49: KDIGO 3.15.1.3 requires CAD, diabetes, prior stroke, or >10% 10-yr CV risk.

Answer to grade: The recommendation to start a statin for this patient with CKD and an eGFR of 55 mL/min/1.73m² depends on the patient's age. If the patient is 50 years or older, a statin or statin/ezetimibe combination is recommended [KDIGO 2024 R3.15.1.1, 1A]. If the patient is between 18 and 49 years old, statin treatment is suggested if the patient has one or more of the following conditions: known coronary disease, diabetes, prior ischemic stroke, or an estimated 10-year incidence of coronary death or nonfatal myocardial infarction >10% [KDIGO 2024 R3.15.1.3, 2A]. If the 10-year risk is <10%, a lower threshold may be appropriate [KDIGO 2024 PP3.15.1.3, n/a].

---

### J089
Question: A patient with CKD has eGFR 52 mL/min/1.73m2. Should they be started on an SGLT2 inhibitor?
The clinician later added: The patient does not have diabetes and ACR is less than 22.6 mg/mmol.

Reference answer: NICE NG203 (1.6.9) does NOT cover initiation here (and UKKA 1A requires ACR >=25 or symptomatic HF).

Answer to grade: The recommendation to start an SGLT2 inhibitor does not apply to this patient because they do not have diabetes (diabetes_type = none). The guidelines recommend starting an SGLT2 inhibitor in people without diabetes with an eGFR ≥ 20 mL/min/1.73 m² and a urinary albumin-to-creatinine ratio (uACR) ≥ 25 mg/mmol, or in those with symptomatic heart failure. Since the patient's uACR is less than 22.6 mg/mmol, and they do not have diabetes, the guidelines do not support starting an SGLT2 inhibitor in this case.

---

### J090
Question: A patient with CKD has a serum potassium of 5.2 mmol/L. Should an ACE inhibitor or ARB be started?
The clinician later added: The patient's serum potassium is 5.2 mmol/L.

Reference answer: NICE (1.6.15) advises against routine initiation if >5.0; KDIGO favors K+-lowering measures to enable RASi.

Answer to grade: Given the patient's serum potassium of 5.2 mmol/L, the recommendation from NICE NG203 [1.6.15] is to avoid starting an ACE inhibitor or ARB. This applies because the patient's pretreatment potassium level is greater than 5.0 mmol/L. Depending on the patient's urine albumin-to-creatinine ratio (uACR), the recommendation could change: if uACR < 3 mg/mmol, do not use an ACE inhibitor or ARB; if uACR 3–30 mg/mmol, do not use an ACE inhibitor or ARB; if uACR 30–70 mg/mmol, monitor eGFR and ACR; if uACR ≥ 70 mg/mmol, refer for nephrology assessment and consider starting an ACE inhibitor or ARB. The patient's uACR is not known, so the exact recommendation cannot be determined.
