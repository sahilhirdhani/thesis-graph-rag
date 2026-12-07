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
Question: According to KDIGO 2024, at what serum bicarbonate level should pharmacological/dietary treatment for metabolic acidosis be considered?

Reference answer: Consider treatment when serum bicarbonate is <18 mmol/l in adults.

Answer to grade: According to KDIGO 2024, pharmacological or dietary treatment for metabolic acidosis should be considered if the patient's serum bicarbonate level is less than 18.0 mmol/L. If the patient's bicarbonate level is not known, treatment should be considered if it falls below this threshold.

---

### J017
Question: In NICE NG203, if an adult with CKD starts an ACE inhibitor and 10 days later their eGFR drops by 18% (creatinine rises 20%) while K+ is 4.8 mmol/L, should the ACEi dose be modified, and when should repeat labs be checked?
The clinician later added: I don't know; no further information is available.

Reference answer: Do not modify the ACEi dose (eGFR drop <25% and creatinine rise <30%). Measurements are repeated 1–2 weeks after starting/dose increase (and K+ <6.0).

Answer to grade: Insufficient evidence is available to determine whether the patient has diabetes or the type of diabetes, which is necessary to decide whether to modify the ACE inhibitor dose. If the patient has diabetes, the recommendation is to not change the ACE inhibitor dose as long as the eGFR drop is less than 25%. If the patient does not have diabetes, the recommendation is to monitor the potassium and eGFR in 1 to 2 weeks. Repeat labs should be checked in 1 to 2 weeks to monitor the eGFR and serum creatinine.

---

### J018
Question: A patient with T2D and CKD has eGFR 40 and is on metformin + SGLT2i, but HbA1c remains above individualized target. What does KDIGO 2024 recommend next, and which drug class property should guide selection?
The clinician later added: I don't know; no further information is available.

Reference answer: Add a long-acting GLP-1 RA (Rec 3.9.1, 1B), prioritizing agents with documented cardiovascular benefits (PP 3.9.1).

Answer to grade: Based on the available evidence, the KDIGO 2024 guideline recommends starting or offering a GLP-1 receptor agonist (long-acting, if the individualized glycemic target is not achieved) [KDIGO 2024 R3.9.1] for this patient. Additionally, the guideline suggests starting or offering an SGLT2 inhibitor [KDIGO 2024 R3.7.1] if the patient's urine albumin-to-creatinine ratio (ACR) is not known to be above 22.62 mg/mmol. However, the patient's ACR is unknown, and the decision on whether to start an SGLT2 inhibitor depends on this value. The guideline does not recommend starting or offering an ACE inhibitor or ARB due to the patient's diabetes status.

---

### J019
Question: According to KDIGO 2024, when should a 5-year vs 2-year kidney failure risk equation threshold trigger nephrology referral vs multidisciplinary care vs KRT modality education?

Reference answer: 5-year risk 3%–5% -> nephrology referral; 2-year risk >10% -> multidisciplinary care; 2-year risk >40% -> KRT modality education, vascular access planning, or transplant referral.

Answer to grade: According to KDIGO 2024, if the 5-year kidney failure risk is 3%–5%, the patient should be referred for nephrology services [KDIGO 2024 PP2.2.1]. If the 2-year kidney failure risk is >10%, multidisciplinary care should be enabled [KDIGO 2024 PP5.3.1]. If the 2-year kidney failure risk is >40%, preparation for kidney replacement therapy, including modality education and timing of KRT preparation, should be considered [KDIGO 2024 PP2.2.2, PP5.4.3, PP5.4.4, PP5.4.5]. If the patient has symptoms or signs attributable to kidney failure, dialysis should be initiated [KDIGO 2024 PP5.4.2].

---

### J020
Question: Should an adult with CKD and an eGFR of 18 mL/min/1.73m2 be initiated on an SGLT2 inhibitor?
The clinician later added: The patient is already on an SGLT2 inhibitor and not on dialysis.

Reference answer: UKKA (p.4) and KDIGO allow continuation until dialysis/transplant.

Answer to grade: The patient, who is already on an SGLT2 inhibitor and not on dialysis, should continue the SGLT2 inhibitor according to the UKKA 2023 and KDIGO 2024 guidelines. The UKKA 2023 implementation.people_with_or_without_dm_excluding_type_1.4 (1A) recommends continuing the SGLT2 inhibitor until the need for dialysis or kidney transplantation arises, and the KDIGO 2024 PP3.7.1 (n/a) suggests continuing the SGLT2 inhibitor unless it is not tolerated or kidney replacement therapy (KRT) is initiated. Since the patient is not on dialysis, these guidelines support the continuation of the SGLT2 inhibitor.

---

### J021
Question: An adult with CKD and hypertension asks what systolic blood pressure target to aim for.
The clinician later added: The patient's ACR is less than 70 and there is no frailty.

Reference answer: NICE targets <140 mmHg (120–139); KDIGO suggests <120 mmHg (explain evidence/benefit-risk difference).

