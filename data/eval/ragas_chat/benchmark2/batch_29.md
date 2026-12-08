# Evaluation task (RAGAS-style)

For each item below you get a QUESTION, numbered CONTEXT items (what the answering system was given;
some items have none), a REFERENCE answer, and the ANSWER produced by a system. Items come from
different systems in random order; evaluate each on its own and do not compare them.

For each item:
1. answer_claims: split the ANSWER into its atomic factual claims (at most 10; skip greetings and
   filler; a citation alone is not a claim). For each claim give
     "ctx": 1 if the CONTEXT items support it, else 0 (null if the item has no context),
     "ref": 1 if the REFERENCE supports it, else 0.
2. reference_claims: split the REFERENCE into its atomic claims (at most 10). For each give
     "ctx": 1 if the CONTEXT items support it, else 0 (null if the item has no context),
     "ans": 1 if the ANSWER states it (same meaning, any wording), else 0.
3. context_useful: for each context item C1, C2, ... in order, 1 if it contains information that
   helps to arrive at the REFERENCE answer, else 0 ([] if the item has no context).
"Supports" means the claim follows from the text; general medical knowledge does not count.
Keep each claim under 15 words.

Reply with ONLY a JSON array, one object per item, in the same order:
[{"id": "R001",
  "answer_claims": [{"claim": "...", "ctx": 1, "ref": 0}],
  "reference_claims": [{"claim": "...", "ctx": 1, "ans": 1}],
  "context_useful": [1, 0, 1]}, ...]
No text before or after the JSON.

There are 5 items.

---

### R141
QUESTION:
According to ADA 2025, how often should UACR and eGFR be monitored in people with established CKD?

CONTEXT (0 items):
(no context)

REFERENCE:
1 to 4 times per year, depending on the stage of the kidney disease.

ANSWER:
According to the ADA Standards of Care 2025 (Section 11), UACR and eGFR should be monitored at least annually in people with established CKD. More frequent monitoring may be necessary based on the stage of CKD and other clinical factors.

---

### R142
QUESTION:
Should serum calcium, phosphate and parathyroid hormone be measured in an adult with CKD?

CONTEXT (6 items):
[C1] NICE NG203 1.12.2 | 1.12 Other complications in adults
Measure serum calcium, phosphate and parathyroid hormone concentrations in adults with a GFR of less than 30 ml/min/1.73 m² (GFR category G4 or G5). Determine the subsequent frequency of testing by the measured values and the clinical circumstances. If doubt exists, seek specialist opinion.

[C2] NICE NG203 1.11.18 | 1.11 Hyperphosphataemia in people with CKD stage
At every routine clinical review, assess the person's serum phosphate control, taking into account: • diet • whether they are taking the phosphate binders as prescribed • other relevant factors, such as vitamin D levels, serum parathyroid hormone levels, alkaline phosphatase, serum calcium, medications that might affect serum phosphate, or dialysis.

[C3] NICE NG203 1.11.12 | 1.11 Hyperphosphataemia in people with CKD stage
Offer adults with CKD stage 4 or 5 and hyperphosphataemia calcium acetate to control serum phosphate levels.

[C4] KDIGO 2024 | 3.11.5 Dietary considerations > Special considerations
The database contains longitudinal health information on enrollees and patients, representing the diversity of geographical regions across the United States. Figure 35 | Association between estimated glomerular filtration rate (eGFR) with serum concentrations of parathyroid hormone, phosphate, and serum calcium in general population and high-risk cohorts from the Chronic Kidney Disease Prognosis Consortium, by level of albuminuria (A1–A3). The y axis represents the meta-analyzed absolute difference from the mean adjusted value at an eGFR of 80 ml/min per 1.73 m² and albumin excretion <30 mg/g (<3 mg/mmol). A1, albuminuria <30 mg/g (<3 mg/mmol); A2, albuminuria 30–300 mg/g (3–30 mg/mmol); A3, >300 mg/g (>30 mg/mmol). Reproduced from American Journal of Kidney Diseases, volume 73, issue 2, Inker LA, Grams extraskeletal (i.e., vascular) calcification related to these abnormalities of metabolism. It has been recommended that in people with CKD G3a–G5, treatments of CKD-MBD should be based on serial assessments of phosphate, calcium, and PTH levels considered together.20 Higher serum phosphate concentrations are associated with mortality,602 and experimental data suggest that serum phosphate concentration is directly related to bone disease, vascular calcification,603,604 and CVD.

[C5] KDIGO 2024 | 3.11.5 Dietary considerations > Special considerations
Reproduced from American Journal of Kidney Diseases, volume 73, issue 2, Inker LA, Grams ME, Levey AS, et al. Relationship of estimated GFR and albuminuria to concurrent laboratory abnormalities: an individual participant data meta-analysis in a Global Consortium, 3.13 CKD-Mineral Bone Disorder (CKD-MBD) The Work Group highlights the KDIGO 2017 Clinical Practice Guideline Update for the Diagnosis, Evaluation, Prevention, and Treatment of Chronic Kidney Disease–Mineral and Bone Disorder (CKD-MBD).20 Please refer to this publication for specific recommendations, selection, dosing of specific therapeutic agents, and research recommendations. Changes in bone mineral metabolism and alterations in calcium and phosphate homeostasis occur early in the course of CKD and progress as eGFR declines (Figure 35541). These are detectable as abnormalities of serum calcium, phosphate, vitamin D metabolites, and circulating hormones (i.e., parathyroid hormone [PTH] and fibroblast growth factor23). These changes are grouped under the umbrella term CKD-MBD, which also includes renal osteodystrophy and Table 29 | Variation of laboratory values in a large population databasea by age group, sex, and eGFR; hemoglobin, g/dl, mean GFR category (ml/min per 1.73 m²) Measure, mean (SD) Age (yr) eGFR, estimated glomerular filtration rate; GFR, glomerular filtration rate. Data from the Optum Labs Data Warehouse, a longitudinal, real-world data asset with deidentified administrative claims and electronic health record data.

[C6] NICE NG203 1.12.1 | 1.12 Other complications in adults
Do not routinely measure calcium, phosphate, parathyroid hormone and vitamin D levels in adults with a GFR of 30 ml/min/1.73 m² or more (GFR category G1, G2 or G3).

