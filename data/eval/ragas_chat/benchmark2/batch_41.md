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

### R201
QUESTION:
How often should haemoglobin be monitored in a person with anaemia of CKD who is on ESA therapy?

CONTEXT (8 items):
[C1] APPLIES TO THIS CASE: [NICE NG203 1.9.11] grade [2021], p.48: monitor: haemoglobin monitoring (close monitoring to ensure lowest approved dose of ESA is used for adequate symptom control)
met: anaemia = True ✓
text: Do not routinely correct Hb to normal levels with ESAs in adults, children and young people with anaemia of CKD. • Typically maintain the aspirational Hb range between 100 and 120 g/litre for adults, young people and children aged 2 years and over, and between 95 and 115 g/litre for children under 2 years, reflecting the lower normal range in that age group. • To keep the Hb level within the aspirational range, do not wait until Hb levels are outside the aspirational range before adjusting treat

[C2] APPLIES TO THIS CASE: [NICE NG203 1.10.3] grade [2006], p.56: monitor: haemoglobin monitoring (Every 2 to 4 weeks in induction phase, every 1 to 3 months in maintenance phase, and more frequently after ESA dose adjustment)
met: anaemia = True ✓; on_esa = True ✓
text: In adults, children and young people with anaemia of CKD, monitor Hb: • every 2 to 4 weeks in the induction phase of ESA therapy • every 1 to 3 months in the maintenance phase of ESA therapy • more frequently after an ESA dose adjustment • in a clinical setting chosen in discussion with the person, taking into account their convenience and local healthcare systems.

[C3] APPLIES ONLY IF (a condition that cannot be checked from the facts): [NICE NG203 1.8.6] grade [2006], p.43: monitor: haemoglobin monitoring (assess effectiveness of ESA therapy trial after an agreed interval)
met: anaemia = True ✓; on_esa = True ✓
text: If a trial of ESA therapy is carried out, assess the effectiveness of the trial after an agreed interval. Agree with the person with anaemia of CKD (and their families and carers, if appropriate) whether or not to continue ESA therapy.
only if: trial of ESA therapy carried out; after an agreed interval

[C4] APPLIES ONLY IF (a condition that cannot be checked from the facts): [NICE NG203 1.8.7] grade [2006], p.43: monitor: haemoglobin monitoring (review treatment after an agreed interval to decide whether or not to continue using ESAs)
met: on_esa = True ✓
text: Review treatment in all people started on ESA therapy after an agreed interval to decide whether or not to continue using ESAs.
only if: after an agreed interval

[C5] WHY (guideline rationale): [NICE NG203 rationale, p.49] Full details of the evidence and the committee's discussion are in evidence review J: aspirational haemoglobin target range for children and young people with CKD.

[C6] WHY (guideline rationale): [NICE NG203 rationale, p.63] There was a significant amount of evidence (of varying quality) for adults with stage 5 CKD who are having dialysis. However, evidence was limited for adults not on dialysis, and for children and young people. The committee agreed to extrapolate from the evidence for adults with stage 5 CKD on dialysis, so they could make recommendations for the other groups. People's preferences need to be taken into account when offering phosphate binders, because this could have an impact on adherence. The differences in phosphate binder formulations (for example, chewable and non-chewable) and the effect this has on how they are taken (before, with or after food) mean that people will often prefer one ph

[C7] OTHER RETRIEVED GUIDELINE TEXT (not checked against this patient; use only as background): [NICE NG203 1.10.4, p.57] After other causes of anaemia, such as intercurrent illness or chronic blood loss have been excluded, regard people with anaemia of CKD as resistant to ESAs when: • an aspirational Hb range is not achieved despite treatment with 300 IU/kg/ week or more of subcutaneous epoetin or 450 IU/kg/week or more of intravenous epoetin or 1.5 micrograms/kg/week of darbepoetin or • there is a continued need fo

[C8] OTHER RETRIEVED GUIDELINE TEXT (not checked against this patient; use only as background): [NICE NG203 1.8.6, p.43] If a trial of ESA therapy is carried out, assess the effectiveness of the trial after an agreed interval. Agree with the person with anaemia of CKD (and their families and carers, if appropriate) whether or not to continue ESA therapy.

REFERENCE:
Monitor Hb every 2 to 4 weeks (NICE 1.10.3).

ANSWER:
[NICE NG203 1.10.3] recommends monitoring haemoglobin every 2 to 4 weeks during the induction phase and every 1 to 3 months during the maintenance phase when a person with anaemia of CKD is on ESA therapy. If the patient is already on ESA therapy, haemoglobin should be monitored every 2 to 4 weeks in the induction phase and every 1 to 3 months in the maintenance phase. If a trial of ESA therapy has been carried out, haemoglobin should be monitored more frequently after an ESA dose adjustment and after an agreed interval to assess the effectiveness of the therapy and decide whether to continue it. If the patient is not on ESA therapy, the recommendation does not apply.

---

