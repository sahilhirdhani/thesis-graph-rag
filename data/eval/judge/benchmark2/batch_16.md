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

### J226
Question: Should an adult with CKD G3b be given vitamin D supplements to protect against CKD–mineral and bone disorder?
The clinician later added: The patient is not deficient in vitamin D.

Reference answer: Do not routinely offer vitamin D supplementation to manage or prevent CKD–MBD (NICE 1.12.4).

Answer to grade: [NICE NG203 1.12.4] advises against routinely offering vitamin D supplementation to manage or prevent CKD-mineral and bone disorders in adults with CKD G3b. Since the patient is not deficient in vitamin D and has an eGFR not stated, which does not meet the criteria for the other guidelines, vitamin D supplements are not recommended for this patient.

---

### J227
Question: A patient with anaemia of CKD has Hb 72 g/L. Should a red cell transfusion be given?

Reference answer: Transplant candidate: Avoid transfusion if possible (NICE 1.9.2); if clinically indicated, weigh the risks and benefits, including the effect on a future transplant. | Not a transplant candidate: Decide on symptoms, quality of life and underlying conditions as well as Hb, after discussing risks and benefits with the person (NICE 1.10.10–1.10.11).

Answer to grade: The evidence does not provide specific recommendations for initiating red cell transfusions in patients with anaemia of chronic kidney disease (CKD) based on the haemoglobin level of 72 g/L. The guidelines focus on the use of erythropoiesis-stimulating agents (ESAs) and iron therapy, but do not address the threshold for red cell transfusions. The guidelines suggest starting ESAs and iron therapy when the haemoglobin level is below 105 g/L, but do not specify when a transfusion should be given. Therefore, the decision on whether to initiate a red cell transfusion would need to be based on clinical judgment and the patient's symptoms, rather than a specific haemoglobin threshold.

---

### J228
Question: A 58-year-old had stage 3 acute kidney injury 6 months ago; his eGFR has returned to baseline. According to NICE NG203, does he need follow-up for CKD, for how long, and with which tests?
The clinician later added: I don't know; no further information is available.

Reference answer: Yes. Monitor for development or progression of CKD for at least 3 years after AKI, and longer because it was stage 3 AKI, even though eGFR has recovered. Previous AKI is a risk factor for which NICE offers CKD testing with eGFRcreatinine and ACR.

Answer to grade: According to NICE NG203, the patient should be monitored for CKD progression for at least 3 years after the acute kidney injury (AKI), even if the eGFR has returned to baseline [NICE NG203 1.1.25]. The patient should have a urine ACR test to detect proteinuria [NICE NG203 1.1.21, 1.1.12]. Monitoring should include obtaining a minimum of 3 GFR estimations over a period of not less than 90 days to identify the rate of CKD progression [NICE NG203 1.3.4]. If the ACR is 30 mg/mmol or more, the patient should be monitored more closely, potentially considering discussion with a nephrologist if the eGFR declines or ACR increases [NICE NG203 1.6.8]. The patient does not need to be tested for CKD if the only reason is age, gender, ethnicity, or obesity alone [NICE NG203 1.1.24].

---

### J229
Question: Which HIF prolyl hydroxylase inhibitor does NICE NG203 recommend as an option for symptomatic anaemia caused by CKD in an adult?
The clinician later added: The patient is not on dialysis, has CKD stage 3–5, and does not have iron deficiency.

Reference answer: Roxadustat is an option (NICE 1.8.8 / TA807).

Answer to grade: [NICE NG203 1.8.9] recommends vadadustat as an option for treating symptomatic anaemia caused by CKD in adults having maintenance dialysis. Androgens are not recommended for this condition according to NICE NG203 [1.8.11].

---

### J230
Question: An adult with anaemia of CKD who is receiving ESA therapy and is not on haemodialysis is found to be iron deficient; there is no contraindication to intravenous iron. Per NICE NG203, which iron route and regimen should be offered?
The clinician later added: The patient's serum ferritin is 400 micrograms/L. The patient does not have anaemia (of CKD).

Reference answer: Offer intravenous iron (oral iron only if IV iron is contraindicated or the person declines it after discussion). Because she is not on haemodialysis, consider high-dose, low-frequency IV iron (at most 2 infusions of at least 500 mg each), taking into account preferences, costs and resuscitation facilities.

Answer to grade: According to NICE NG203, for an adult with anaemia of CKD who is receiving ESA therapy and is not on haemodialysis, iron therapy should be offered. Specifically, [NICE NG203 1.9.20] recommends offering maintenance iron therapy to keep hypochromic RBC <6%, reticulocyte Hb >29 pg, or TSAT >20% and ferritin >100 micrograms/litre. Since the patient's serum ferritin is 400 micrograms/L, which is less than 800 micrograms/L, the patient meets the criteria for maintenance iron therapy. If the patient is not already receiving IV iron and oral iron is contraindicated or the patient declines IV iron, [NICE NG203 1.9.24] suggests offering oral iron therapy.

---