REFERENCE:
eGFR >= 30: Do not routinely measure calcium, phosphate, PTH or vitamin D (NICE 1.12.1). | eGFR < 30: Measure serum calcium, phosphate and PTH; set later frequency by the results and clinical circumstances, seeking specialist opinion if in doubt (NICE 1.12.2).

ANSWER:
According to the NICE NG203 guideline, serum calcium, phosphate, and parathyroid hormone should be measured in adults with a GFR of less than 30 ml/min/1.73 m² (GFR category G4 or G5). The frequency of testing is determined by the measured values and clinical circumstances. At every routine clinical review, serum phosphate control should also be assessed, considering factors such as diet, phosphate binder adherence, and other relevant factors. The KDIGO 2024 rationale supports the importance of monitoring these parameters in CKD, particularly as eGFR declines, to detect abnormalities in bone mineral metabolism and calcium and phosphate homeostasis.

---

### R143
QUESTION:
An adult with CKD has osteoporosis. Can a bisphosphonate be offered?

CONTEXT (25 items):
[C1] APPLIES TO THIS CASE: [KDIGO 2024 PP3.2.1] grade n/a, p.41: advise on: physical activity (compatible with cardiovascular health, tolerance, and level of frailty)
met: applies to everyone with CKD
text: Encourage people with CKD to undertake physical activity compatible with cardiovascular health, tolerance, and level of frailty; achieve an optimal body mass index (BMI); and not to use tobacco products. Referral to providers and programs (e.g., psychologists, renal dietitians or accredited nutrition providers, pharmacists, physical and occupational therapy, and smoking cessation programs) should be offered where indicated and available.

[C2] APPLIES TO THIS CASE: [NICE NG203 1.4.9] grade [2014], p.24: avoid / do not use: dietary protein intake (do not offer low-protein diets (< 0.6-0.8 g/kg/day))
met: age_group = adult ✓
text: Do not offer low-protein diets (dietary protein intake less than 0.6 to 0.8 g/kg/ day) to adults with CKD.

[C3] APPLIES TO THIS CASE: [NICE NG203 1.4.7] grade [2008, amended 2014], p.24: advise on: dietary phosphate intake (appropriate to severity of CKD)
met: applies to everyone with CKD
text: Offer dietary advice about potassium, phosphate, calorie and salt intake appropriate to the severity of CKD.

[C4] APPLIES TO THIS CASE: [KDIGO 2024 PP1.2.2.8] grade n/a, p.38: test with: measured GFR (timed urine collections for measured creatinine clearance if mGFR not available and eGFRcr-cys thought inaccurate)
met: applies to everyone with CKD
text: Consider timed urine collections for measured creatinine clearance if mGFR is not available and eGFRcr-cys is thought to be inaccurate.

[C5] APPLIES TO THIS CASE: [KDIGO 2024 PP1.1.1.2] grade n/a, p.34: test with: creatinine-based eGFR (repeat following incidental detection of low eGFR)
met: applies to everyone with CKD
text: Following incidental detection of elevated urinary albumin-to-creatinine ratio (ACR), hematuria, or low estimated GFR (eGFR), repeat tests to confirm presence of CKD.

[C6] APPLIES TO THIS CASE: [NICE NG203 1.4.11] grade [2014], p.24: advise on: patient education (access to medical data through information systems to support self-management)
met: age_group = adult ✓
text: Give adults access to their medical data (including diagnosis, comorbidities, test results, treatments and correspondence) through information systems, such as Patients Know Best, to encourage and help them to self-manage their CKD.

[C7] APPLIES TO THIS CASE: [UKKA 2023 implementation.mycotic_genital_infections_and_fournier_s_gangrene.3] grade 1D, p.5: advise on: patient education (symptoms of mycotic genital infections and how to seek help including self-management)
met: applies to everyone with CKD
text: We recommend that all people are counselled on the symptoms of mycotic genital infections and how to seek help including self-management

[C8] APPLIES TO THIS CASE: [NICE NG203 1.7.4] grade [2015], p.42: avoid / do not use: iron status tests (do not use transferrin saturation or serum ferritin alone to assess iron deficiency)
met: applies to everyone with CKD
text: Do not request transferrin saturation or serum ferritin measurement alone to assess iron deficiency status in people with anaemia of CKD.

[C9] WOULD APPLY DEPENDING ON UNKNOWN FACTS: [UKKA 2023 implementation.children_pregnancy_and_breastfeeding.1] grade 2D, p.5: advise on: patient education (counsel prior to conception on the risks of SGLT-2 inhibitors during pregnancy)
met: applies to everyone with CKD
text: We suggest that all women of child-bearing potential are counselled, prior to conception, on the risks of SGLT-2 inhibitors during pregnancy
applies only if: sex = female AND childbearing_potential = True (not known for this patient)

[C10] WOULD APPLY DEPENDING ON UNKNOWN FACTS: [KDIGO 2024 PP2.2.1] grade n/a, p.41: refer for: referral to nephrology (5-year kidney failure risk 3–5% can be used, in addition to eGFR/ACR criteria)
met: applies to everyone with CKD
text: A 5-year kidney failure risk of 3%–5% can be used to determine need for nephrology referral in addition to criteria based on eGFR or urine ACR, and other clinical considerations.
applies only if: kfre_5yr ≥ 3.0 % (not known for this patient)

[C11] WOULD APPLY DEPENDING ON UNKNOWN FACTS: [KDIGO 2024 PP3.10.1] grade n/a, p.45: start / offer: oral sodium bicarbonate (consider pharmacological treatment ± dietary intervention)
met: age_group = adult ✓
text: In people with CKD, consider use of pharmacological treatment with or without dietary intervention to prevent development of acidosis with potential clinical implications (e.g., serum bicarbonate <18 mmol/l in adults).
applies only if: serum_bicarbonate < 18.0 mmol/L (not known for this patient)

[C12] WOULD APPLY DEPENDING ON UNKNOWN FACTS: [NICE NG203 1.1.21] grade [2021], p.13: test with: a urine ACR test (offer testing for CKD (structural renal tract disease, recurrent calculi, or prostatic hypertrophy))
met: age_group = adult ✓
text: Offer testing for CKD using eGFRcreatinine and ACR to adults with any of the following risk factors: • diabetes • hypertension • previous episode of acute kidney injury • cardiovascular disease (ischaemic heart disease, chronic heart failure, peripheral vascular disease or cerebral vascular disease) • structural renal tract disease, recurrent renal calculi or prostatic hypertrophy • multisystem diseases with potential kidney involvement, for example, systemic lupus erythematosus • gout • family
applies only if: urinary_outflow_obstruction = True (not known for this patient)