### R202
QUESTION:
An adult with CKD has osteoporosis. Can a bisphosphonate be offered?
Clarifying question: Does the patient have diabetes, and if so which type; what is the patient's current eGFR; and what is the patient's urine albumin-to-creatinine ratio (ACR)?
Clinician's answer: Her eGFR is below 30.
Clarifying question: Does the patient have established ischaemic cardiovascular disease (e.g. MI, coronary disease, ischaemic stroke), has the patient had an episode of acute kidney injury, and does the patient have hypertension?
Clinician's answer: As I said: Her eGFR is below 30. Nothing else is known.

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

[C9] WOULD APPLY DEPENDING ON UNKNOWN FACTS: [NICE NG203 1.12.2] grade [2008], p.65: test with: bone-mineral tests (calcium, phosphate, PTH, vitamin D) (Measure serum calcium, phosphate and parathyroid hormone concentrations; determine subsequent frequency by measured values and clinical circumstances)
met: age_group = adult ✓; eGFR < 30.0 mL/min/1.73m² ✓
text: Measure serum calcium, phosphate and parathyroid hormone concentrations in adults with a GFR of less than 30 ml/min/1.73 m² (GFR category G4 or G5). Determine the subsequent frequency of testing by the measured values and the clinical circumstances. If doubt exists, seek specialist opinion.
applies only if: ckd_g_category in ['G4', 'G5'] (not known for this patient)

[C10] WOULD APPLY DEPENDING ON UNKNOWN FACTS: [NICE NG203 1.12.8] grade [2014], p.66: start / offer: oral sodium bicarbonate (consider oral sodium bicarbonate)
met: age_group = adult ✓; eGFR < 30.0 mL/min/1.73m² ✓
text: Consider oral sodium bicarbonate supplementation for adults with both: • a GFR less than 30 ml/min/1.73 m² (GFR category G4 or G5) and • a serum bicarbonate concentration of less than 20 mmol/litre.
applies only if: serum_bicarbonate < 20.0 mmol/L (not known for this patient)

[C11] WOULD APPLY DEPENDING ON UNKNOWN FACTS: [UKKA 2023 implementation.children_pregnancy_and_breastfeeding.1] grade 2D, p.5: advise on: patient education (counsel prior to conception on the risks of SGLT-2 inhibitors during pregnancy)
met: applies to everyone with CKD
text: We suggest that all women of child-bearing potential are counselled, prior to conception, on the risks of SGLT-2 inhibitors during pregnancy
applies only if: sex = female AND childbearing_potential = True (not known for this patient)

[C12] WOULD APPLY DEPENDING ON UNKNOWN FACTS: [KDIGO 2024 PP2.2.1] grade n/a, p.41: refer for: referral to nephrology (5-year kidney failure risk 3–5% can be used, in addition to eGFR/ACR criteria)
met: applies to everyone with CKD
text: A 5-year kidney failure risk of 3%–5% can be used to determine need for nephrology referral in addition to criteria based on eGFR or urine ACR, and other clinical considerations.
applies only if: kfre_5yr ≥ 3.0 % (not known for this patient)

[C13] WOULD APPLY DEPENDING ON UNKNOWN FACTS: [KDIGO 2024 PP3.10.1] grade n/a, p.45: start / offer: oral sodium bicarbonate (consider pharmacological treatment ± dietary intervention)
met: age_group = adult ✓
text: In people with CKD, consider use of pharmacological treatment with or without dietary intervention to prevent development of acidosis with potential clinical implications (e.g., serum bicarbonate <18 mmol/l in adults).
applies only if: serum_bicarbonate < 18.0 mmol/L (not known for this patient)

[C14] WOULD APPLY DEPENDING ON UNKNOWN FACTS: [NICE NG203 1.1.21] grade [2021], p.13: test with: a urine ACR test (offer testing for CKD (structural renal tract disease, recurrent calculi, or prostatic hypertrophy))
met: age_group = adult ✓
text: Offer testing for CKD using eGFRcreatinine and ACR to adults with any of the following risk factors: • diabetes • hypertension • previous episode of acute kidney injury • cardiovascular disease (ischaemic heart disease, chronic heart failure, peripheral vascular disease or cerebral vascular disease) • structural renal tract disease, recurrent renal calculi or prostatic hypertrophy • multisystem diseases with potential kidney involvement, for example, systemic lupus erythematosus • gout • family
applies only if: urinary_outflow_obstruction = True (not known for this patient)

[C15] WOULD APPLY DEPENDING ON UNKNOWN FACTS: [ADA 2025 11.10] grade B, p.3: refer for: referral to nephrology (refer)
met: applies to everyone with CKD
text: Refer to a nephrologist for uncertainty about the etiology of kidney disease, difficult management issues, and rapidly progressing kidney disease.
applies only if: egfr_rapid_decline = True (not known for this patient)

[C16] WOULD APPLY DEPENDING ON UNKNOWN FACTS: [KDIGO 2024 PP2.1.3] grade n/a, p.40: test with: creatinine-based eGFR (change in eGFR >20% on subsequent test warrants evaluation)
met: applies to everyone with CKD
text: For people with CKD, a change in eGFR of >20% on a subsequent test exceeds the expected variability and warrants evaluation.
applies only if: egfr_drop_pct > 20.0 % (not known for this patient)

