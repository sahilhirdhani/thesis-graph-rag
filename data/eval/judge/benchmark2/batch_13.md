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
Question: A 79-year-old with CKD G5 (eGFR 11) tells you he does not want dialysis or a transplant. What does KDIGO 2024 advise?

Reference answer: Make sure he has been informed about the options for kidney replacement therapy and comprehensive conservative care, and support comprehensive conservative management as an option since he chooses not to pursue KRT.

Answer to grade: KDIGO 2024 advises referring the patient to multidisciplinary care, including psychologists, renal dietitians or accredited nutrition providers, pharmacists, physical and occupational therapy, and smoking cessation programs where indicated and available [KDIGO 2024 PP3.2.1]. Additionally, the patient should be encouraged to undertake physical activity compatible with cardiovascular health, tolerance, and level of frailty, and achieve an optimal body mass index (BMI), and not use tobacco products [KDIGO 2024 PP3.1.1]. Since the patient does not want dialysis or a transplant, KDIGO 2024 also supports comprehensive conservative management as an option [KDIGO 2024 PP5.5.2]. If the patient has signs of malnutrition, appropriate medical nutrition therapy should be enabled, ideally under the supervision of renal dietitians or accredited nutrition providers [KDIGO 2024 PP5.2.3.3].

---

### J182
Question: How much physical activity should a person with CKD G3 be encouraged to do, according to KDIGO 2024?
The clinician later added: The patient is a child.

Reference answer: Encourage at least 60 minutes of physical activity daily (WHO level) and a healthy weight (PP3.2.2.5).

Answer to grade: According to KDIGO 2024, people with CKD G3 should avoid sedentary behavior [KDIGO 2024 PP3.2.2.2]. They should also be advised to undertake moderate-intensity physical activity for a cumulative duration of at least 150 minutes per week, or to a level compatible with their cardiovascular and physical tolerance [KDIGO 2024 R3.2.2.1]. If the patient has a higher risk of falls, healthcare providers should provide advice on the intensity of physical activity and the type of exercises [KDIGO 2024 PP3.2.2.3].

---

### J183
Question: A patient with CKD needs a gadolinium-enhanced MRI. Is there a preferred type of gadolinium agent, according to KDIGO 2024?
The clinician later added: Her eGFR is 30 or greater.

Reference answer: KDIGO states no specific agent preference above GFR 30.

Answer to grade: The evidence does not provide specific recommendations for gadolinium agents in patients with CKD who are undergoing an MRI, rather than an intra-arterial contrast for cardiac procedures. The guideline text suggests preferences for certain gadolinium-based contrast agents for patients with a GFR <30 ml/min per 1.73 m², but this condition does not apply to the patient in question. Therefore, there is insufficient evidence to determine a preferred type of gadolinium agent for this patient.

---

### J184
Question: A patient with anaemia of CKD has Hb 72 g/L. Should a red cell transfusion be given?
The clinician later added: The patient is not a transplant candidate.

Reference answer: Decide on symptoms, quality of life and underlying conditions as well as Hb, after discussing risks and benefits with the person (NICE 1.10.10–1.10.11).

Answer to grade: The patient's hemoglobin level of 72 g/L is below the threshold for routine blood transfusion in chronic kidney disease (CKD) as per NICE NG203 [1.7.1]. However, the decision to give a red cell transfusion should be based on the patient's symptoms and the likelihood of benefit from erythropoiesis-stimulating agent (ESA) therapy. If the patient is likely to benefit in terms of quality of life and physical function [NICE NG203 1.9.1], ESA therapy should be considered. The route and dose of ESA should be tailored to the patient's needs, considering factors such as pain, frequency, and cost [NICE NG203 1.9.7, 1.9.6, 1.9.4]. If the patient's ferritin level is above 500 µg/L, the dose of iron therapy should be reviewed to prevent ferritin levels from exceeding 800 µg/L [NICE NG203 1.8.2].

---

### J185
Question: A patient taking an SGLT2 inhibitor develops a mycotic genital infection. Should the SGLT2 inhibitor be stopped?

Reference answer: First episode: No; continue the SGLT2 inhibitor while treating the infection (UKKA). | Recurrent infections: Continue it, and consider prophylactic antifungal treatment, reviewed after 6 months or earlier if indicated (UKKA).

Answer to grade: According to the UK Kidney Association 2023 SGLT2 inhibitor guideline, mycotic genital infections are not a specific reason to discontinue SGLT2 inhibitors. However, KDIGO 2024 and NICE NG203 do not provide specific recommendations on discontinuing SGLT2 inhibitors due to mycotic infections. Therefore, the decision should be based on clinical judgment and the severity of the infection.

---

### J186
Question: According to NICE NG203, should age, ethnicity or obesity on their own be used as reasons to test someone for CKD?

Reference answer: No. Age, gender, ethnicity, and obesity without metabolic syndrome, diabetes or hypertension should not be used as risk factors indicating testing for CKD.