[C13] WOULD APPLY DEPENDING ON UNKNOWN FACTS: [ADA 2025 11.10] grade B, p.3: refer for: referral to nephrology (refer)
met: applies to everyone with CKD
text: Refer to a nephrologist for uncertainty about the etiology of kidney disease, difficult management issues, and rapidly progressing kidney disease.
applies only if: egfr_rapid_decline = True (not known for this patient)

[C14] WOULD APPLY DEPENDING ON UNKNOWN FACTS: [KDIGO 2024 PP2.1.3] grade n/a, p.40: test with: creatinine-based eGFR (change in eGFR >20% on subsequent test warrants evaluation)
met: applies to everyone with CKD
text: For people with CKD, a change in eGFR of >20% on a subsequent test exceeds the expected variability and warrants evaluation.
applies only if: egfr_drop_pct > 20.0 % (not known for this patient)

[C15] WOULD APPLY DEPENDING ON UNKNOWN FACTS: [KDIGO 2024 R3.3.1.1] grade 2C, p.42: aim for: dietary protein intake (maintain 0.8 g/kg body weight/day)
met: age_group = adult ✓
text: We suggest maintaining a protein intake of 0.8 g/kg body weight/d in adults with CKD G3–G5 (2C).
applies only if: ckd_g_category in ['G3a', 'G3b', 'G4', 'G5'] (not known for this patient)

[C16] WOULD APPLY DEPENDING ON UNKNOWN FACTS: [ADA 2025 11.7] grade B, p.2: aim for: reducing albuminuria (reduce urinary albumin by ≥30%)
met: applies to everyone with CKD
text: Aim to reduce urinary albumin by ≥30% in people with CKD and albuminuria ≥300 mg/g to slow CKD progression.
applies only if: uACR ≥ 33.94 mg/mmol (not known for this patient)

[C17] DOES NOT APPLY TO THIS PATIENT (a stated fact rules it out): [NICE NG203 1.8.9] p.43: start / offer: a HIF prolyl-hydroxylase inhibitor (vadadustat recommended as an option for symptomatic anaemia caused by CKD on maintenance dialysis (TA1035))
does not apply because: requires anaemia = True, but the patient has anaemia = no
text: Vadadustat is recommended as an option for treating symptomatic anaemia caused by CKD in adults having maintenance dialysis. For full details, see NICE's technology appraisal guidance on vadadustat (TA1035, 2025).

[C18] DOES NOT APPLY TO THIS PATIENT (a stated fact rules it out): [NICE NG203 1.9.11] p.48: aim for: the haemoglobin target (maintain aspirational Hb 100 to 120 g/litre; avoid Hb above 120 g/litre; adjust ESA when Hb is within 5 g/litre of limits)
does not apply because: requires anaemia = True, but the patient has anaemia = no
text: Do not routinely correct Hb to normal levels with ESAs in adults, children and young people with anaemia of CKD. • Typically maintain the aspirational Hb range between 100 and 120 g/litre for adults, young people and children aged 2 years and over, and between 95 and 115 g/litre for children under 2 years, reflecting the lower normal range in that age group. • To keep the Hb level within the aspir

[C19] DOES NOT APPLY TO THIS PATIENT (a stated fact rules it out): [NICE NG203 1.8.8] p.43: start / offer: a HIF prolyl-hydroxylase inhibitor (roxadustat recommended as an option for symptomatic anaemia (TA807))
does not apply because: requires anaemia = True, but the patient has anaemia = no
text: Roxadustat is recommended as an option for treating symptomatic anaemia in adults with stage 3 to 5 CKD and no iron deficiency who are not on dialysis. For full details, see NICE's technology appraisal guidance on roxadustat (TA807, 2022).

[C20] DOES NOT APPLY TO THIS PATIENT (a stated fact rules it out): [KDIGO 2024 PP5.1.2] p.51: refer for: referral to nephrology (any sustained decrease in eGFR)
does not apply because: requires age_group = child, but the patient has age not stated
text: Refer children and adolescents to specialist kidney care services in the following circumstances: • an ACR of 30 mg/g (3 mg/mmol) or a PCR of 200 mg/g (20 mg/mmol) or more, confirmed on a repeat first morning void sample, when well and not during menstruation, • persistent hematuria, • any sustained decrease in eGFR, • hypertension, • kidney outflow obstruction or anomalies of the kidney and urina

[C21] DOES NOT APPLY TO THIS PATIENT (a stated fact rules it out): [NICE NG203 1.1.23] p.14: test with: a urine ACR test (consider testing for CKD)
does not apply because: requires age_group = child, but the patient has age not stated
text: Consider testing for CKD using eGFRcreatinine and ACR in children and young people with any of the following risk factors: • low birth weight (2,500 g or lower) • diabetes • hypertension • cardiac disease • structural renal tract disease or recurrent renal calculi • multisystem diseases with potential kidney involvement, for example, systemic lupus erythematosus • family history of end-stage renal

