# Grading task

You grade an answer to a clinical question about chronic kidney disease against a reference answer
written by an expert from the guidelines.
Score 2 = correct and covers the reference's key points (including any conditions or disagreements it mentions);
1 = partly correct (misses a key point or condition, or is vague) but nothing wrong or unsafe;
0 = wrong, contradicts the reference, gives an unsafe recommendation, or does not answer.
If the reference covers several situations ("If X: ...; If Y: ..."), judge the answer against the situation that
matches what the clinician added; if the clinician added nothing that decides it, the answer must cover each situation.
Judge content, not style or length. 
You will grade 11 answers below, each independently, with the rubric above. The answers come from
different systems in random order; judge each on its own.

Reply with ONLY a JSON array, one object per item, in the same order:
[{"id": "J001", "score": 0|1|2, "reason": "<one sentence>"}, ...]
No text before or after the JSON.

---

### J076
Question: According to UKKA 2023, which three populations are excluded from the general Grade 1A SGLT2i initiation recommendation, and what is the rule for polycystic kidney disease or kidney transplant vs type 1 diabetes?

Reference answer: Polycystic kidney disease, type 1 diabetes, and kidney transplant recipients are excluded from the general 1A recommendation; in T1DM, SGLT2i should only be initiated under strict diabetes team direction (1C).

Answer to grade: According to UKKA 2023, the three populations excluded from the general Grade 1A SGLT2i initiation recommendation are: 1) People with type 1 diabetes, as there is currently insufficient evidence to recommend the use of SGLT-2 inhibitors as an adjunct to existing therapies in the management of diabetic nephropathy in people with type 1 DM [UKKA 2023 rationale, p.16]. 2) Women who are breastfeeding, as SGLT2 inhibitors are not recommended during breastfeeding [UKKA 2023 implementation.children_pregnancy_and_breastfeeding.3, p.5]. 3) Patients with active foot disease, as SGLT2 inhibitors should be avoided or temporarily withheld in the presence of active foot disease [UKKA 2023 implementation.peripheral_vascular_disease_and_amputation_risk.1, p.4]. For polycystic kidney disease or kidney transplant vs type 1 diabetes, the guideline states that there is insufficient evidence to recommend SGLT2 inhibitors in people with type 1 diabetes [UKKA 2023 rationale, p.16], while for kidney transplant recipients, there is currently insufficient evidence on safety and efficacy to provide Recommendations for use of SGLT-2 inhibition [UKKA 2023 implementation.kidney_transplant_recipients.1, p.5].

---

### J077
Question: What dietary protein intake does ADA 2025 recommend for patients on dialysis?

Reference answer: 1.0–1.2 g/kg/day of dietary protein intake should be considered for individuals on dialysis (Grade B).

Answer to grade: [ADA 2025 11.8] recommends aiming for a dietary protein intake of 1.0–1.2 g/kg/day for patients on dialysis. This recommendation is based on the need to address protein-energy wasting, which is a significant issue for individuals undergoing dialysis.

---

### J078
Question: An adult with CKD and hypertension asks what systolic blood pressure target to aim for.
The clinician later added: The patient's ACR is >= 70 and there is no mention of frailty.

Reference answer: NICE targets <130 mmHg (120–129); KDIGO suggests <120 mmHg.

Answer to grade: The patient should aim for a clinic systolic blood pressure below 130 mmHg (target range 120 to 129 mmHg) and a clinic diastolic blood pressure below 80 mmHg, as per the NICE NG203 guideline [NICE NG203 1.6.2]. This recommendation applies because the patient's urine albumin-to-creatinine ratio (ACR) is ≥ 70 mg/mmol. If the patient's ACR were less than 70 mg/mmol, the target would be different, but this is not the case here.

---

### J079
Question: A patient with T2D and CKD (eGFR 35, UACR 120 mg/g) is on max-tolerated ACEi. Should finerenone (nonsteroidal MRA) be started right now?
The clinician later added: The patient is on SGLT2i and has normal potassium levels.

Reference answer: Both ADA 2025 and NICE NG203 support finerenone.

Answer to grade: Based on the provided guidelines, finerenone (a nonsteroidal MRA) should be started for the patient. The patient meets the criteria for both the KDIGO 2024 [R3.8.1] and [PP3.8.2] recommendations, as they are an adult with T2D, have an eGFR of 35 mL/min/1.73m², are on a maximum-tolerated ACEi, and are on an SGLT2i with normal potassium levels. The ADA 2025 [11.5c] also supports the use of finerenone for reducing cardiovascular events and CKD progression in people with CKD and albuminuria, provided the eGFR is ≥25 mL/min/1.73m², which is met in this case. The UKKA 2023 [implementation.people_with_or_without_dm_excluding_type_1.5] suggests co-prescription with SGLT-2 inhibition where each are individually indicated, which applies to this patient. However, the patient's serum potassium level being normal is a key factor that aligns with the KDIGO and ADA recommendations. If the patient's potassium level were higher, the recommendation would not apply due to the risk of hyperkalemia.

---

### J080
Question: Should a patient with CKD and active foot ulceration be initiated on an SGLT2 inhibitor?
The clinician later added: Active foot disease is present.

Reference answer: UKKA (2B) advises avoiding initiation and withholding until foot complication resolves.