[C17] DOES NOT APPLY TO THIS PATIENT (a stated fact rules it out): [NICE NG203 1.6.8] p.33: monitor: monitoring eGFR and ACR (per 1.3.1/1.3.2; consider discussing with a nephrologist if eGFR declines or ACR increases)
does not apply because: requires uACR > 30.0 mg/mmol, but the patient has uACR = 0 mg/mmol
text: For adults with CKD but without diabetes: • refer for nephrology assessment and offer an ARB or an ACE inhibitor (titrated to the highest licensed dose that they can tolerate), if ACR is 70 mg/ mmol or more • monitor in line with recommendations 1.3.1 and 1.3.2 if ACR is above 30 but below 70 mg/mmol; consider discussing with a nephrologist if eGFR declines or ACR increases.

[C18] DOES NOT APPLY TO THIS PATIENT (a stated fact rules it out): [NICE NG203 1.6.6] p.32: monitor: monitoring eGFR and ACR (per 1.3.1/1.3.2; consider discussing with a nephrologist if eGFR declines or ACR increases)
does not apply because: requires age_group = child, but the patient has age not stated; requires uACR > 30.0 mg/mmol, but the patient has uACR = 0 mg/mmol
text: For children and young people with CKD but without diabetes: • offer an ARB or an ACE inhibitor (titrated to the highest licensed dose that they can tolerate) if ACR is 70 mg/mol or more • monitor in line with recommendations 1.3.1 and 1.3.2 if ACR is above 30 mg/ mmol but below 70 mg/mmol; consider discussing with a nephrologist if eGFR declines or ACR increases.

[C19] DOES NOT APPLY TO THIS PATIENT (a stated fact rules it out): [NICE NG203 1.6.8] p.33: refer for: referral to nephrology (for nephrology assessment)
does not apply because: requires uACR ≥ 70.0 mg/mmol, but the patient has uACR = 0 mg/mmol
text: For adults with CKD but without diabetes: • refer for nephrology assessment and offer an ARB or an ACE inhibitor (titrated to the highest licensed dose that they can tolerate), if ACR is 70 mg/ mmol or more • monitor in line with recommendations 1.3.1 and 1.3.2 if ACR is above 30 but below 70 mg/mmol; consider discussing with a nephrologist if eGFR declines or ACR increases.

[C20] DOES NOT APPLY TO THIS PATIENT (a stated fact rules it out): [NICE NG203 1.12.1] p.65: avoid / do not use: bone-mineral tests (calcium, phosphate, PTH, vitamin D) (do not routinely measure calcium, phosphate, parathyroid hormone and vitamin D levels)
does not apply because: requires eGFR ≥ 30.0 mL/min/1.73m², but the patient has eGFR < 30 mL/min/1.73m²; requires ckd_g_category in ['G1', 'G2', 'G3a', 'G3b'], but the patient has eGFR < 30 mL/min/1.73m²
text: Do not routinely measure calcium, phosphate, parathyroid hormone and vitamin D levels in adults with a GFR of 30 ml/min/1.73 m² or more (GFR category G1, G2 or G3).

[C21] DOES NOT APPLY TO THIS PATIENT (a stated fact rules it out): [NICE NG203 1.8.9] p.43: start / offer: a HIF prolyl-hydroxylase inhibitor (vadadustat recommended as an option for symptomatic anaemia caused by CKD on maintenance dialysis (TA1035))
does not apply because: requires anaemia = True, but the patient has anaemia = no
text: Vadadustat is recommended as an option for treating symptomatic anaemia caused by CKD in adults having maintenance dialysis. For full details, see NICE's technology appraisal guidance on vadadustat (TA1035, 2025).

[C22] DOES NOT APPLY TO THIS PATIENT (a stated fact rules it out): [NICE NG203 1.9.11] p.48: aim for: the haemoglobin target (maintain aspirational Hb 100 to 120 g/litre; avoid Hb above 120 g/litre; adjust ESA when Hb is within 5 g/litre of limits)
does not apply because: requires anaemia = True, but the patient has anaemia = no
text: Do not routinely correct Hb to normal levels with ESAs in adults, children and young people with anaemia of CKD. • Typically maintain the aspirational Hb range between 100 and 120 g/litre for adults, young people and children aged 2 years and over, and between 95 and 115 g/litre for children under 2 years, reflecting the lower normal range in that age group. • To keep the Hb level within the aspir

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
NICE NG203's bisphosphonate recommendation covers only GFR 30 or above; it does not recommend them at G4–G5, so seek specialist advice.

ANSWER:
The evidence does not provide specific recommendations for offering bisphosphonates to adults with CKD and an eGFR below 30. The NICE guideline [NG203 1.12.3] suggests offering bisphosphonates for prevention and treatment of osteoporosis in adults with a GFR of 30 mL/min/1.73m² or more, but this does not apply to this patient. The KDIGO guideline [2024 R3.15.1.2] recommends statin treatment for adults aged 50 years or older with CKD and an eGFR ≥60 mL/min/1.73m², which also does not apply. Given the patient's eGFR below 30, the guidelines do not directly address whether bisphosphonates can be offered, and thus the clinician should consider other factors such as the patient's bone mineral density and risk of fractures.