[C22] DOES NOT APPLY TO THIS PATIENT (a stated fact rules it out): [NICE NG203 1.9.23] p.55: start / offer: iron therapy (offer intravenous iron therapy; discuss risks, benefits and choice)
does not apply because: requires anaemia = True, but the patient has anaemia = no; requires age_group = child, but the patient has age not stated
text: Offer iron therapy to adults, children and young people with anaemia of CKD who are iron deficient and who are receiving ESA therapy. (In August 2021, this was an off-label use of intravenous iron products for some ages of children and young people. See NICE's information on prescribing medicines). • Discuss the risks and benefits of treatment options. Take into account the person's choice. • For

[C23] APPLIES ONLY IF (a condition that cannot be checked from the facts): [KDIGO 2024 PP5.5.3] grade n/a, p.53: advise on: patient education (provide access to resources enabling advanced care planning for end-of-life care, including those on comprehensive conservative care)
met: applies to everyone with CKD
text: Provide access to resources that enable the delivery of advanced care planning for people with a recognized need for end-of-life care, including those people undergoing comprehensive conservative care.
only if: recognized need for end-of-life care

[C24] APPLIES ONLY IF (a condition that cannot be checked from the facts): [KDIGO 2024 PP5.2.3.3] grade n/a, p.52: refer for: multidisciplinary care (enable availability of appropriate medical nutrition therapy ideally under renal dietitians or accredited nutrition providers)
met: applies to everyone with CKD
text: Enable availability of appropriate medical nutrition therapy for people with signs of malnutrition, ideally under the supervision of renal dietitians or accredited nutrition providers if not available.
only if: signs of malnutrition

[C25] APPLIES ONLY IF (a condition that cannot be checked from the facts): [UKKA 2023 implementation.peripheral_vascular_disease_and_amputation_risk.2] grade 2B, p.4: advise on: patient education (shared decision-making on risks/benefits of re-initiating SGLT2i and routine preventative foot care measures)
met: applies to everyone with CKD
text: We suggest a shared decision-making approach, with appropriate counselling on risks and benefits of treatment and the importance of routine preventative foot care measures for: • Individuals at high risk of amputation (previous amputations, existing PVD, peripheral neuropathy) • Re-initiation of SGLT-2 inhibitors after treatment and satisfactory resolution of a foot complication that occurred whist taking SGLT-2 inhibitors
only if: considering re-initiation of SGLT2i after satisfactory resolution of foot complication during SGLT2i therapy

REFERENCE:
eGFR >= 30: Offer bisphosphonates if indicated for osteoporosis (NICE 1.12.3). | eGFR < 30: NICE NG203's bisphosphonate recommendation covers only GFR 30 or above; it does not recommend them at G4–G5, so seek specialist advice.

ANSWER:
[NICE NG203 1.12.3] recommends offering bisphosphonates for the prevention and treatment of osteoporosis in adults with a GFR of 30 ml/min/1.73 m² or more (GFR category G1, G2, or G3). However, the patient's GFR category is not specified. If the patient's GFR is 30 ml/min/1.73 m² or more, bisphosphonates can be offered. If the GFR is lower, other guideline recommendations may apply.

---

### R144
QUESTION:
A patient taking an SGLT2 inhibitor develops a mycotic genital infection. Should the SGLT2 inhibitor be stopped?
Clarifying question: Has the patient developed diabetic ketoacidosis?
Clinician's answer: The patient has recurrent infections.

CONTEXT (25 items):
[C1] APPLIES TO THIS CASE: [UKKA 2023 implementation.mycotic_genital_infections_and_fournier_s_gangrene.5] grade 2D, p.5: continue: an SGLT2 inhibitor (continue during treatment of mycotic genital infections)
met: on_sglt2i = True ✓; genital_infection = True ✓
text: We suggest that SGLT-2 inhibitor therapy can be continued during the treatment of mycotic genital infections

[C2] APPLIES TO THIS CASE: [UKKA 2023 implementation.people_with_or_without_dm_excluding_type_1.4] grade 1A, p.4: continue: an SGLT2 inhibitor (until the need for dialysis or kidney transplantation arises)
met: diabetes_type ≠ T1 ✓; on_sglt2i = True ✓; dialysis = False ✓; kidney_transplant = False ✓
text: We recommend that SGLT-2 inhibition can be continued until the need for dialysis or kidney transplantation arises

[C3] WOULD APPLY DEPENDING ON UNKNOWN FACTS: [KDIGO 2024 PP3.7.2] grade n/a, p.44: temporarily withhold: an SGLT2 inhibitor (withhold during surgery)
met: on_sglt2i = True ✓
text: It is reasonable to withhold SGLT2i during times of prolonged fasting, surgery, or critical medical illness (when people may be at greater risk for ketosis).
applies only if: surgery_planned = True (not known for this patient)

[C4] WOULD APPLY DEPENDING ON UNKNOWN FACTS: [UKKA 2023 implementation.urinary_tract_infection.1] grade 1C, p.5: temporarily withhold: an SGLT2 inhibitor (temporarily, while treating acute pyelonephritis or urosepsis (sick-day guidance))
met: on_sglt2i = True ✓
text: We recommend temporary discontinuation of SGLT-2 inhibitors when treating acute pyelonephritis or urosepsis (see sick-day guidance in Section 5a.1.2 of the supplementary appendix)
applies only if: acute_illness = True (not known for this patient)

[C5] WOULD APPLY DEPENDING ON UNKNOWN FACTS: [UKKA 2023 implementation.acute_kidney_injury_hypovolaemia_and_potassium.5] grade 1C, p.4: temporarily withhold: an SGLT2 inhibitor (temporarily during acute illness (sick-day guidance))
met: on_sglt2i = True ✓
text: We recommend that SGLT-2 inhibitors are temporarily withheld during acute illness (see sick-day guidance in section 5a.1.2 of the supplementary appendix)
applies only if: acute_illness = True (not known for this patient)

[C6] WOULD APPLY DEPENDING ON UNKNOWN FACTS: [UKKA 2023 implementation.peripheral_vascular_disease_and_amputation_risk.1] grade 2B, p.4: temporarily withhold: an SGLT2 inhibitor (withhold while foot complication is active)
met: on_sglt2i = True ✓
text: We suggest avoiding initiation of SGLT-2 inhibitors in the presence of active foot disease (infection, ulceration and ischaemia) and withholding treatment in those who develop foot complications whilst taking an SGLT-2 inhibitor
applies only if: active_foot_disease = True (not known for this patient)

[C7] WOULD APPLY DEPENDING ON UNKNOWN FACTS: [UKKA 2023 implementation.diabetic_ketoacidosis.8] grade 2D, p.4: temporarily withhold: an SGLT2 inhibitor (for the duration of the fasting period, particularly for those who are elderly, on diuretics or have CKD)
met: on_sglt2i = True ✓
text: We suggest that for people who choose to intermittently fast (e.g. for Ramadan), and particularly for those who are elderly, on diuretics or have CKD, consider withholding SGLT-2 inhibitors for the duration of the fasting period and for those people with diabetes ketone testing should be undertaken if unwell
applies only if: intermittent_fasting = True (not known for this patient)

[C8] DOES NOT APPLY TO THIS PATIENT (a stated fact rules it out): [KDIGO 2024 PP3.7.1] p.44: continue: an SGLT2 inhibitor (unless not tolerated or KRT is initiated)
does not apply because: requires sglt2i_unsuitable = False, but the patient has sglt2i_unsuitable = yes
text: Once an SGLT2i is initiated, it is reasonable to continue an SGLT2i even if the eGFR falls below 20 ml/min per 1.73 m², unless it is not tolerated or KRT is initiated.

[C9] DOES NOT APPLY TO THIS PATIENT (a stated fact rules it out): [UKKA 2023 implementation.diabetic_ketoacidosis.3] p.4: stop: an SGLT2 inhibitor
does not apply because: requires dka_episode = True, but the patient has dka_episode = no
text: We recommend SGLT-2 inhibitors are discontinued when an individual develops DKA

[C10] DOES NOT APPLY TO THIS PATIENT (a stated fact rules it out): [UKKA 2023 implementation.diabetic_ketoacidosis.4] p.4: advise on: an SGLT2 inhibitor (discuss with person and clinical team whether benefits of re-introducing SGLT2i outweigh risks)
does not apply because: requires dka_episode = True, but the patient has dka_episode = no
text: We suggest that after an episode of DKA and where a clear contributing factor has been identified, there should be discussion with the person and clinical team to establish whether the benefits of re-introducing an SGLT-2 inhibitor outweigh the risks

[C11] DOES NOT APPLY TO THIS PATIENT (a stated fact rules it out): [UKKA 2023 implementation.children_pregnancy_and_breastfeeding.3] p.5: avoid / do not use: an SGLT2 inhibitor (do not use in women who are breastfeeding)
does not apply because: requires sex = female, but the patient has sex = male
text: We suggest SGLT-2 inhibitors are not used in women who are breastfeeding

[C12] DOES NOT APPLY TO THIS PATIENT (a stated fact rules it out): [UKKA 2023 implementation.peripheral_vascular_disease_and_amputation_risk.1] p.4: avoid / do not use: an SGLT2 inhibitor (avoid initiation)
does not apply because: requires on_sglt2i = False, but the patient has on_sglt2i = yes
text: We suggest avoiding initiation of SGLT-2 inhibitors in the presence of active foot disease (infection, ulceration and ischaemia) and withholding treatment in those who develop foot complications whilst taking an SGLT-2 inhibitor

[C13] APPLIES ONLY IF (a condition that cannot be checked from the facts): [KDIGO 2024 PP3.7.3] grade n/a, p.44: continue: an SGLT2 inhibitor (reversible decrease in eGFR on initiation is generally not an indication to discontinue therapy)
met: on_sglt2i = True ✓
text: SGLT2i initiation or use does not necessitate alteration of frequency of CKD monitoring and the reversible decrease in eGFR on initiation is generally not an indication to discontinue therapy.
only if: reversible decrease in eGFR on initiation

[C14] APPLIES ONLY IF (a condition that cannot be checked from the facts): [UKKA 2023 implementation.acute_kidney_injury_hypovolaemia_and_potassium.2] grade 2B, p.4: continue: an SGLT2 inhibitor (interpret early post-initiation eGFR decline with caution as expected drug effect to avoid unwarranted discontinuation)
met: on_sglt2i = True ✓
text: We suggest that if an individual has a kidney function assessment within the first few weeks post initiation of an SGLT-2 inhibitor, a decline in eGFR needs to be interpreted with caution and in the context of an expected drug effect to avoid unwarranted discontinuation of treatment
only if: kidney function assessment within first few weeks post initiation; decline in eGFR

[C15] EXCEPTION (when its conditions hold): temporarily withhold: an SGLT2 inhibitor (withhold during prolonged fasting) [KDIGO 2024 PP3.7.2] overrides continue: an SGLT2 inhibitor (reversible decrease in eGFR on initiation is generally not an indication to discontinue therapy) [KDIGO 2024 PP3.7.3]; continue: an SGLT2 inhibitor (until the need for dialysis or kidney transplantation arises) [UKKA 2023 implementation.people_with_or_without_dm_excluding_type_1.4]; continue: an SGLT2 inhibitor (interpret early post-initiation eGFR decline with caution as expected drug effect to avoid unwarranted discontinuation) [UKKA 2023 implementation.acute_kidney_injury_hypovolaemia_and_potassium.2] and 1 more

[C16] EXCEPTION (when its conditions hold): temporarily withhold: an SGLT2 inhibitor (for the duration of the fasting period, particularly for those who are elderly, on diuretics or have CKD) [UKKA 2023 implementation.diabetic_ketoacidosis.8] overrides continue: an SGLT2 inhibitor (reversible decrease in eGFR on initiation is generally not an indication to discontinue therapy) [KDIGO 2024 PP3.7.3]; continue: an SGLT2 inhibitor (until the need for dialysis or kidney transplantation arises) [UKKA 2023 implementation.people_with_or_without_dm_excluding_type_1.4]; continue: an SGLT2 inhibitor (interpret early post-initiation eGFR decline with caution as expected drug effect to avoid unwarranted discontinuation) [UKKA 2023 implementation.acute_kidney_injury_hypovolaemia_and_potassium.2] and 1 more

[C17] EXCEPTION (when its conditions hold): temporarily withhold: an SGLT2 inhibitor (temporarily during acute illness (sick-day guidance)) [UKKA 2023 implementation.acute_kidney_injury_hypovolaemia_and_potassium.5] overrides continue: an SGLT2 inhibitor (reversible decrease in eGFR on initiation is generally not an indication to discontinue therapy) [KDIGO 2024 PP3.7.3]; continue: an SGLT2 inhibitor (until the need for dialysis or kidney transplantation arises) [UKKA 2023 implementation.people_with_or_without_dm_excluding_type_1.4]; continue: an SGLT2 inhibitor (interpret early post-initiation eGFR decline with caution as expected drug effect to avoid unwarranted discontinuation) [UKKA 2023 implementation.acute_kidney_injury_hypovolaemia_and_potassium.2] and 1 more

[C18] EXCEPTION (when its conditions hold): temporarily withhold: an SGLT2 inhibitor (temporarily, while treating acute pyelonephritis or urosepsis (sick-day guidance)) [UKKA 2023 implementation.urinary_tract_infection.1] overrides continue: an SGLT2 inhibitor (reversible decrease in eGFR on initiation is generally not an indication to discontinue therapy) [KDIGO 2024 PP3.7.3]; continue: an SGLT2 inhibitor (until the need for dialysis or kidney transplantation arises) [UKKA 2023 implementation.people_with_or_without_dm_excluding_type_1.4]; continue: an SGLT2 inhibitor (interpret early post-initiation eGFR decline with caution as expected drug effect to avoid unwarranted discontinuation) [UKKA 2023 implementation.acute_kidney_injury_hypovolaemia_and_potassium.2] and 1 more

[C19] EXCEPTION (when its conditions hold): temporarily withhold: an SGLT2 inhibitor (withhold while foot complication is active) [UKKA 2023 implementation.peripheral_vascular_disease_and_amputation_risk.1] overrides continue: an SGLT2 inhibitor (reversible decrease in eGFR on initiation is generally not an indication to discontinue therapy) [KDIGO 2024 PP3.7.3]; continue: an SGLT2 inhibitor (until the need for dialysis or kidney transplantation arises) [UKKA 2023 implementation.people_with_or_without_dm_excluding_type_1.4]; continue: an SGLT2 inhibitor (interpret early post-initiation eGFR decline with caution as expected drug effect to avoid unwarranted discontinuation) [UKKA 2023 implementation.acute_kidney_injury_hypovolaemia_and_potassium.2] and 1 more

[C20] COVERAGE DIFFERENCE on an SGLT2 inhibitor: recommended by KDIGO 2024, NICE NG203, UKKA 2023; no applicable recommendation in ADA 2025

[C21] ASSUMPTIONS: diabetes_type = none (assumed: exclusion in UKKA 2023 implementation.people_with_or_without_dm_excluding_type_1.4 (1A), p.4 not mentioned); kidney_transplant = False (assumed: exclusion in UKKA 2023 implementation.people_with_or_without_dm_excluding_type_1.4 (1A), p.4 not mentioned); dialysis = False (assumed: exclusion in UKKA 2023 implementation.people_with_or_without_dm_excluding_type_1.4 (1A), p.4 not mentioned)

[C22] CAVEATS: stop: an SGLT2 inhibitor if pregnant = True — UKKA 2023 implementation.children_pregnancy_and_breastfeeding.2 (2D), p.5

[C23] WHY (guideline rationale): [UKKA 2023 rationale, p.15] Mycotic genital infections are recognised to occur more frequently in people treated with SGLT-2 inhibitors (on average risk is about 3-4-fold higher) and particularly in those individuals with DM [4, 48]. These infections are usually mild and easily treated. Good clinical care should include ensuring that individuals prescribed SGLT-2 inhibitors are aware of this complication, how to reduce the risk of it occurring and appropriate actions should they develop symptoms consistent with mycotic genital infections. In contrast to mycotic genital infections, Fournier’s gangrene is a rare condition that results from bacterial infection and it requires prompt and intensive medical and surgical mana

[C24] WHY (guideline rationale): [UKKA 2023 rationale, p.15] Randomised data from major trials show the increased risk of urinary tract infections (UTIs) with SGLT-2 inhibitors is small [4]. However, these drugs are being prescribed in people who have a high risk of UTIs and effective prompt management of these infections should be undertaken.

[C25] WHY (guideline rationale): [KDIGO 2024 rationale, p.100] Meta-analysis estimates of absolute benefits and harms for each 1000 people with CKD and T2D treated for 1 year with an SGLT2i were 11 fewer cardiovascular deaths or hospitalizations for heart failure, for approximately 1 episode of ketoacidosis and approximately 1 lower-limb amputation, respectively (and also 11 fewer people developing kidney disease progression and 4 fewer people with AKI). The corresponding benefits in people with CKD without diabetes were 15 fewer people with kidney disease progression, 5 fewer with AKI, and 2 fewer cardiovascular deaths or hospitalizations for heart failure per 1000 patient-years of treatment with no excess risk of ketoacidosis or amputation observed.51

REFERENCE:
Continue it, and consider prophylactic antifungal treatment, reviewed after 6 months or earlier if indicated (UKKA).

ANSWER:
The SGLT2 inhibitor should continue to be used. According to the UKKA 2023 guidelines, SGLT2 inhibitors can be continued during the treatment of mycotic genital infections [UKKA 2023 implementation.mycotic_genital_infections_and_fournier_s_gangrene.5]. Additionally, the UKKA 2023 guidelines recommend continuing SGLT2 inhibitors until the need for dialysis or kidney transplantation arises [UKKA 2023 implementation.people_with_or_without_dm_excluding_type_1.4]. There are no known facts that would override these recommendations, and the patient's recurrent infections do not change the guideline's stance on continuing the medication.

---

### R145
QUESTION:
A patient with anaemia of CKD has Hb 72 g/L. Should a red cell transfusion be given?
Clarifying question: Does the patient have iron deficiency? Is the patient receiving an erythropoiesis-stimulating agent (ESA)? What is the patient's serum ferritin level (in micrograms/L)?
Clinician's answer: The patient is not a transplant candidate.

CONTEXT (24 items):
[C1] APPLIES TO THIS CASE: [NICE NG203 1.9.7] grade [2006], p.47: advise on: an erythropoiesis-stimulating agent (ESA) (agree and revise route of ESA administration considering population, pain, frequency, preferences, efficacy and cost)
met: anaemia = True ✓
text: Agree the route of administration of ESAs between the person with anaemia of CKD and the prescriber, and revise as appropriate. Take into account the following factors: • patient population (for example, people having haemodialysis) • pain of injection • frequency of administration • the person's lifestyle and preferences • efficacy (for example, subcutaneous compared with intravenous administration, or long-acting compared with short-acting preparations) • cost of medicine supply.

[C2] APPLIES TO THIS CASE: [NICE NG203 1.9.6] grade [2006], p.46: advise on: an erythropoiesis-stimulating agent (ESA) (agree person-centred ESA treatment plan covering supply, delivery/administration flexibility, preferences, cost, self-care and regular review)
met: anaemia = True ✓
text: Agree a treatment plan between the prescriber and the person with anaemia of CKD that ensures ESA therapy is clinically effective, consistent and safe. The plan should be person-centred and include: • continuity of medicine supply • flexibility of where the medicine is delivered and administered • the person's lifestyle and preferences • cost of medicine supply • desire for self-care if appropriate • regular review of the plan in light of changing needs.

[C3] APPLIES TO THIS CASE: [NICE NG203 1.9.9] grade [2006], p.47: aim for: an erythropoiesis-stimulating agent (ESA) (adjust ESA dose and frequency by duration/route to keep rate of Hb increase between 10 and 20 g/litre/month)
met: anaemia = True ✓
text: When correcting anaemia of CKD, the dose and frequency of ESA should be: • determined by the duration of action and route of administration of the ESA • adjusted to keep the rate of Hb increase between 10 and 20 g/litre/month.

[C4] APPLIES TO THIS CASE: [NICE NG203 1.9.4] grade [2006], p.46: advise on: an erythropoiesis-stimulating agent (ESA) (discuss choice of ESA when starting and at review considering dialysis status, route, availability and evidence)
met: anaemia = True ✓
text: Discuss the choice of ESA with the person with anaemia of CKD when starting treatment and at subsequent review, taking into account: • the person's dialysis status • the route of administration • the local availability of ESAs • the lack of evidence comparing the efficacy of ESAs.

[C5] DOES NOT APPLY TO THIS PATIENT (a stated fact rules it out): [NICE NG203 1.9.21] p.54: start / offer: iron therapy (offer iron therapy before discussing ESA therapy; discuss risks, benefits and choice)
does not apply because: requires iron_deficiency = True, but the patient has iron_deficiency = no
text: Offer iron therapy to adults, children and young people with anaemia of CKD who are iron deficient and who are not receiving ESA therapy, before discussing ESA therapy. (In August 2021, this was an off-label use of intravenous iron products for some ages of children and young people. See NICE's information on prescribing medicines). • Discuss the risks and benefits of treatment options. Take into

[C6] DOES NOT APPLY TO THIS PATIENT (a stated fact rules it out): [NICE NG203 1.9.19] p.53: start / offer: iron therapy (offer maintenance iron once iron replete (e.g. 50-60 mg IV iron/week in haemodialysis; 1 mg/kg/week in children))
does not apply because: requires on_esa = True, but the patient has on_esa = no
text: Once the percentage of hypochromic red blood cells is less than 6%, reticulocyte Hb count or equivalent tests are above 29 pg, or transferrin saturation is greater than 20% and serum ferritin level is greater than 100 micrograms/litre, offer maintenance iron to people with anaemia of CKD who are receiving ESAs. The dosing regimen will depend on modality, for example people having haemodialysis wil

[C7] DOES NOT APPLY TO THIS PATIENT (a stated fact rules it out): [NICE NG203 1.9.23] p.55: start / offer: iron therapy (consider oral iron; offer IV iron if intolerant or target Hb not reached within 3 months)
does not apply because: requires iron_deficiency = True, but the patient has iron_deficiency = no; requires on_esa = True, but the patient has on_esa = no; requires age_group = child, but the patient has age not stated
text: Offer iron therapy to adults, children and young people with anaemia of CKD who are iron deficient and who are receiving ESA therapy. (In August 2021, this was an off-label use of intravenous iron products for some ages of children and young people. See NICE's information on prescribing medicines). • Discuss the risks and benefits of treatment options. Take into account the person's choice. • For

[C8] DOES NOT APPLY TO THIS PATIENT (a stated fact rules it out): [NICE NG203 1.9.24] p.55: start / offer: iron therapy (offer oral iron therapy only if IV iron is contraindicated or person chooses not to have IV iron after discussion)
does not apply because: requires on_esa = True, but the patient has on_esa = no
text: Offer oral iron therapy to adults and young people who are receiving ESA therapy only if: • intravenous iron therapy is contraindicated or • the person chooses not to have intravenous iron therapy after discussing the relative efficacy and side effects of oral and intravenous iron therapy.

[C9] DOES NOT APPLY TO THIS PATIENT (a stated fact rules it out): [NICE NG203 1.9.17] p.50: start / offer: iron therapy (offer iron (most adults need 500-1,000 mg) to achieve hypochromic RBC <6%, reticulocyte Hb >29 pg, or TSAT >20% and ferritin >100 micrograms/litre; IV iron requires resuscitation facilities)
does not apply because: requires on_esa = True, but the patient has on_esa = no
text: Offer iron therapy to adults, children and young people with anaemia of CKD who are receiving ESAs to achieve: • percentage of hypochromic red blood cells less than 6% (unless ferritin is greater than 800 micrograms/litre) • reticulocyte Hb count or equivalent tests above 29 pg (unless serum ferritin is greater than 800 micrograms/litre). If these tests are not available or the person has thalassa

[C10] DOES NOT APPLY TO THIS PATIENT (a stated fact rules it out): [NICE NG203 1.8.1] p.42: avoid / do not use: an erythropoiesis-stimulating agent (ESA) (do not start ESA with absolute iron deficiency without also managing the iron deficiency)
does not apply because: requires iron_deficiency = True, but the patient has iron_deficiency = no
text: ESA (erythropoietic stimulating agent) therapy should not be started in the presence of absolute iron deficiency without also managing the iron deficiency.

[C11] APPLIES ONLY IF (a condition that cannot be checked from the facts): [NICE NG203 1.8.5] grade [2006], p.42: start / offer: an erythropoiesis-stimulating agent (ESA) (start a trial of anaemia correction when uncertain whether comorbidities or prognosis would negate benefit from ESAs)
met: anaemia = True ✓
text: Start a trial of anaemia correction when there is uncertainty over whether the presence of comorbidities, or the prognosis, would negate benefit from correcting the anaemia with ESAs.
only if: uncertainty over whether comorbidities or prognosis would negate benefit

[C12] APPLIES ONLY IF (a condition that cannot be checked from the facts): [NICE NG203 1.8.4] grade [2006], p.42: avoid / do not use: an erythropoiesis-stimulating agent (ESA) (ESAs need not be administered if comorbidities or prognosis are likely to negate benefits of correcting anaemia)
met: anaemia = True ✓
text: ESAs need not be administered if the presence of comorbidities, or the prognosis, is likely to negate the benefits of correcting the anaemia.
only if: comorbidities or prognosis likely to negate benefits of correcting anaemia

[C13] APPLIES ONLY IF (a condition that cannot be checked from the facts): [NICE NG203 1.9.1] grade [2006], p.45: start / offer: an erythropoiesis-stimulating agent (ESA) (if likely to benefit in terms of quality of life and physical function)
met: anaemia = True ✓
text: Offer treatment with ESAs to adults, children and young people with anaemia of CKD who are likely to benefit in terms of quality of life and physical function.
only if: likely to benefit in terms of quality of life and physical function

[C14] APPLIES ONLY IF (a condition that cannot be checked from the facts): [NICE NG203 1.8.18] grade [2006], p.44: advise on: an erythropoiesis-stimulating agent (ESA) (take into account preferences on administration, dose frequency, pain, supply and storage when prescribing ESA)
met: applies to everyone with CKD
text: When prescribing ESA therapy, take into account the person's preferences about supervised- or self-administration, dose frequency, pain on injection, method of supplying ESA and storage.
only if: prescribing ESA therapy

[C15] APPLIES ONLY IF (a condition that cannot be checked from the facts): [NICE NG203 1.9.22] grade [2015], p.54: start / offer: an erythropoiesis-stimulating agent (ESA) (offer ESA therapy if needed after discussing iron therapy results)
met: applies to everyone with CKD
text: Discuss the results of the iron therapy with the person or, if appropriate, with their family or carers and offer ESA therapy if needed (see recommendation 1.9.1).
only if: ESA therapy needed after iron therapy

[C16] EXCEPTION (when its conditions hold): avoid / do not use: an erythropoiesis-stimulating agent (ESA) (ESAs need not be administered if comorbidities or prognosis are likely to negate benefits of correcting anaemia) [NICE NG203 1.8.4] overrides start / offer: an erythropoiesis-stimulating agent (ESA) (start a trial of anaemia correction when uncertain whether comorbidities or prognosis would negate benefit from ESAs) [NICE NG203 1.8.5]; start / offer: an erythropoiesis-stimulating agent (ESA) (if likely to benefit in terms of quality of life and physical function) [NICE NG203 1.9.1]; aim for: an erythropoiesis-stimulating agent (ESA) (adjust ESA dose and frequency by duration/route to keep rate of Hb increase between 10 and 20 g/litre/month) [NICE NG203 1.9.9] and 2 more

[C17] ASSUMPTIONS: age_group = adult (assumed: not stated; some guidance differs for children — say so if it applies)

[C18] CAVEATS: reduce the dose of: iron therapy (review iron dose at ferritin 500 µg/L; ferritin should not exceed 800 µg/L) if serum_ferritin ≥ 500.0 micrograms/L — NICE NG203 1.8.2 ([2006]), p.42

[C19] WHY (guideline rationale): [NICE NG203 rationale, p.49] In the 2015 guideline, an aspirational Hb range between 100 and 120 g/litre was recommended for adults, young people and children aged 2 years and over. For children under 2 years, the Hb range was between 95 and 115 g/litre. These were based on evidence for adults. In 2020, the committee reviewed the evidence specifically for children and young people. The only evidence for this population came from a single small low-quality study, comparing the effects of a high and low Hb target on left ventricular mass index. No difference in effect was found. Given the lack of evidence, the committee agreed that the recommendations made in 2015 should not be changed. The 2015 guideline recommended usin

[C20] WHY (guideline rationale): [NICE NG203 rationale, p.49] Full details of the evidence and the committee's discussion are in evidence review J: aspirational haemoglobin target range for children and young people with CKD.

[C21] OTHER RETRIEVED GUIDELINE TEXT (not checked against this patient; use only as background): [NICE NG203 1.9.2, p.45] Avoid blood transfusions if possible in people with anaemia of CKD in whom kidney transplant is a treatment option.

[C22] OTHER RETRIEVED GUIDELINE TEXT (not checked against this patient; use only as background): [NICE NG203 1.7.1, p.39] Consider investigating and managing anaemia in adults, children and young people with CKD if: • their haemoglobin (Hb) level falls to 110 g/litre or less (or 105 g/litre or less if younger than 2 years) or • they develop symptoms attributable to anaemia (such as tiredness, shortness of breath, lethargy and palpitations).

[C23] OUTCOME FOR EACH POSSIBLE ANSWER (the clinician could not say): - If serum_ferritin < 500 micrograms/L: advise on: an erythropoiesis-stimulating agent (ESA) (agree and revise route of ESA administration considering population, pain, frequency, preferences, efficacy and cost) [NICE NG203 1.9.7]; advise on: an erythropoiesis-stimulating agent (ESA) (agree person-centred ESA treatment plan covering supply, delivery/administration flexibility, preferences, cost, self-care and regular review) [NICE NG203 1.9.6]; advise on: an erythropoiesis-stimulating agent (ESA) (discuss choice of ESA when starting and at review considering dialysis status, route, availability and evidence) [NICE NG203 1.9.4]; aim for: an erythropoiesis-stimulating agent (ESA) (adjust ESA dose and frequency by duration/route to keep rate of Hb increase between 10 and 20 g/litre/month) [NICE NG203 1.9.9]

[C24] OUTCOME FOR EACH POSSIBLE ANSWER (the clinician could not say): - If serum_ferritin 500–800 micrograms/L or serum_ferritin ≥ 800 micrograms/L: advise on: an erythropoiesis-stimulating agent (ESA) (agree and revise route of ESA administration considering population, pain, frequency, preferences, efficacy and cost) [NICE NG203 1.9.7]; advise on: an erythropoiesis-stimulating agent (ESA) (agree person-centred ESA treatment plan covering supply, delivery/administration flexibility, preferences, cost, self-care and regular review) [NICE NG203 1.9.6]; advise on: an erythropoiesis-stimulating agent (ESA) (discuss choice of ESA when starting and at review considering dialysis status, route, availability and evidence) [NICE NG203 1.9.4]; aim for: an erythropoiesis-stimulating agent (ESA) (adjust ESA dose and frequency by duration/route to keep rate of Hb increase between 10 and 20 g/litre/month) [NICE NG203 1.9.9]; reduce the dose of: iron therapy (review iron dose at ferritin 500 µg/L; ferritin should not exceed 800 µg/L) [NICE NG203 1.8.2]

REFERENCE:
Decide on symptoms, quality of life and underlying conditions as well as Hb, after discussing risks and benefits with the person (NICE 1.10.10–1.10.11).

ANSWER:
The patient's hemoglobin level of 72 g/L is below the threshold for routine blood transfusion in chronic kidney disease (CKD) as per NICE NG203 [1.7.1]. However, the decision to give a red cell transfusion should be based on the patient's symptoms and the likelihood of benefit from erythropoiesis-stimulating agent (ESA) therapy. If the patient is likely to benefit in terms of quality of life and physical function [NICE NG203 1.9.1], ESA therapy should be considered. The route and dose of ESA should be tailored to the patient's needs, considering factors such as pain, frequency, and cost [NICE NG203 1.9.7, 1.9.6, 1.9.4]. If the patient's ferritin level is above 500 µg/L, the dose of iron therapy should be reviewed to prevent ferritin levels from exceeding 800 µg/L [NICE NG203 1.8.2].