### J231
Question: An adult with CKD stage 4 has hyperphosphataemia despite dietary measures. Which phosphate binder should be offered first?
The clinician later added: The patient's calcium and PTH levels are normal.

Reference answer: Offer calcium acetate (NICE 1.11.12).

Answer to grade: [NICE NG203 1.11.12] recommends starting calcium acetate for adults with CKD stage 4 or 5 and hyperphosphataemia. [NICE NG203 1.11.15] suggests considering lanthanum carbonate if other phosphate binders cannot be used, but this does not apply to this patient as the patient's age is not stated. If the patient has problems taking calcium acetate, [NICE NG203 1.11.8] suggests switching to the next recommended phosphate binder. If the patient is already taking the maximum dose of a calcium-based phosphate binder and remains hyperphosphataemic, [NICE NG203 1.11.16] recommends considering combining a calcium-based phosphate binder with a non-calcium-based phosphate binder.

---

### J232
Question: A 34-year-old woman with type 2 diabetes and CKD (eGFR 50, uACR 40 mg/mmol) is about to start an SGLT2 inhibitor. According to UKKA 2023, what counselling should she receive about genital infections and pregnancy?
The clinician later added: The patient is at increased risk of diabetic ketoacidosis.

Reference answer: Before starting, counsel her on the risk of mycotic genital infections, on self-care and genital hygiene, and on the symptoms and how to seek help. As a woman of child-bearing potential, also counsel her before conception on the risks of SGLT2 inhibitors in pregnancy.

Answer to grade: The patient should be advised on the signs and symptoms of diabetic ketoacidosis (DKA) and instructed to temporarily withhold the SGLT2i and seek immediate medical advice if symptoms develop [UKKA 2023 implementation.diabetic_ketoacidosis.5]. Additionally, she should be counseled on the risks of mycotic genital infections prior to initiation of the SGLT2i [UKKA 2023 implementation.mycotic_genital_infections_and_fournier_s_gangrene.1], and instructed to maintain good genital hygiene [UKKA 2023 implementation.mycotic_genital_infections_and_fournier_s_gangrene.2]. She should also be advised against following a ketogenic diet [UKKA 2023 implementation.diabetic_ketoacidosis.7]. Furthermore, she should be offered advice on sick day guidance when initiating the SGLT2i [UKKA 2023 implementation.diabetic_ketoacidosis.6].

---

### J233
Question: An adult with CKD G2 is starting a new long-term medicine. Does kidney function need closer monitoring because of it?

Reference answer: Calcineurin inhibitor, lithium or long-term NSAID: Yes: monitor GFR at least annually (NICE 1.1.20), with electrolytes and drug levels where indicated (KDIGO PP4.1.2). | Medicine without nephrotoxicity or a narrow therapeutic window: No extra monitoring is required because of the medicine; continue routine CKD monitoring.

Answer to grade: [ADA 2025 11.1b] and [KDIGO 2024 PP2.1.1] both recommend monitoring eGFR and ACR at least annually for adults with CKD. Since the patient has CKD G2, monitoring should be performed 1–4 times per year depending on the stage of the kidney disease. [NICE NG203 1.6.8] and [NICE NG203 1.1.25] would apply depending on unknown facts, but they do not apply to this patient as the necessary conditions are not met. [NICE NG203 1.6.6] does not apply because the patient is not a child. The rationale for these guidelines emphasizes the importance of monitoring to assess the progression of CKD and the effectiveness of treatments.

---

### J234
Question: A patient with CKD and atrial fibrillation needs anticoagulation. Should a NOAC or warfarin be used?

Reference answer: CKD G1–G4: Use a NOAC in preference to warfarin (R3.16.1, 1C), with the dose adjusted for GFR and extra caution at G4 (PP3.16.2). | CKD G5 / dialysis: KDIGO's preference for NOACs is limited to G1–G4; at G5 there is no such recommendation, and any NOAC needs GFR-based dose adjustment with caution (PP3.16.2).

Answer to grade: According to the KDIGO 2024 guidelines, non–vitamin K antagonist oral anticoagulants (NOACs) should be used in preference to vitamin K antagonists (e.g., warfarin) for thromboprophylaxis in atrial fibrillation in people with CKD stages G1–G4 (1C). This recommendation is based on the improved efficacy and relatively similar safety profile of NOACs, as well as their simpler dosing and lack of INR monitoring, which can reduce the burden for patients and health services. While the evidence comparing NOACs with warfarin among people with CKD and atrial fibrillation is of low certainty, the benefits of NOACs, particularly in reducing the risk of hemorrhagic strokes, are consistent across different stages of CKD.

---

### J235
Question: According to ADA 2025, how often should UACR and eGFR be monitored in people with established CKD?

Reference answer: 1 to 4 times per year, depending on the stage of the kidney disease.

Answer to grade: [ADA 2025 11.1b] According to the ADA 2025 guidelines, UACR and eGFR should be monitored 1–4 times per year in people with established chronic kidney disease. This monitoring frequency depends on the stage of the kidney disease. If the patient's CKD stage is known, the specific monitoring frequency can be determined based on Figure 11.1 in the guidelines. If the stage is not known, the recommendation applies regardless of the stage, with a frequency of 1–4 times per year.