---

### R203
QUESTION:
Should an adult with CKD G3b be given vitamin D supplements to protect against CKD–mineral and bone disorder?
Clarifying question: Does the patient have vitamin D deficiency (25-hydroxyvitamin D level < 20 ng/mL)?
Clinician's answer: The patient is not deficient in vitamin D.

CONTEXT (5 items):
[C1] APPLIES TO THIS CASE: [NICE NG203 1.12.4] grade [2014], p.66: avoid / do not use: vitamin D supplements (do not routinely offer vitamin D supplementation to manage or prevent CKD-mineral and bone disorders)
met: applies to everyone with CKD
text: Do not routinely offer vitamin D supplementation to manage or prevent CKD–mineral and bone disorders.

[C2] DOES NOT APPLY TO THIS PATIENT (a stated fact rules it out): [NICE NG203 1.12.6] p.66: start / offer: vitamin D supplements (alfacalcidol or calcitriol)
does not apply because: requires eGFR < 30.0 mL/min/1.73m², but the patient has eGFR not stated; requires ckd_g_category in ['G4', 'G5'], but the patient has eGFR not stated
text: If vitamin D deficiency has been corrected and symptoms of CKD–mineral and bone disorders persist, offer alfacalcidol (1-alpha-hydroxycholecalciferol) or calcitriol (1-25-dihydroxycholecalciferol) to people with a GFR of less than 30 ml/ min/1.73 m² (GFR category G4 or G5).

[C3] DOES NOT APPLY TO THIS PATIENT (a stated fact rules it out): [NICE NG203 1.12.5] p.66: start / offer: vitamin D supplements (colecalciferol or ergocalciferol)
does not apply because: requires vitamin_d_deficiency = True, but the patient has vitamin_d_deficiency = no
text: Offer colecalciferol or ergocalciferol to treat vitamin D deficiency in people with CKD and vitamin D deficiency.

[C4] OTHER RETRIEVED GUIDELINE TEXT (not checked against this patient; use only as background): [NICE NG203 1.12.6, p.66] If vitamin D deficiency has been corrected and symptoms of CKD–mineral and bone disorders persist, offer alfacalcidol (1-alpha-hydroxycholecalciferol) or calcitriol (1-25-dihydroxycholecalciferol) to people with a GFR of less than 30 ml/ min/1.73 m² (GFR category G4 or G5).

[C5] OTHER RETRIEVED GUIDELINE TEXT (not checked against this patient; use only as background): [NICE NG203 1.12.5, p.66] Offer colecalciferol or ergocalciferol to treat vitamin D deficiency in people with CKD and vitamin D deficiency.

REFERENCE:
Do not routinely offer vitamin D supplementation to manage or prevent CKD–MBD (NICE 1.12.4).

ANSWER:
[NICE NG203 1.12.4] advises against routinely offering vitamin D supplementation to manage or prevent CKD-mineral and bone disorders in adults with CKD G3b. Since the patient is not deficient in vitamin D and has an eGFR not stated, which does not meet the criteria for the other guidelines, vitamin D supplements are not recommended for this patient.

---

### R204
QUESTION:
A 45-year-old with CKD has haemoglobin 105 g/L and an eGFR of 70 ml/min/1.73 m². Should anaemia of CKD be assumed, and should erythropoietin levels be measured, according to NICE NG203?
Clarifying question: Is the patient on haemodialysis or peritoneal dialysis? (options: haemodialysis, peritoneal, none), and does the patient have anaemia (of CKD)?
Clinician's answer: I don't know; no further information is available.

CONTEXT (14 items):
[C1] APPLIES TO THIS CASE: [NICE NG203 1.10.2] grade [2006, amended 2015], p.56: monitor: iron status tests (carry out routine monitoring of iron stores using serum ferritin at intervals of 1 to 3 months to prevent iron overload)
met: applies to everyone with CKD
text: Carry out routine monitoring of iron stores to prevent iron overload using serum ferritin at intervals of 1 to 3 months.

[C2] APPLIES TO THIS CASE: [NICE NG203 1.7.4] grade [2015], p.42: avoid / do not use: iron status tests (do not use transferrin saturation or serum ferritin alone to assess iron deficiency)
met: applies to everyone with CKD
text: Do not request transferrin saturation or serum ferritin measurement alone to assess iron deficiency status in people with anaemia of CKD.