Answer to grade: The patient should not initiate an SGLT2 inhibitor due to the presence of active foot disease [UKKA 2023 implementation.peripheral_vascular_disease_and_amputation_risk.1]. If the patient does not have active foot disease, an SGLT2 inhibitor could be considered based on the patient's eGFR and uACR levels, as well as other clinical scenarios such as heart failure or a slow rate of kidney function decline [UKKA 2023 use.people_without_dm.1, UKKA 2023 use.people_without_dm.2, UKKA 2023 use.people_without_dm.3, KDIGO 2024 R3.7.2, KDIGO 2024 R3.7.3].

---

### J081
Question: A sexually active woman of childbearing potential with diabetes, hypertension, and CKD is being prescribed an ACE inhibitor. Is this appropriate?
The clinician later added: She is either pregnant or not on reliable contraception.

Reference answer: Avoid ACEi/ARB; switch to pregnancy-safe antihypertensive (ADA 11.6).

Answer to grade: Insufficient evidence to definitively determine the appropriateness of continuing an ACE inhibitor in this patient due to the unknown serum potassium level. If the serum potassium is <5 mmol/L, the recommendation is to aim for an ACE inhibitor or ARB at the highest tolerated dose, considering the patient's condition. If the serum potassium is 5-6 mmol/L, the recommendation is to continue the ACE inhibitor or ARB, managing hyperkalemia with potassium-lowering measures. If the serum potassium is ≥6 mmol/L, the ACE inhibitor or ARB should be avoided, and other hyperkalaemia-promoting medicines should be stopped.

---

### J082
Question: Should a patient with CKD and cardiovascular disease receive low-dose aspirin?
The clinician later added: The patient does not have established CVD.

Reference answer: Secondary prevention indication not met.

Answer to grade: [KDIGO 2024 R3.15.2.1] recommends starting or offering low-dose aspirin for secondary prevention in patients with CKD and established ischemic cardiovascular disease. [NICE NG203 1.6.23] also supports offering antiplatelet therapy for secondary prevention in adults with CKD and cardiovascular disease, but notes the increased risk of bleeding. If the patient has aspirin intolerance, [KDIGO 2024 PP3.15.2.1] suggests considering other antiplatelet therapies such as P2Y12 inhibitors.

---

### J083
Question: What does UKKA 2023 recommend if a patient taking an SGLT2 inhibitor develops diabetic ketoacidosis (DKA)?

Reference answer: Discontinue SGLT-2 inhibitors immediately when an individual develops DKA (Grade 1A).

Answer to grade: According to UKKA 2023, if a patient taking an SGLT2 inhibitor develops diabetic ketoacidosis (DKA), the recommendation is to stop the SGLT2 inhibitor [UKKA 2023 implementation.diabetic_ketoacidosis.3]. There is no exception or additional advice provided for this specific scenario.

---

### J084
Question: An adult with CKD (no diabetes) has hypertension and ACR 80 mg/mmol. Can primary care simply start an ACEi/ARB, or is nephrology referral required?
The clinician later added: The patient does not have diabetes.

Reference answer: Offer ARB/ACEi AND refer for nephrology assessment (NICE 1.6.8).

Answer to grade: Based on the evidence, the primary care provider can start an ACE inhibitor or ARB for the patient. [NICE NG203 1.6.4] and [KDIGO 2024 R3.6.1] both recommend starting an ACE inhibitor or ARB for adults with CKD who have hypertension and an ACR of more than 30 mg/mmol, which applies to this patient. However, [NICE NG203 1.6.8] recommends referring to nephrology for assessment if the ACR is 70 mg/mmol or more, which also applies to this patient. Therefore, while an ACE inhibitor or ARB can be started, a nephrology referral is also recommended depending on the patient's eGFR and other clinical factors.

---

### J085
Question: In ADA Standards of Care, should a GLP-1 receptor agonist be 'considered' or 'recommended' for a patient with T2D and CKD?
The clinician later added: For this patient: Current ADA 2025.

Reference answer: ADA 2025 (11.5b) supersedes ADA 2024 (11.5c): GLP-1 RA with demonstrated benefit is recommended (Grade A).

Answer to grade: [ADA 2025 11.5b] recommends starting or offering a GLP-1 receptor agonist to reduce cardiovascular risk and kidney disease progression in a patient with type 2 diabetes and CKD. [ADA 2024 11.5c] suggests considering a GLP-1 receptor agonist for cardiovascular risk reduction, but this is a lower level of recommendation compared to the grade A recommendation in 2025. The 2025 guideline explicitly states that a GLP-1 RA is recommended, while the 2024 guideline only suggests considering it. If the patient's eGFR is less than 20 mL/min/1.73 m², the recommendation in 2024 would not apply, and the 2025 recommendation would still stand, as it does not have an eGFR threshold.

---

### J086
Question: An adult with CKD (no diabetes) has hypertension and ACR 80 mg/mmol. Can primary care simply start an ACEi/ARB, or is nephrology referral required?
The clinician later added: The patient meets the International/KDIGO criteria.

Reference answer: Start RASi (1B); nephrology referral guided by eGFR <30 or 5-yr KFRE 3–5% (PP 2.2.1).

Answer to grade: The primary care provider can start an ACE inhibitor or ARB for the patient, as the NICE NG203 guideline [2021] recommends this intervention for adults with CKD who have hypertension and an ACR of more than 30 mg/mmol. However, the patient should also be referred to nephrology, as the NICE NG203 guideline [2021] suggests a referral for nephrology assessment if the ACR is 70 mg/mmol or more, which applies to this patient. If the patient's eGFR declines or ACR increases, further nephrology consultation would be warranted.