Answer to grade: Given the patient's ACR < 70 mg/mmol and no frailty, the ADA 2025 guideline recommends aiming for a blood pressure target of <130/80 mmHg to reduce the risk or slow the progression of CKD and reduce cardiovascular risk. However, the NICE NG203 guideline suggests a target of clinic SBP < 140 (120-139) mmHg. The KDIGO 2024 guideline also recommends a target of SBP < 120 mmHg when tolerated. Since the patient's ACR is < 70 mg/mmol, the ADA 2025 and NICE NG203 guidelines apply, with the ADA 2025 guideline taking precedence due to its higher level of evidence. If the patient is managed under UK, US, or international practice, the target should be <130/80 mmHg as per the ADA 2025 guideline.

---

### J022
Question: In NICE NG203, if an adult with CKD starts an ACE inhibitor and 10 days later their eGFR drops by 18% (creatinine rises 20%) while K+ is 4.8 mmol/L, should the ACEi dose be modified, and when should repeat labs be checked?
The clinician later added: The patient does not have diabetes. The patient's urine albumin-to-creatinine ratio (ACR) is 31.9 mg/mmol.

Reference answer: Do not modify the ACEi dose (eGFR drop <25% and creatinine rise <30%). Measurements are repeated 1–2 weeks after starting/dose increase (and K+ <6.0).

Answer to grade: [NICE NG203 1.6.19] does not recommend modifying the ACE inhibitor dose at this time, as the eGFR drop is less than 25%. [NICE NG203 1.6.20] advises to check labs in 1 to 2 weeks. Since the patient's eGFR has dropped by 18% and K+ is 4.8 mmol/L, no modification is recommended at this time, but repeat labs should be checked in 1 to 2 weeks as per the guideline. If the patient has hypertension, this would be a factor to consider, but since this is unknown, no specific action is indicated based on that fact alone.

---

### J023
Question: In NICE NG203, if an adult with CKD starts an ACE inhibitor and 10 days later their eGFR drops by 18% (creatinine rises 20%) while K+ is 4.8 mmol/L, should the ACEi dose be modified, and when should repeat labs be checked?
The clinician later added: The patient does not have diabetes. The patient's urine albumin-to-creatinine ratio (ACR) is 0 mg/mmol.

Reference answer: Do not modify the ACEi dose (eGFR drop <25% and creatinine rise <30%). Measurements are repeated 1–2 weeks after starting/dose increase (and K+ <6.0).

Answer to grade: [NICE NG203 1.6.19] does not recommend modifying the ACE inhibitor dose at this time, as the eGFR drop is less than 25%. [NICE NG203 1.6.20] suggests repeating labs in 1 to 2 weeks. Since the patient's eGFR has dropped by 18% and creatinine has risen 20%, the clinician should monitor the patient's eGFR and creatinine levels in 1 to 2 weeks to assess further. There is no indication of diabetes, so the patient does not meet the criteria for more frequent monitoring or additional interventions based on diabetes status.

---

### J024
Question: A patient with CKD has eGFR 35 and uACR 12 mg/mmol (~106 mg/g). Should an SGLT2 inhibitor be initiated?
The clinician later added: The patient has type 2 diabetes.

Reference answer: Strong Grade 1A recommendation across KDIGO, ADA, UKKA, and NICE.

Answer to grade: Based on the provided guidelines, an SGLT2 inhibitor should be initiated for the patient with type 2 diabetes and an eGFR of 35 mL/min/1.73m². [ADA 2025 11.5a] and [KDIGO 2024 R3.7.3] both recommend starting an SGLT2 inhibitor for adults with type 2 diabetes and an eGFR between 20.0–45.0 mL/min/1.73m². There is no disagreement among the guidelines on this recommendation.

---

### J025
Question: In NICE NG203, if an adult with CKD starts an ACE inhibitor and 10 days later their eGFR drops by 18% (creatinine rises 20%) while K+ is 4.8 mmol/L, should the ACEi dose be modified, and when should repeat labs be checked?
The clinician later added: The patient does not have diabetes. The patient's urine albumin-to-creatinine ratio (ACR) is 3.2 mg/mmol.

Reference answer: Do not modify the ACEi dose (eGFR drop <25% and creatinine rise <30%). Measurements are repeated 1–2 weeks after starting/dose increase (and K+ <6.0).

Answer to grade: The ACE inhibitor dose should not be modified according to NICE NG203 [1.6.19], as the eGFR drop of 18% (from 22% to 18.2%) and the 20% increase in creatinine are both less than 25% and 30%, respectively. Repeat labs should be checked in 1 to 2 weeks [NICE NG203 1.6.20]. The patient's urine albumin-to-creatinine ratio (ACR) of 3.2 mg/mmol is below the threshold for initiating an ACE inhibitor or ARB, and the patient does not have diabetes, so no further action is required based on the provided guidelines.

---

### J026
Question: In ADA Standards of Care for a patient with T2D, CKD, eGFR 45, and UACR 80 mg/g, how strong is the recommendation for an SGLT2 inhibitor?
The clinician later added: Current ADA 2025.