[C3] WOULD APPLY DEPENDING ON UNKNOWN FACTS: [NICE NG203 1.7.3] grade [2015], p.41: test with: iron status tests (every 1 to 3 months: use % HRC (>6%) if processed within 6h, else CHr (<29 pg), or TSAT (<20%) + serum ferritin (<100 micrograms/L) if unavailable or thalassaemia/trait)
met: applies to everyone with CKD
text: Carry out testing to diagnose iron deficiency and determine potential responsiveness to iron therapy and long-term iron requirements every 3 months (every 1 to 3 months for people having haemodialysis). • Use percentage of hypochromic red blood cells (% HRC; more than 6%), but only if processing of blood sample is possible within 6 hours. • If using percentage of hypochromic red blood cells is not possible, use reticulocyte Hb content (CHr; less than 29 pg) or equivalent tests – for example, ret
applies only if: dialysis_modality = haemodialysis (not known for this patient)

[C4] DOES NOT APPLY TO THIS PATIENT (a stated fact rules it out): [NICE NG203 1.9.11] p.48: monitor: haemoglobin monitoring (close monitoring to ensure lowest approved dose of ESA is used for adequate symptom control)
does not apply because: requires anaemia = True, but the patient has anaemia = no
text: Do not routinely correct Hb to normal levels with ESAs in adults, children and young people with anaemia of CKD. • Typically maintain the aspirational Hb range between 100 and 120 g/litre for adults, young people and children aged 2 years and over, and between 95 and 115 g/litre for children under 2 years, reflecting the lower normal range in that age group. • To keep the Hb level within the aspir

[C5] DOES NOT APPLY TO THIS PATIENT (a stated fact rules it out): [NICE NG203 1.10.3] p.56: monitor: haemoglobin monitoring (Every 2 to 4 weeks in induction phase, every 1 to 3 months in maintenance phase, and more frequently after ESA dose adjustment)
does not apply because: requires anaemia = True, but the patient has anaemia = no
text: In adults, children and young people with anaemia of CKD, monitor Hb: • every 2 to 4 weeks in the induction phase of ESA therapy • every 1 to 3 months in the maintenance phase of ESA therapy • more frequently after an ESA dose adjustment • in a clinical setting chosen in discussion with the person, taking into account their convenience and local healthcare systems.

[C6] DOES NOT APPLY TO THIS PATIENT (a stated fact rules it out): [NICE NG203 1.8.6] p.43: monitor: haemoglobin monitoring (assess effectiveness of ESA therapy trial after an agreed interval)
does not apply because: requires anaemia = True, but the patient has anaemia = no
text: If a trial of ESA therapy is carried out, assess the effectiveness of the trial after an agreed interval. Agree with the person with anaemia of CKD (and their families and carers, if appropriate) whether or not to continue ESA therapy.

[C7] DOES NOT APPLY TO THIS PATIENT (a stated fact rules it out): [NICE NG203 1.10.1] p.56: avoid / do not use: iron status tests (Do not check iron levels earlier than 1 week after administering intravenous iron; timing depends on product and dose)
does not apply because: requires anaemia = True, but the patient has anaemia = no
text: Do not check iron levels earlier than 1 week after administering intravenous iron in adults, children and young people with anaemia of CKD. The length of time to monitoring of iron status is dependent on the product used and the amount of iron given.

[C8] WHY (guideline rationale): [NICE NG203 rationale, p.49] In the 2015 guideline, an aspirational Hb range between 100 and 120 g/litre was recommended for adults, young people and children aged 2 years and over. For children under 2 years, the Hb range was between 95 and 115 g/litre. These were based on evidence for adults. In 2020, the committee reviewed the evidence specifically for children and young people. The only evidence for this population came from a single small low-quality study, comparing the effects of a high and low Hb target on left ventricular mass index. No difference in effect was found. Given the lack of evidence, the committee agreed that the recommendations made in 2015 should not be changed. The 2015 guideline recommended usin

[C9] WHY (guideline rationale): [NICE NG203 rationale, p.49] Full details of the evidence and the committee's discussion are in evidence review J: aspirational haemoglobin target range for children and young people with CKD.

[C10] WHY (guideline rationale): [NICE NG203 rationale, p.63] There was a significant amount of evidence (of varying quality) for adults with stage 5 CKD who are having dialysis. However, evidence was limited for adults not on dialysis, and for children and young people. The committee agreed to extrapolate from the evidence for adults with stage 5 CKD on dialysis, so they could make recommendations for the other groups. People's preferences need to be taken into account when offering phosphate binders, because this could have an impact on adherence. The differences in phosphate binder formulations (for example, chewable and non-chewable) and the effect this has on how they are taken (before, with or after food) mean that people will often prefer one ph

[C11] OTHER RETRIEVED GUIDELINE TEXT (not checked against this patient; use only as background): [NICE NG203 1.7.2, p.39] In adults, children and young people with anaemia (see recommendation 1.7.3): • If eGFR is above 60 ml/min/1.73 m², investigate other causes of anaemia as it is unlikely to be caused by CKD. • If eGFR is between 30 and 60 ml/min/1.73 m²: － investigate other causes of anaemia, but － use clinical judgement to decide how extensive this investigation should be, because the anaemia may be caused by CKD