Answer to grade: According to NICE NG203, age, ethnicity, or obesity on their own should not be used as the sole reason to test someone for CKD. These factors may increase the risk, but other symptoms or risk factors should also be considered.

---

### J187
Question: A patient with CKD G3b needs a procedure with iodinated contrast. How should the contrast-associated AKI risk be handled, according to KDIGO 2024?

Reference answer: Intra-arterial, cardiac procedure: Assess the risk of AKI using validated tools (PP4.4.1.1). | Intravenous, elective investigation: Manage according to the radiology societies' consensus statements for people with GFR < 60 (PP4.4.1.2).

Answer to grade: According to KDIGO 2024 (Recommendation 2.2.2), patients with CKD G3b should have their serum creatinine measured 24-48 hours before the procedure, and again 24-72 hours after the procedure, to monitor for contrast-associated acute kidney injury (CAKI). If the estimated glomerular filtration rate (eGFR) is less than 30 mL/min/1.73 m², a non-iodinated contrast agent or another imaging modality without contrast should be considered.

---

### J188
Question: A 79-year-old with CKD G5 (eGFR 11) tells you he does not want dialysis or a transplant. What does KDIGO 2024 advise?
The clinician later added: I don't know; no further information is available.

Reference answer: Make sure he has been informed about the options for kidney replacement therapy and comprehensive conservative care, and support comprehensive conservative management as an option since he chooses not to pursue KRT.

Answer to grade: According to KDIGO 2024, the patient should be referred for multidisciplinary care, which includes dietary counseling, medication management, education, and counseling about different kidney replacement therapy (KRT) modalities, transplant options, dialysis access surgery, and ethical, psychological, and social care. The patient should also be advised to undertake physical activity compatible with cardiovascular health, tolerance, and level of frailty, and to achieve an optimal body mass index (BMI). The patient should be encouraged to stop using tobacco products. Since the patient does not want dialysis or a transplant, the recommendation to refer for nephrology does not apply in this case.

---

### J189
Question: An adult with CKD stage 4 has hyperphosphataemia despite dietary measures. Which phosphate binder should be offered first?

Reference answer: Normal calcium and PTH: Offer calcium acetate (NICE 1.11.12). | Hypercalcaemia or low PTH (or calcium acetate not tolerated): Offer sevelamer carbonate instead (NICE 1.11.13).

Answer to grade: [NICE NG203 1.11.12] recommends starting calcium acetate for adults with CKD stage 4 or 5 and hyperphosphataemia. [NICE NG203 1.11.15] suggests considering lanthanum carbonate if other phosphate binders cannot be used, but this does not apply to this patient as the patient's age is not stated. If the patient has problems taking calcium acetate, [NICE NG203 1.11.8] suggests switching to the next recommended phosphate binder. If the patient is already taking the maximum dose of a calcium-based phosphate binder and remains hyperphosphataemic, [NICE NG203 1.11.16] recommends considering combining a calcium-based phosphate binder with a non-calcium-based phosphate binder.

---

### J190
Question: A 79-year-old with CKD G5 (eGFR 11) tells you he does not want dialysis or a transplant. What does KDIGO 2024 advise?
The clinician later added: The patient's 2-year kidney failure risk (KFRE) is 12%. The patient's 5-year kidney failure risk (KFRE) is 2%.

Reference answer: Make sure he has been informed about the options for kidney replacement therapy and comprehensive conservative care, and support comprehensive conservative management as an option since he chooses not to pursue KRT.

Answer to grade: KDIGO 2024 advises referring the patient for multidisciplinary care, including psychologists, renal dietitians or accredited nutrition providers, pharmacists, physical and occupational therapy, and smoking cessation programs where indicated and available [KDIGO 2024 PP3.2.1]. Given the patient's 2-year kidney failure risk of 12%, multidisciplinary care should be offered to determine the timing of care in addition to eGFR-based criteria and other clinical considerations [KDIGO 2024 PP2.2.2]. The patient should also be supported in comprehensive conservative management as an option for those choosing not to pursue kidney replacement therapy [KDIGO 2024 PP5.5.2]. If the patient has signs of malnutrition, appropriate medical nutrition therapy should be enabled, ideally under the supervision of renal dietitians or accredited nutrition providers [KDIGO 2024 PP5.2.3.3].

---

### J191
Question: A patient with CKD has an eGFR 25% lower than on the previous test. Does this need evaluation, according to KDIGO 2024?
The clinician later added: No new haemodynamically active therapy has been started.

Reference answer: Yes: a change of more than 20% exceeds expected variability and warrants evaluation (PP2.1.3).