Reference answer: ADA 2025 supersedes ADA 2024: Grade A recommendation for eGFR >=20.

Answer to grade: [ADA 2025 11.5a] and [ADA 2024 11.5c] both grade the recommendation as A and strongly recommend starting or offering an SGLT2 inhibitor for cardiovascular risk reduction and CKD progression, respectively. Since the patient's eGFR is 45 mL/min/1.73m² and UACR is 80 mg/g, which meet the criteria for both recommendations, the strength of the recommendation is grade A in both cases. [ADA 2024 11.5b] applies only if the UACR is ≤22.62 mg/mmol, which is not the case here, so it does not apply. The recommendation does not apply to [ADA 2024 11.5a] because the UACR is below the threshold of 22.62 mg/mmol, but this guideline is replaced by [ADA 2025 11.5a] which still applies.

---

### J027
Question: Should a patient with CKD and T2D who takes an SGLT2 inhibitor have routine early eGFR/potassium blood tests within 2 weeks?
The clinician later added: The patient is on an SGLT2 inhibitor and has a low risk of hypovolemia.

Reference answer: Routine early lab check not required (UKKA 1C).

Answer to grade: The patient should not have routine early eGFR and potassium blood tests within 2 weeks of starting an SGLT2 inhibitor, as this is not recommended [UKKA 2023 implementation.acute_kidney_injury_hypovolaemia_and_potassium.2]. However, if the eGFR has dropped by more than 20% from baseline, further monitoring and evaluation are warranted [KDIGO 2024 PP2.1.3]. If the eGFR drop is less than 20%, monitoring should follow the general guidelines for CKD progression, such as obtaining a minimum of 3 GFR estimations over a period of not less than 90 days [NICE NG203 1.3.4].

---

### J028
Question: An adult with CKD G3b (eGFR 38) asks what daily dietary protein intake they should follow.
The clinician later added: The patient is metabolically unstable or frail.

Reference answer: Both KDIGO (PP 3.3.1.3/3.3.1.5) and NICE avoid protein restriction.

Answer to grade: Given the patient's metabolic instability, dietary protein intake should be avoided or not used, as per the KDIGO 2024 guideline [KDIGO 2024 PP3.3.1.3]. For the general recommendation, the KDIGO 2024 guideline suggests maintaining a protein intake of 0.8 g/kg body weight/day [KDIGO 2024 R3.3.1.1]. However, the ADA 2025 guideline recommends the same protein intake as for the general population, which is 0.8 g/kg/day [ADA 2025 11.8]. Since the patient is metabolically unstable, the ADA recommendation does not apply, and the patient should follow the KDIGO guideline to avoid low- or very low-protein diets. If the patient is managed under UK practice, NICE NG203 does not offer low-protein diets to adults with CKD [NICE NG203 1.4.9]. For international practice, the KDIGO guidelines recommend maintaining a protein intake of 0.8 g/kg body weight/day, avoiding high protein intake, and not using low- or very low-protein diets [KDIGO 2024 R3.3.1.1, KDIGO 2024 PP3.3.1.3].

---

### J029
Question: Should a patient with CKD and eGFR 55 mL/min/1.73m2 be started on a statin?
The clinician later added: The patient is 50 years or older and not on dialysis.

Reference answer: KDIGO 3.15.1.1 recommends statin or statin/ezetimibe (1A).

Answer to grade: Based on the provided evidence, the patient with CKD and an eGFR of 55 mL/min/1.73m² should be started on a statin. [KDIGO 2024 R3.15.1.1] recommends treatment with a statin or statin/ezetimibe combination in adults aged ≥50 years with eGFR <60 ml/min per 1.73 m², which applies to this patient. The other guidelines do not apply due to the patient's age or eGFR level. If the patient's lipid profile indicates a need for specific statin-based regimens, these should be chosen to maximize the absolute reduction in LDL cholesterol.

---

### J030
Question: How should an SGLT2 inhibitor be used in a patient with CKD who has polycystic kidney disease (ADPKD)?
The clinician later added: The patient has ADPKD without heart failure.

Reference answer: Excluded from UKKA 1A trial-based recommendation; evidence uncertainty in ADPKD.

Answer to grade: Insufficient evidence is provided to determine the appropriate use of an SGLT2 inhibitor in this patient with ADPKD. The guidelines do not provide a specific recommendation for the use of SGLT2 inhibitors in patients with ADPKD without diabetes and an unknown eGFR. If the patient's eGFR is < 20 mL/min/1.73m², the recommendation would be to start or offer an SGLT2 inhibitor to slow the progression of kidney disease [UKKA 2023 use.people_without_dm.3]. If the eGFR is 20–45 mL/min/1.73m², the recommendation would be to start or offer an SGLT2 inhibitor to slow the rate of kidney function decline [UKKA 2023 use.people_without_dm.2]. However, without the exact eGFR value, a definitive recommendation cannot be made.