[C12] OTHER RETRIEVED GUIDELINE TEXT (not checked against this patient; use only as background): [NICE NG203 1.7.1, p.39] Consider investigating and managing anaemia in adults, children and young people with CKD if: • their haemoglobin (Hb) level falls to 110 g/litre or less (or 105 g/litre or less if younger than 2 years) or • they develop symptoms attributable to anaemia (such as tiredness, shortness of breath, lethargy and palpitations).

[C13] OUTCOME FOR EACH POSSIBLE ANSWER (the clinician could not say): - If dialysis_modality = haemodialysis: avoid / do not use: iron status tests (do not use transferrin saturation or serum ferritin alone to assess iron deficiency) [NICE NG203 1.7.4]; monitor: iron status tests (carry out routine monitoring of iron stores using serum ferritin at intervals of 1 to 3 months to prevent iron overload) [NICE NG203 1.10.2]; test with: iron status tests (every 1 to 3 months: use % HRC (>6%) if processed within 6h, else CHr (<29 pg), or TSAT (<20%) + serum ferritin (<100 micrograms/L) if unavailable or thalassaemia/trait) [NICE NG203 1.7.3]

[C14] OUTCOME FOR EACH POSSIBLE ANSWER (the clinician could not say): - If dialysis_modality = peritoneal or dialysis_modality = none: avoid / do not use: iron status tests (do not use transferrin saturation or serum ferritin alone to assess iron deficiency) [NICE NG203 1.7.4]; monitor: iron status tests (carry out routine monitoring of iron stores using serum ferritin at intervals of 1 to 3 months to prevent iron overload) [NICE NG203 1.10.2]; test with: iron status tests (every 3 months: use % HRC (>6%) if processed within 6h, else CHr (<29 pg), or TSAT (<20%) + serum ferritin (<100 micrograms/L) if unavailable or thalassaemia/trait) [NICE NG203 1.7.3]

REFERENCE:
No. With eGFR above 60 the anaemia is unlikely to be caused by CKD, so investigate other causes. Do not routinely measure erythropoietin levels for diagnosing or managing anaemia of CKD.

ANSWER:
Insufficient evidence to determine whether anaemia of CKD should be assumed or whether erythropoietin levels should be measured, as the patient's haemoglobin level and the need for ESA therapy are not specified. However, according to NICE NG203, iron status tests should be monitored every 1 to 3 months using serum ferritin to prevent iron overload, unless the patient is on haemodialysis, in which case % HRC or CHr should be used instead.

---

### R205
QUESTION:
Per NICE NG203, how should a first eGFR result below 60 ml/min/1.73 m² in an adult who has never been tested before be confirmed?

CONTEXT (20 items):
[C1] APPLIES TO THIS CASE: [NICE NG203 1.3.2] grade [2021], p.18: monitor: creatinine-based eGFR (use table 2 minimum frequency, tailored by underlying cause, rate of eGFR decline or ACR rise, comorbidities, treatment changes, intercurrent illness, or conservative management)
met: applies to everyone with CKD
text: Use table 2 to guide the minimum frequency of eGFRcreatinine monitoring, but tailor it according to: • the underlying cause of CKD • the rate of decline in eGFR or increase in ACR (but be aware that CKD progression is often non-linear) • other risk factors, including heart failure, diabetes and hypertension • changes to their treatment (such as renin–angiotensin–aldosterone system [RAAS] antagonists, NSAIDs and diuretics) • intercurrent illness (for example acute kidney injury) • whether they ha

[C2] APPLIES TO THIS CASE: [NICE NG203 1.3.6] grade [2008, amended 2014], p.21: monitor: creatinine-based eGFR (extrapolate current rate of GFR decline when assessing progression and planning interventions, particularly if lifetime KRT may be needed)
met: applies to everyone with CKD
text: When assessing CKD progression, extrapolate the current rate of decline of GFR and take this into account when planning intervention strategies, particularly if it suggests that the person might need renal replacement therapy in their lifetime.

[C3] APPLIES TO THIS CASE: [NICE NG203 1.3.4] grade [2008, amended 2014], p.21: monitor: creatinine-based eGFR (obtain a minimum of 3 GFR estimations over a period of not less than 90 days to identify rate of CKD progression)
met: applies to everyone with CKD
text: Take the following steps to identify the rate of progression of CKD: • Obtain a minimum of 3 GFR estimations over a period of not less than 90 days. • In adults with a new finding of reduced GFR, repeat the GFR within 2 weeks to exclude causes of acute deterioration of GFR. For example, acute kidney injury or starting renin–angiotensin system antagonist therapy.

[C4] WOULD APPLY DEPENDING ON UNKNOWN FACTS: [NICE NG203 1.1.21] grade [2021], p.13: test with: creatinine-based eGFR (offer testing for CKD)
met: age_group = adult ✓
text: Offer testing for CKD using eGFRcreatinine and ACR to adults with any of the following risk factors: • diabetes • hypertension • previous episode of acute kidney injury • cardiovascular disease (ischaemic heart disease, chronic heart failure, peripheral vascular disease or cerebral vascular disease) • structural renal tract disease, recurrent renal calculi or prostatic hypertrophy • multisystem diseases with potential kidney involvement, for example, systemic lupus erythematosus • gout • family
applies only if: hypertension = True (not known for this patient)