---

### J236
Question: An adult with anaemia of CKD is not yet on any anaemia treatment. Should an erythropoiesis-stimulating agent be started?

Reference answer: Iron deficient: Offer iron therapy first, before discussing ESA therapy (oral trial first unless on haemodialysis); then review the response and offer an ESA if still needed (NICE 1.9.21–1.9.22). | Iron replete: Offer an ESA if the person is likely to benefit in quality of life and physical function (NICE 1.9.1).

Answer to grade: Insufficient evidence is provided to determine whether an erythropoiesis-stimulating agent should be started in this case. The guidelines suggest offering ESA therapy to those likely to benefit, but do not provide specific criteria for initiating treatment in the absence of iron deficiency or other factors. Additionally, the guidelines do not address the situation where iron deficiency is not present but the patient is not yet on any anaemia treatment.

---

### J237
Question: A 34-year-old woman with type 2 diabetes and CKD (eGFR 50, uACR 40 mg/mmol) is about to start an SGLT2 inhibitor. According to UKKA 2023, what counselling should she receive about genital infections and pregnancy?

Reference answer: Before starting, counsel her on the risk of mycotic genital infections, on self-care and genital hygiene, and on the symptoms and how to seek help. As a woman of child-bearing potential, also counsel her before conception on the risks of SGLT2 inhibitors in pregnancy.

Answer to grade: According to the UK Kidney Association 2023 SGLT2 inhibitor guideline, patients starting SGLT2 inhibitors should be advised about the increased risk of genital infections and should be counselled on the need for contraception to avoid pregnancy, as SGLT2 inhibitors are not recommended during pregnancy.

---

### J238
Question: Is a creatinine-based eGFR adequate for dosing a renally cleared drug in a patient with CKD G3a?

Reference answer: Ordinary drug, eGFRcr reliable: Yes, a validated creatinine-based eGFR is appropriate for dosing (PP4.2.2). | Narrow therapeutic range or eGFRcr unreliable: Use an equation combining creatinine and cystatin C, or measured GFR (PP4.2.3).

Answer to grade: [KDIGO 2024 PP4.2.2] and [KDIGO 2024 R1.2.4.1] both recommend using creatinine-based eGFR for drug dosing in most people and clinical settings. [KDIGO 2024 PP1.2.2.1] also suggests using SCr and an estimating equation for initial assessment of GFR. However, [KDIGO 2024 rationale, p.61] notes that eGFRcr may be inaccurate if there are non-GFR determinants such as changes in muscle mass or creatinine secretion. If the patient has an unexplained change in eGFR greater than 20%, [KDIGO 2024 PP2.1.3] suggests evaluating this change. Additionally, [KDIGO 2024 rationale, p.134] mentions inconsistencies between eGFRcr and drug dosing guidelines, though it does not explicitly state that eGFRcr is inadequate for dosing. If the patient has a new finding of reduced GFR, [NICE NG203 1.3.4] recommends repeating the GFR within 2 weeks to exclude acute deterioration.

---

### J239
Question: How often should haemoglobin be monitored in a person with anaemia of CKD who is on ESA therapy?

Reference answer: Induction phase: Monitor Hb every 2 to 4 weeks (NICE 1.10.3). | Maintenance phase: Monitor Hb every 1 to 3 months, and more frequently after any ESA dose adjustment (NICE 1.10.3).

Answer to grade: [NICE NG203 1.10.3] recommends monitoring haemoglobin every 2 to 4 weeks during the induction phase and every 1 to 3 months during the maintenance phase when a person with anaemia of CKD is on ESA therapy. If the patient is already on ESA therapy, haemoglobin should be monitored every 2 to 4 weeks in the induction phase and every 1 to 3 months in the maintenance phase. If a trial of ESA therapy has been carried out, haemoglobin should be monitored more frequently after an ESA dose adjustment and after an agreed interval to assess the effectiveness of the therapy and decide whether to continue it. If the patient is not on ESA therapy, the recommendation does not apply.

---

### J240
Question: A 12-year-old with CKD and no diabetes. Should an ACE inhibitor or ARB be started, and does the child need specialist referral?

Reference answer: ACR >= 70 mg/mmol: Offer an ARB or ACE inhibitor titrated to the highest tolerated dose (NICE 1.6.6) and refer for specialist assessment (NICE 1.5.6). | ACR 30–70 mg/mmol: Do not start; monitor and consider discussing with a nephrologist (NICE 1.6.6). Refer for specialist assessment, since ACR is 3 mg/mmol or more (NICE 1.5.6).

Answer to grade: Insufficient evidence is provided to definitively recommend the use of ACE inhibitors or ARBs for a 12-year-old with CKD and no diabetes based on the given passages. The guidelines suggest offering these medications if the ACR is 70 mg/mol or more, but the ACR level for this patient is not specified. Additionally, there is no clear guidance on the need for specialist referral in this scenario.