Answer to grade: [KDIGO 2024 PP2.1.1] recommends monitoring eGFR and albuminuria at least annually in people with CKD. Since the patient's eGFR has decreased by 25%, this warrants evaluation according to the guideline. The change in eGFR, though not exceeding 20%, is still significant and should be assessed to determine the cause and potential interventions. If the patient is already taking a statin, the recommendation for statin treatment in adults aged ≥50 years with eGFR ≥60 ml/min per 1.73 m² does not apply to this patient due to the CKD stage and eGFR decline.

---

### J192
Question: An adult's eGFR fell from 52 to 38 ml/min/1.73 m² over 10 months, confirmed on repeat testing. Per NICE NG203, is this accelerated progression, and what does it imply?
The clinician later added: The patient has never had acute kidney injury. The patient has type 1 diabetes. The patient's urine albumin-to-creatinine ratio (ACR) is 50 mg/mmol.

Reference answer: Yes. It is a sustained decrease of about 27% (more than 25%) with a change in GFR category (G3a to G3b) within 12 months, which meets NICE's definition of accelerated progression. Such a decline means an increased risk of progression to end-stage renal disease.

Answer to grade: [NICE NG203 1.1.14] p.9 applies: the patient has type 1 diabetes, so the ACR should be measured. The patient's ACR of 50 mg/mmol is above 30 mg/mmol, indicating proteinuria. [NICE NG203 1.3.1] p.12 applies: for adults with CKD and diabetes, if ACR is 30-70 mg/mmol, monitor eGFR and ACR. Since the eGFR has declined from 52 to 38 ml/min/1.73 m², this is considered accelerated progression. [NICE NG203 1.3.2] p.12 applies: if ACR is 70 mg/mmol or more, offer an ARB or an ACE inhibitor. Although the patient's ACR is 50 mg/mmol, the significant decline in eGFR suggests the need for intervention. If the patient's ACR were 70 mg/mmol or more, an ARB or ACE inhibitor would be offered. The accelerated decline in eGFR implies a need for closer monitoring and potential intervention to manage the progression of chronic kidney disease.

---

### J193
Question: Should a patient with CKD be advised to limit potassium-rich foods?
The clinician later added: The patient has no hyperkalaemia and is at an earlier stage of CKD.

Reference answer: No routine restriction; give dietary advice on potassium appropriate to CKD severity (NICE 1.4.7).

Answer to grade: [NICE NG203 1.4.7] advises offering dietary advice about potassium intake appropriate to the severity of CKD. If the patient has CKD G3a, G3b, G4, or G5 and a history of hyperkalemia or is during a disease period where hyperkalemia risk is a concern, [KDIGO 2024 PP3.11.5.2] recommends advising on limiting the intake of foods rich in bioavailable potassium, such as processed foods. If the patient has emergent hyperkalemia, [KDIGO 2024 PP3.11.5.1] suggests an individualized approach including dietary and pharmacologic interventions. Otherwise, the general recommendation is to offer dietary advice appropriate to the severity of CKD.

---

### J194
Question: A 12-year-old with CKD and no diabetes. Should an ACE inhibitor or ARB be started, and does the child need specialist referral?

Reference answer: ACR >= 70 mg/mmol: Offer an ARB or ACE inhibitor titrated to the highest tolerated dose (NICE 1.6.6) and refer for specialist assessment (NICE 1.5.6). | ACR 30–70 mg/mmol: Do not start; monitor and consider discussing with a nephrologist (NICE 1.6.6). Refer for specialist assessment, since ACR is 3 mg/mmol or more (NICE 1.5.6).

Answer to grade: For a 12-year-old with CKD and no diabetes, the guidelines do not provide specific recommendations on whether to start an ACE inhibitor or ARB. Additionally, there is no clear guidance on the need for specialist referral in this scenario. However, in general, ACE inhibitors or ARBs may be considered to slow the progression of CKD, but this should be decided on a case-by-case basis with input from a nephrologist.

---

### J195
Question: A patient with progressive, irreversible CKD has an eGFR of 14. When should pre-emptive kidney transplantation be planned or pursued, according to KDIGO 2024?
The clinician later added: The patient is an adult.

Reference answer: Planning for pre-emptive transplantation and/or dialysis access should already be under way (GFR below 15–20; PP5.4.3).

Answer to grade: The evidence does not provide specific recommendations for when pre-emptive kidney transplantation should be planned or pursued for a patient with an eGFR of 14 mL/min/1.73m². The guideline [KDIGO 2024 PP5.4.3] suggests considering planning for preemptive kidney transplantation and/or dialysis access in adults when the GFR is <15–20 mL/min per 1.73 m² or the risk of kidney replacement therapy (KRT) is >40% over 2 years. However, the 5-year kidney failure risk (kfre_5yr) is unknown for this patient, so the clinician cannot determine if the risk threshold has been met. Therefore, the decision on when to pursue pre-emptive transplantation should be based on a comprehensive assessment including the patient's overall clinical condition, rate of kidney function decline, and other relevant factors, which are not provided in the current evidence.