[C5] WOULD APPLY DEPENDING ON UNKNOWN FACTS: [NICE NG203 1.1.20] grade [2021], p.13: monitor: creatinine-based eGFR (monitor GFR at least annually (long-term chronic use of NSAIDs))
met: applies to everyone with CKD
text: Monitor GFR at least annually in adults, children and young people who are taking medicines that can adversely affect kidney function, such as calcineurin inhibitors (for example, ciclosporin or tacrolimus), lithium or non-steroidal anti-inflammatory drugs (long-term chronic use of NSAIDs).
applies only if: on_nsaid = True (not known for this patient)

[C6] WOULD APPLY DEPENDING ON UNKNOWN FACTS: [NICE NG203 1.3.8] grade [2008], p.22: monitor: creatinine-based eGFR (monitor effects of NSAIDs on GFR, particularly with low baseline GFR or other progression risks; exercise caution with prolonged use)
met: age_group = adult ✓
text: In adults with CKD the chronic use of NSAIDs may be associated with progression and acute use is associated with a reversible decrease in GFR. Exercise caution when giving NSAIDs to people with CKD over prolonged periods of time. Monitor the effects on GFR, particularly in people with a low baseline GFR and/or in the presence of other risks for progression.
applies only if: on_nsaid = True (not known for this patient)

[C7] WOULD APPLY DEPENDING ON UNKNOWN FACTS: [NICE NG203 1.1.3] grade [2008], p.8: test with: creatinine-based eGFR (interpret eGFRcreatinine with caution: reduced muscle mass overestimates, increased muscle mass underestimates GFR)
met: age_group = adult ✓
text: Interpret eGFRcreatinine with caution in adults with extremes of muscle mass, for example, in bodybuilders, people who have had an amputation or people with muscle wasting disorders. (Reduced muscle mass will lead to overestimation and increased muscle mass to underestimation of the GFR.)
applies only if: muscle_mass_extreme = True (not known for this patient)

[C8] DOES NOT APPLY TO THIS PATIENT (a stated fact rules it out): [NICE NG203 1.1.23] p.14: test with: creatinine-based eGFR (consider testing for CKD (structural renal tract disease or recurrent calculi))
does not apply because: requires age_group = child, but the patient has age not stated
text: Consider testing for CKD using eGFRcreatinine and ACR in children and young people with any of the following risk factors: • low birth weight (2,500 g or lower) • diabetes • hypertension • cardiac disease • structural renal tract disease or recurrent renal calculi • multisystem diseases with potential kidney involvement, for example, systemic lupus erythematosus • family history of end-stage renal

[C9] DOES NOT APPLY TO THIS PATIENT (a stated fact rules it out): [NICE NG203 1.1.22] p.14: test with: creatinine-based eGFR (offer testing for CKD (also applies to solitary functioning kidney))
does not apply because: requires age_group = child, but the patient has age not stated
text: Offer testing for CKD using eGFRcreatinine and ACR to children and young people with any of the following risk factors: • previous episode of acute kidney injury • solitary functioning kidney.

[C10] APPLIES ONLY IF (a condition that cannot be checked from the facts): [NICE NG203 1.1.15] grade [2021], p.11: test with: creatinine-based eGFR (offer testing if unexplained proteinuria is an incidental finding on a reagent strip)
met: applies to everyone with CKD
text: If unexplained proteinuria is an incidental finding on a reagent strip, offer testing for CKD using eGFRcreatinine and ACR.
only if: unexplained proteinuria is an incidental finding on a reagent strip

[C11] APPLIES ONLY IF (a condition that cannot be checked from the facts): [NICE NG203 1.1.8] grade [2008], p.8: test with: creatinine-based eGFR (repeat within 2 weeks in an adult not previously tested; allow for ±5% serum creatinine variability)
met: age_group = adult ✓; eGFR < 60.0 mL/min/1.73m² ✓
text: Confirm an eGFR result of less than 60 ml/min/1.73 m² in an adult not previously tested by repeating the test within 2 weeks. Allow for biological and analytical variability of serum creatinine (±5%) when interpreting changes in eGFR.
only if: not previously tested

[C12] APPLIES ONLY IF (a condition that cannot be checked from the facts): [NICE NG203 1.1.24] grade [2021], p.14: avoid / do not use: creatinine-based eGFR (do not use age, gender, ethnicity, or obesity (without metabolic syndrome, diabetes, or hypertension) as risk factors indicating testing for CKD)
met: applies to everyone with CKD
text: Do not use any of the following as risk factors indicating testing for CKD in adults, children and young people: • age • gender • ethnicity • obesity in the absence of metabolic syndrome, diabetes or hypertension.
only if: the only reason for testing is age, gender, ethnicity or obesity alone

[C13] APPLIES ONLY IF (a condition that cannot be checked from the facts): [NICE NG203 1.3.4] grade [2008, amended 2014], p.21: test with: creatinine-based eGFR (repeat GFR within 2 weeks in adults with a new finding of reduced GFR to exclude acute deterioration (e.g. AKI or starting RAS antagonist))
met: age_group = adult ✓
text: Take the following steps to identify the rate of progression of CKD: • Obtain a minimum of 3 GFR estimations over a period of not less than 90 days. • In adults with a new finding of reduced GFR, repeat the GFR within 2 weeks to exclude causes of acute deterioration of GFR. For example, acute kidney injury or starting renin–angiotensin system antagonist therapy.
only if: new finding of reduced GFR

[C14] APPLIES ONLY IF (a condition that cannot be checked from the facts): [NICE NG203 1.1.21] grade [2021], p.13: test with: creatinine-based eGFR (offer testing for CKD in adults with multisystem diseases with potential kidney involvement (e.g. SLE) or incidental proteinuria)
met: age_group = adult ✓
text: Offer testing for CKD using eGFRcreatinine and ACR to adults with any of the following risk factors: • diabetes • hypertension • previous episode of acute kidney injury • cardiovascular disease (ischaemic heart disease, chronic heart failure, peripheral vascular disease or cerebral vascular disease) • structural renal tract disease, recurrent renal calculi or prostatic hypertrophy • multisystem diseases with potential kidney involvement, for example, systemic lupus erythematosus • gout • family
only if: multisystem diseases with potential kidney involvement or incidental proteinuria

[C15] WHY (guideline rationale): [NICE NG203 rationale, p.28] New evidence found a UK validation of the 4-variable Kidney Failure Risk Equation for adults, which can be used as one of the referral criteria (5-year risk of needing renal replacement therapy greater than 5%). The results of both the validation study and cost-effectiveness modelling undertaken for the guideline showed using this equation and threshold as a referral criteria (rather than an eGFR threshold) was likely to be both more sensitive and more specific than the criteria in the 2014 NICE guideline, meaning people who will progress to needing renal replacement therapy are identified earlier, and there are fewer unnecessary referrals to secondary care. The benefits of this approach ove

[C16] WHY (guideline rationale): [NICE NG203 rationale, p.29] If the 4-variable Kidney Failure Risk Equation can be built into laboratory computer systems, as part of how eGFR and ACR results are returned to GPs, there should be no difficulty in implementing the recommendations. Because the calculation requires both an eGFR and ACR value, it can only be produced if the GP requests both those measurements. These recommendations are intended to provide additional information to supplement eGFR and ACR values, rather than changing how often these values are requested by GPs. There may be particular difficulties for laboratories that store eGFR and ACR values on separate systems that cannot automatically communicate. In this situation, calculations may hav

[C17] WHY (guideline rationale): [NICE NG203 rationale, p.20] Most of the evidence showed that with eGFR decline, the risk of kidney disease progression and mortality increases, and this risk increases with the rate of eGFR decline. The committee agreed this is observed in clinical practice and any person presenting with an increase in eGFR decline would be monitored more frequently. The committee reviewed the recommendations and agreed that they are consistent with the evidence and clinical practice. They agreed to clarify monitoring by stating that repeat assessment is to be agreed with each person with or at risk of CKD. The committee agreed that the frequency of monitoring they recommended was a minimum level and that more frequent monitoring would

[C18] WHY (guideline rationale): [NICE NG203 rationale, p.10] For children and young people with CKD, there was no evidence for the accuracy of measuring albumin:creatinine ratio (ACR) compared with protein:creatinine ratio (PCR) to quantify proteinuria. The committee discussed the recommendations for adults and agreed that, overall, these fit well with current practice and can be recommended for children and young people as well. The committee discussed the eGFR threshold recommended for quantifying urinary albumin or urinary protein loss in adults without diabetes. They agreed that this threshold is not appropriate for children and young people because any reduction in GFR in this population would prompt measuring proteinuria. Therefore, for children

[C19] OTHER RETRIEVED GUIDELINE TEXT (not checked against this patient; use only as background): [NICE NG203 1.1.5, p.8] Clinical laboratories should report eGFR either as a whole number if it is 90 ml/ min/1.73 m² or less, or as 'greater than 90 ml/min/1.73 m²'.

[C20] OTHER RETRIEVED GUIDELINE TEXT (not checked against this patient; use only as background): [NICE NG203 1.1.8, p.8] Confirm an eGFR result of less than 60 ml/min/1.73 m² in an adult not previously tested by repeating the test within 2 weeks. Allow for biological and analytical variability of serum creatinine (±5%) when interpreting changes in eGFR.

REFERENCE:
Repeat the test within 2 weeks to confirm it, allowing for about ±5% biological and analytical variability of serum creatinine.

ANSWER:
[NICE NG203 1.1.8] recommends repeating the eGFR test within 2 weeks to confirm a result below 60 ml/min/1.73 m² in an adult who has never been tested before. If the patient has not been previously tested, this recommendation applies. If the patient has already been tested, the recommendation to repeat the test does not apply, and other monitoring strategies should be considered as outlined in [NICE NG203 1.3.2] and [NICE NG203 1.3.4].
