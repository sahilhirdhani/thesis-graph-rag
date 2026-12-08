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

### R051
QUESTION:
According to NICE NG203, should age, ethnicity or obesity on their own be used as reasons to test someone for CKD?

CONTEXT (25 items):
[C1] APPLIES TO THIS CASE: [NICE NG203 1.3.4] grade [2008, amended 2014], p.21: monitor: creatinine-based eGFR (obtain a minimum of 3 GFR estimations over a period of not less than 90 days to identify rate of CKD progression)
met: applies to everyone with CKD
text: Take the following steps to identify the rate of progression of CKD: • Obtain a minimum of 3 GFR estimations over a period of not less than 90 days. • In adults with a new finding of reduced GFR, repeat the GFR within 2 weeks to exclude causes of acute deterioration of GFR. For example, acute kidney injury or starting renin–angiotensin system antagonist therapy.

[C2] APPLIES TO THIS CASE: [NICE NG203 1.3.2] grade [2021], p.18: monitor: creatinine-based eGFR (use table 2 minimum frequency, tailored by underlying cause, rate of eGFR decline or ACR rise, comorbidities, treatment changes, intercurrent illness, or conservative management)
met: applies to everyone with CKD
text: Use table 2 to guide the minimum frequency of eGFRcreatinine monitoring, but tailor it according to: • the underlying cause of CKD • the rate of decline in eGFR or increase in ACR (but be aware that CKD progression is often non-linear) • other risk factors, including heart failure, diabetes and hypertension • changes to their treatment (such as renin–angiotensin–aldosterone system [RAAS] antagonists, NSAIDs and diuretics) • intercurrent illness (for example acute kidney injury) • whether they ha

[C3] APPLIES TO THIS CASE: [NICE NG203 1.1.12] grade [2021], p.9: test with: a urine ACR test (use urine ACR rather than PCR for initial detection of proteinuria)
met: applies to everyone with CKD
text: For the initial detection of proteinuria in adults, children and young people: • use urine ACR rather than protein:creatinine ratio (PCR) because of the greater sensitivity for low levels of proteinuria • check an ACR between 3 mg/mmol and 70 mg/mmol in a subsequent early morning sample to confirm the result. A repeat sample is not needed if the initial ACR is 70 mg/mmol or more.

[C4] APPLIES TO THIS CASE: [NICE NG203 1.3.6] grade [2008, amended 2014], p.21: monitor: creatinine-based eGFR (extrapolate current rate of GFR decline when assessing progression and planning interventions, particularly if lifetime KRT may be needed)
met: applies to everyone with CKD
text: When assessing CKD progression, extrapolate the current rate of decline of GFR and take this into account when planning intervention strategies, particularly if it suggests that the person might need renal replacement therapy in their lifetime.

[C5] APPLIES TO THIS CASE: [NICE NG203 1.2.5] grade [2008, amended 2014], p.17: test with: a kidney ultrasound (also: symptoms of obstruction, family history of PKD and age >20, or biopsy planned)
met: age_group = adult ✓
text: Offer a renal ultrasound scan to all adults with CKD who: • have accelerated progression of CKD (see recommendation 1.3.3) • have visible or persistent invisible haematuria • have symptoms of urinary tract obstruction • have a family history of polycystic kidney disease and are older than 20 • have a GFR of less than 30 ml/min/1.73 m² (GFR category G4 or G5) • are considered by a nephrologist to need a renal biopsy.

[C6] WOULD APPLY DEPENDING ON UNKNOWN FACTS: [NICE NG203 1.1.21] grade [2021], p.13: test with: creatinine-based eGFR (offer testing for CKD)
met: age_group = adult ✓
text: Offer testing for CKD using eGFRcreatinine and ACR to adults with any of the following risk factors: • diabetes • hypertension • previous episode of acute kidney injury • cardiovascular disease (ischaemic heart disease, chronic heart failure, peripheral vascular disease or cerebral vascular disease) • structural renal tract disease, recurrent renal calculi or prostatic hypertrophy • multisystem diseases with potential kidney involvement, for example, systemic lupus erythematosus • gout • family
applies only if: hypertension = True (not known for this patient)

[C7] WOULD APPLY DEPENDING ON UNKNOWN FACTS: [NICE NG203 1.3.8] grade [2008], p.22: monitor: creatinine-based eGFR (monitor effects of NSAIDs on GFR, particularly with low baseline GFR or other progression risks; exercise caution with prolonged use)
met: age_group = adult ✓
text: In adults with CKD the chronic use of NSAIDs may be associated with progression and acute use is associated with a reversible decrease in GFR. Exercise caution when giving NSAIDs to people with CKD over prolonged periods of time. Monitor the effects on GFR, particularly in people with a low baseline GFR and/or in the presence of other risks for progression.
applies only if: on_nsaid = True (not known for this patient)

[C8] WOULD APPLY DEPENDING ON UNKNOWN FACTS: [NICE NG203 1.1.14] grade [2021], p.9: test with: a urine ACR test (measure proteinuria with urine ACR)
met: applies to everyone with CKD
text: Measure proteinuria with urine ACR in the following groups: • adults, children and young people with diabetes (type 1 or type 2) • adults with an eGFR of less than 60 ml/min/1.73 m² • adults with an eGFR of 60 ml/min/1.73 m² or more if there is a strong suspicion of CKD • children and young people without diabetes and with creatinine above the upper limit of the age-appropriate reference range. When ACR is 70 mg/mmol or more, PCR can be used as an alternative to ACR.
applies only if: has_diabetes = True (not known for this patient)

[C9] WOULD APPLY DEPENDING ON UNKNOWN FACTS: [NICE NG203 1.1.3] grade [2008], p.8: test with: creatinine-based eGFR (interpret eGFRcreatinine with caution: reduced muscle mass overestimates, increased muscle mass underestimates GFR)
met: age_group = adult ✓
text: Interpret eGFRcreatinine with caution in adults with extremes of muscle mass, for example, in bodybuilders, people who have had an amputation or people with muscle wasting disorders. (Reduced muscle mass will lead to overestimation and increased muscle mass to underestimation of the GFR.)
applies only if: muscle_mass_extreme = True (not known for this patient)

[C10] WOULD APPLY DEPENDING ON UNKNOWN FACTS: [NICE NG203 1.1.20] grade [2021], p.13: monitor: creatinine-based eGFR (monitor GFR at least annually (long-term chronic use of NSAIDs))
met: applies to everyone with CKD
text: Monitor GFR at least annually in adults, children and young people who are taking medicines that can adversely affect kidney function, such as calcineurin inhibitors (for example, ciclosporin or tacrolimus), lithium or non-steroidal anti-inflammatory drugs (long-term chronic use of NSAIDs).
applies only if: on_nsaid = True (not known for this patient)

[C11] DOES NOT APPLY TO THIS PATIENT (a stated fact rules it out): [NICE NG203 1.1.23] p.14: test with: a urine ACR test (consider testing for CKD)
does not apply because: requires age_group = child, but the patient has age not stated
text: Consider testing for CKD using eGFRcreatinine and ACR in children and young people with any of the following risk factors: • low birth weight (2,500 g or lower) • diabetes • hypertension • cardiac disease • structural renal tract disease or recurrent renal calculi • multisystem diseases with potential kidney involvement, for example, systemic lupus erythematosus • family history of end-stage renal

[C12] DOES NOT APPLY TO THIS PATIENT (a stated fact rules it out): [NICE NG203 1.1.23] p.14: test with: creatinine-based eGFR (consider testing for CKD)
does not apply because: requires age_group = child, but the patient has age not stated
text: Consider testing for CKD using eGFRcreatinine and ACR in children and young people with any of the following risk factors: • low birth weight (2,500 g or lower) • diabetes • hypertension • cardiac disease • structural renal tract disease or recurrent renal calculi • multisystem diseases with potential kidney involvement, for example, systemic lupus erythematosus • family history of end-stage renal

[C13] DOES NOT APPLY TO THIS PATIENT (a stated fact rules it out): [NICE NG203 1.1.22] p.14: test with: a urine ACR test (offer testing for CKD (also applies to solitary functioning kidney))
does not apply because: requires age_group = child, but the patient has age not stated
text: Offer testing for CKD using eGFRcreatinine and ACR to children and young people with any of the following risk factors: • previous episode of acute kidney injury • solitary functioning kidney.

[C14] DOES NOT APPLY TO THIS PATIENT (a stated fact rules it out): [NICE NG203 1.1.22] p.14: test with: creatinine-based eGFR (offer testing for CKD (also applies to solitary functioning kidney))
does not apply because: requires age_group = child, but the patient has age not stated
text: Offer testing for CKD using eGFRcreatinine and ACR to children and young people with any of the following risk factors: • previous episode of acute kidney injury • solitary functioning kidney.

[C15] APPLIES ONLY IF (a condition that cannot be checked from the facts): [NICE NG203 1.1.24] grade [2021], p.14: avoid / do not use: a urine ACR test (do not use age, gender, ethnicity, or obesity (without metabolic syndrome, diabetes, or hypertension) as risk factors indicating testing for CKD)
met: applies to everyone with CKD
text: Do not use any of the following as risk factors indicating testing for CKD in adults, children and young people: • age • gender • ethnicity • obesity in the absence of metabolic syndrome, diabetes or hypertension.
only if: the only reason for testing is age, gender, ethnicity or obesity alone

[C16] APPLIES ONLY IF (a condition that cannot be checked from the facts): [NICE NG203 1.1.21] grade [2021], p.13: test with: a urine ACR test (offer testing for CKD in adults with multisystem diseases with potential kidney involvement (e.g. SLE) or incidental proteinuria)
met: age_group = adult ✓
text: Offer testing for CKD using eGFRcreatinine and ACR to adults with any of the following risk factors: • diabetes • hypertension • previous episode of acute kidney injury • cardiovascular disease (ischaemic heart disease, chronic heart failure, peripheral vascular disease or cerebral vascular disease) • structural renal tract disease, recurrent renal calculi or prostatic hypertrophy • multisystem diseases with potential kidney involvement, for example, systemic lupus erythematosus • gout • family
only if: multisystem diseases with potential kidney involvement or incidental proteinuria

[C17] APPLIES ONLY IF (a condition that cannot be checked from the facts): [NICE NG203 1.3.4] grade [2008, amended 2014], p.21: test with: creatinine-based eGFR (repeat GFR within 2 weeks in adults with a new finding of reduced GFR to exclude acute deterioration (e.g. AKI or starting RAS antagonist))
met: age_group = adult ✓
text: Take the following steps to identify the rate of progression of CKD: • Obtain a minimum of 3 GFR estimations over a period of not less than 90 days. • In adults with a new finding of reduced GFR, repeat the GFR within 2 weeks to exclude causes of acute deterioration of GFR. For example, acute kidney injury or starting renin–angiotensin system antagonist therapy.
only if: new finding of reduced GFR

[C18] APPLIES ONLY IF (a condition that cannot be checked from the facts): [NICE NG203 1.1.15] grade [2021], p.11: test with: creatinine-based eGFR (offer testing if unexplained proteinuria is an incidental finding on a reagent strip)
met: applies to everyone with CKD
text: If unexplained proteinuria is an incidental finding on a reagent strip, offer testing for CKD using eGFRcreatinine and ACR.
only if: unexplained proteinuria is an incidental finding on a reagent strip

[C19] ASSUMPTIONS: age_group = adult (assumed: not stated; some guidance differs for children — say so if it applies)

[C20] WHY (guideline rationale): [NICE NG203 rationale, p.28] Black people were underrepresented in the study and, although there was a sizeable proportion of people of Asian family origin, the location of the study suggests that people of east Asian family origin were likely to be under-represented. Therefore, the committee agreed to make a recommendation for research for validation of the risk equation. The committee agreed that it is important to discuss with a person with CKD what risk means. They added additional recommendations on providing information about risk, using jargon-free language, allowing enough time for discussions and documenting any decisions made. Full details of the evidence and the committee's discussion are in evidence review F

[C21] WHY (guideline rationale): [NICE NG203 rationale, p.15] For children and young people, the evidence showed that acute kidney injury and solitary functioning kidney were clinically significant risk factors for developing CKD. The committee highlighted that solitary functioning kidney was not due to kidney donation but to nephrectomy secondary to congenital anomalies of the kidney and urinary tract or to a lack of a kidney at birth or a non-functioning kidney. The committee highlighted that there were other important risk factors for developing CKD in children and young people, but that no evidence was found for these. Based on their clinical knowledge and experience, they added 'gout' as a risk factor for adults and 'low birth weight' as a risk fa

[C22] WHY (guideline rationale): [NICE NG203 rationale, p.28] New evidence found a UK validation of the 4-variable Kidney Failure Risk Equation for adults, which can be used as one of the referral criteria (5-year risk of needing renal replacement therapy greater than 5%). The results of both the validation study and cost-effectiveness modelling undertaken for the guideline showed using this equation and threshold as a referral criteria (rather than an eGFR threshold) was likely to be both more sensitive and more specific than the criteria in the 2014 NICE guideline, meaning people who will progress to needing renal replacement therapy are identified earlier, and there are fewer unnecessary referrals to secondary care. The benefits of this approach ove

[C23] WHY (guideline rationale): [NICE NG203 rationale, p.10] For children and young people with CKD, there was no evidence for the accuracy of measuring albumin:creatinine ratio (ACR) compared with protein:creatinine ratio (PCR) to quantify proteinuria. The committee discussed the recommendations for adults and agreed that, overall, these fit well with current practice and can be recommended for children and young people as well. The committee discussed the eGFR threshold recommended for quantifying urinary albumin or urinary protein loss in adults without diabetes. They agreed that this threshold is not appropriate for children and young people because any reduction in GFR in this population would prompt measuring proteinuria. Therefore, for children

[C24] OTHER RETRIEVED GUIDELINE TEXT (not checked against this patient; use only as background): [NICE NG203 1.1.24, p.14] Do not use any of the following as risk factors indicating testing for CKD in adults, children and young people: • age • gender • ethnicity • obesity in the absence of metabolic syndrome, diabetes or hypertension.

[C25] OTHER RETRIEVED GUIDELINE TEXT (not checked against this patient; use only as background): [NICE NG203 1.2.2, p.16] Do not determine management of CKD solely by age.

REFERENCE:
No. Age, gender, ethnicity, and obesity without metabolic syndrome, diabetes or hypertension should not be used as risk factors indicating testing for CKD.

ANSWER:
[NICE NG203 1.1.24] does not recommend using age, ethnicity, or obesity alone as reasons to test for CKD. However, if the patient has multisystem diseases with potential kidney involvement or incidental proteinuria, [NICE NG203 1.1.21] recommends testing. If the patient has hypertension, [NICE NG203 1.1.21] also recommends testing, but this is not the sole reason. Age, ethnicity, or obesity alone do not justify testing for CKD according to the guidelines.

---

### R052
QUESTION:
According to UKKA 2023, what should people taking an SGLT2 inhibitor be told about Fournier's gangrene?

CONTEXT (6 items):
[C1] WOULD APPLY DEPENDING ON UNKNOWN FACTS: [UKKA 2023 implementation.diabetic_ketoacidosis.5] grade 1C, p.4: advise on: sick-day guidance (advise on signs and symptoms of DKA and instruct to temporarily withhold SGLT-2i and seek immediate medical advice if symptoms develop)
met: applies to everyone with CKD
text: When initiating SGLT-2 inhibitors, we suggest that individuals should be advised on the signs and symptoms of DKA and be instructed to temporarily withhold SGLT-2 inhibitors and to seek immediate medical advice if symptoms develop
applies only if: starting_sglt2i = True (not known for this patient)

[C2] WOULD APPLY DEPENDING ON UNKNOWN FACTS: [UKKA 2023 implementation.diabetic_ketoacidosis.6] grade 1C, p.4: advise on: sick-day guidance (offer advice on sick day guidance when initiating SGLT2i)
met: applies to everyone with CKD
text: We recommend always offering advice on sick day guidance when initiating SGLT-2 inhibitors and reminding them of this at every medication review
applies only if: starting_sglt2i = True (not known for this patient)

[C3] APPLIES ONLY IF (a condition that cannot be checked from the facts): [UKKA 2023 implementation.diabetic_ketoacidosis.6] grade 1C, p.4: advise on: sick-day guidance (remind of sick day guidance at every medication review)
met: on_sglt2i = True ✓
text: We recommend always offering advice on sick day guidance when initiating SGLT-2 inhibitors and reminding them of this at every medication review
only if: at medication review

[C4] WHY (guideline rationale): [UKKA 2023 rationale, p.13] The evidence from the studies reviewed indicates that diabetic ketoacidosis (DKA) is a recognised complication in people treated with SGLT-2 inhibitors and that it is more commonly found in conjunction with dehydration or infection [1–4]. DKA is also likely to occur more frequently in people who are insulin deficient which would include people with type 1 DM, people with type 2 DM with a relative insulin deficient phenotype, and situations where people on insulin have their insulin dose reduced substantially [41]. These Recommendations will allow clinicians to use SGLT-2 inhibitors in those who are likely to benefit from this treatment and yet also minimise the risk of the complication of DK

[C5] OTHER RETRIEVED GUIDELINE TEXT (not checked against this patient; use only as background): [UKKA 2023 implementation.mycotic_genital_infections_and_fournier_s_gangrene.5, p.5] We suggest that SGLT-2 inhibitor therapy can be continued during the treatment of mycotic genital infections

[C6] OTHER RETRIEVED GUIDELINE TEXT (not checked against this patient; use only as background): [UKKA 2023 implementation.mycotic_genital_infections_and_fournier_s_gangrene.1, p.5] We recommend that all people are counselled on the risks of mycotic genital infections prior to initiation of SGLT-2 inhibitors

REFERENCE:
Following the MHRA warning, counsel everyone on the symptoms of Fournier's gangrene, and advise them to stop the SGLT2 inhibitor and seek urgent help if such symptoms develop.

ANSWER:
The evidence provided does not contain specific recommendations regarding Fournier's gangrene for patients taking SGLT2 inhibitors. The guidelines focus on diabetic ketoacidosis and sick-day guidance, but do not address Fournier's gangrene directly. Therefore, there is insufficient evidence to provide specific advice on Fournier's gangrene for this patient.

---

### R053
QUESTION:
A 45-year-old with CKD has haemoglobin 105 g/L and an eGFR of 70 ml/min/1.73 m². Should anaemia of CKD be assumed, and should erythropoietin levels be measured, according to NICE NG203?

CONTEXT (9 items):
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

[C4] WOULD APPLY DEPENDING ON UNKNOWN FACTS: [NICE NG203 1.9.11] grade [2021], p.48: monitor: haemoglobin monitoring (close monitoring to ensure lowest approved dose of ESA is used for adequate symptom control)
met: applies to everyone with CKD
text: Do not routinely correct Hb to normal levels with ESAs in adults, children and young people with anaemia of CKD. • Typically maintain the aspirational Hb range between 100 and 120 g/litre for adults, young people and children aged 2 years and over, and between 95 and 115 g/litre for children under 2 years, reflecting the lower normal range in that age group. • To keep the Hb level within the aspirational range, do not wait until Hb levels are outside the aspirational range before adjusting treat
applies only if: anaemia = True (not known for this patient)

[C5] WHY (guideline rationale): [NICE NG203 rationale, p.49] In the 2015 guideline, an aspirational Hb range between 100 and 120 g/litre was recommended for adults, young people and children aged 2 years and over. For children under 2 years, the Hb range was between 95 and 115 g/litre. These were based on evidence for adults. In 2020, the committee reviewed the evidence specifically for children and young people. The only evidence for this population came from a single small low-quality study, comparing the effects of a high and low Hb target on left ventricular mass index. No difference in effect was found. Given the lack of evidence, the committee agreed that the recommendations made in 2015 should not be changed. The 2015 guideline recommended usin

[C6] WHY (guideline rationale): [NICE NG203 rationale, p.49] Full details of the evidence and the committee's discussion are in evidence review J: aspirational haemoglobin target range for children and young people with CKD.

[C7] WHY (guideline rationale): [NICE NG203 rationale, p.63] There was a significant amount of evidence (of varying quality) for adults with stage 5 CKD who are having dialysis. However, evidence was limited for adults not on dialysis, and for children and young people. The committee agreed to extrapolate from the evidence for adults with stage 5 CKD on dialysis, so they could make recommendations for the other groups. People's preferences need to be taken into account when offering phosphate binders, because this could have an impact on adherence. The differences in phosphate binder formulations (for example, chewable and non-chewable) and the effect this has on how they are taken (before, with or after food) mean that people will often prefer one ph

[C8] OTHER RETRIEVED GUIDELINE TEXT (not checked against this patient; use only as background): [NICE NG203 1.7.2, p.39] In adults, children and young people with anaemia (see recommendation 1.7.3): • If eGFR is above 60 ml/min/1.73 m², investigate other causes of anaemia as it is unlikely to be caused by CKD. • If eGFR is between 30 and 60 ml/min/1.73 m²: － investigate other causes of anaemia, but － use clinical judgement to decide how extensive this investigation should be, because the anaemia may be caused by CKD

[C9] OTHER RETRIEVED GUIDELINE TEXT (not checked against this patient; use only as background): [NICE NG203 1.7.1, p.39] Consider investigating and managing anaemia in adults, children and young people with CKD if: • their haemoglobin (Hb) level falls to 110 g/litre or less (or 105 g/litre or less if younger than 2 years) or • they develop symptoms attributable to anaemia (such as tiredness, shortness of breath, lethargy and palpitations).

REFERENCE:
No. With eGFR above 60 the anaemia is unlikely to be caused by CKD, so investigate other causes. Do not routinely measure erythropoietin levels for diagnosing or managing anaemia of CKD.

ANSWER:
[NICE NG203 1.7.4] does not recommend measuring iron status tests with transferrin saturation or serum ferritin alone, but [NICE NG203 1.7.3] suggests using these tests if the patient is on haemodialysis. Since the patient's dialysis modality is unknown, if the patient is on haemodialysis, then iron status tests should be considered. If not, routine monitoring of iron stores using serum ferritin is recommended. [NICE NG203 1.9.11] does not apply to this patient as the anaemia status is unknown. The haemoglobin level of 105 g/L is below the threshold for anaemia, but the patient's age is not specified, so the recommendation does not apply. The guideline assumes that the patient's anaemia is due to CKD, but the exact cause is unknown, so the recommendation for haemoglobin monitoring does not apply.

---

### R054
QUESTION:
Does KDIGO 2024 support PCSK-9 inhibitors in people with CKD?

CONTEXT (12 items):
[C1] WOULD APPLY DEPENDING ON UNKNOWN FACTS: [KDIGO 2024 R3.15.1.2] grade 1B, p.47: start / offer: a statin
met: age_group = adult ✓
text: In adults aged ≥50 years with CKD and eGFR ≥60 ml/min per 1.73 m² (GFR categories G1–G2), we recommend treatment with a statin (1B).
applies only if: age ≥ 50.0 years AND eGFR ≥ 60.0 mL/min/1.73m² AND ckd_g_category in ['G1', 'G2'] (not known for this patient)

[C2] WOULD APPLY DEPENDING ON UNKNOWN FACTS: [KDIGO 2024 R3.15.1.3] grade 2A, p.47: start / offer: a statin
met: age_group = adult ✓; dialysis = False ✓; kidney_transplant = False ✓
text: In adults aged 18–49 years with CKD but not treated with chronic dialysis or kidney transplantation, we suggest statin treatment in people with one or more of the following (2A): • known coronary disease (myocardial infarction or coronary revascularization), • diabetes mellitus, • prior ischemic stroke, or • estimated 10-year incidence of coronary death or nonfatal myocardial infarction >10%.
applies only if: age between 18.0–49.0 years AND ischemic_cvd = True (not known for this patient)

[C3] WOULD APPLY DEPENDING ON UNKNOWN FACTS: [KDIGO 2024 PP3.15.1.3] grade n/a, p.47: start / offer: a statin (lower (<10%) estimated 10-year incidence of coronary death or nonfatal MI may be appropriate threshold)
met: age_group = adult ✓
text: In adults with CKD aged 18–49, a lower (i.e., <10%) estimated 10-year incidence of coronary death or nonfatal myocardial infarction may also be appropriate thresholds for initiation of statin-based therapy.
applies only if: age between 18.0–49.0 years AND cv_risk_10yr < 10.0 % (not known for this patient)

[C4] WOULD APPLY DEPENDING ON UNKNOWN FACTS: [KDIGO 2024 R3.15.1.1] grade 1A, p.47: start / offer: a statin (statin or statin/ezetimibe combination)
met: dialysis = False ✓; kidney_transplant = False ✓
text: In adults aged ≥50 years with eGFR <60 ml/min per 1.73 m² but not treated with chronic dialysis or kidney transplantation (GFR categories G3a–G5), we recommend treatment with a statin or statin/ezetimibe combination (1A).
applies only if: age ≥ 50.0 years AND eGFR < 60.0 mL/min/1.73m² (not known for this patient)

[C5] APPLIES ONLY IF (a condition that cannot be checked from the facts): [KDIGO 2024 PP3.15.1.2] grade n/a, p.47: start / offer: a statin (choose statin-based regimens to maximize absolute reduction in LDL cholesterol)
met: applies to everyone with CKD
text: In people with CKD, choose statin-based regimens to maximize the absolute reduction in lowdensity lipoprotein (LDL) cholesterol to achieve the largest treatment benefits.
only if: lipid-lowering therapy is indicated (choice of regimen: statin-based)

[C6] ASSUMPTIONS: dialysis = False (assumed: exclusion in KDIGO 2024 R3.15.1.3 (2A), p.47 not mentioned); kidney_transplant = False (assumed: exclusion in KDIGO 2024 R3.15.1.3 (2A), p.47 not mentioned)

[C7] WHY (guideline rationale): [KDIGO 2024 rationale, p.118] Data suggest the underuse of proven effective treatment in people with CKD presenting with acute coronary syndrome.663 Prevention of ASCVD should consider pharmaceutical, dietary, and lifestyle intervention, which target traditional cardiovascular risk factors (e.g., BP and dyslipidemias), as well as CKD-MBD, which accelerates vascular calcification resulting in both vascular intima (resulting in increased amounts of calcium in atherosclerotic plaques664) and vascular media calcification (leading to increased vascular stiffness).604 recommendations on when to initiate such therapies set out in the KDIGO Clinical Practice Guideline for Lipid Management in Chronic Kidney Disease.19 The Work Gr

[C8] WHY (guideline rationale): [KDIGO 2024 rationale, p.120] The Work Group deems it appropriate to consider lower thresholds for the initiation of statin-based therapy in adults with CKD than suggested in the KDIGO 2013 reduction in LDL cholesterol trend 0.76 (0.73−0.79) eGFR ≥60 m /min per 1.73 m² eGFR 45 to <60 m /min per 1.73 m² eGFR 30 to <45 m /min per 1.73 m² eGFR <30 m /min per 1.73 m² not on dialysis 0.75 (0.73−0.78) Number of events (% per annum) intensive regimen intensive regimen eGFR ≥60 m min per 1.73 m² eGFR 45 to <60 m /min per 1.73 m² eGFR 30 to <45 m /min per 1.73 m² eGFR <30 m /min per 1.73 m² not on dialysis eGFR ≥60 m /min per 1.73 m² eGFR 45 to <60 m /min per 1.73 m² eGF 30 to <45 m /min per 1.73 m² eGFR <30 m min per 1.73 m² not

[C9] WHY (guideline rationale): [KDIGO 2024 rationale, p.118] specific interventions to modify risk Prevalence and diagnosis. People with CKD are at increased risk of CVD,654,655 a key feature of which is structural heart disease, heart failure, and sudden death.656–658 Increased risk of atherosclerotic disease also accompanies CKD.654 These risks increase progressively as eGFR declines (Figure 3612).4 Risk of death from CVD exceeds the risk of progression to kidney failure for the majority of people with CKD. The diagnosis of cardiac disease can be more complex and challenging in CKD, with many standard tests needing careful ACR (mg/g) eGFRcr eGFRcr Cardiovascular mortality: 76 cohorts Figure 36 | Risk of all-cause and cardiovascular mortality by esti

[C10] WHY (guideline rationale): [KDIGO 2024 rationale, p.118] In addition, a strain pattern may mask diagnostic ST depression, and acute coronary syndrome is less likely to present with classical ischemic symptoms and electrocardiographic changes than in the general population, instead often manifesting as heart failure symptoms or syncope.659,660 In people with GFR <60 ml/min per 1.73 m² (GFR categories G3a–G5), KDIGO has previously recommended that serum concentrations of troponin be interpreted with caution with respect to diagnosis of acute coronary syndrome.1 More sensitive troponin assays maintain high diagnostic accuracy in people with CKD, but higher assay-specific optimal cutoff levels may be considered.661 Regardless of assay, careful attenti

[C11] OTHER RETRIEVED GUIDELINE TEXT (not checked against this patient; use only as background): [KDIGO 2024 PP3.15.1.4, p.47] Consider prescribing proprotein convertase subtilisin/kexin type 9 (PCSK-9) inhibitors to people with CKD who have an indication for their use. Dietary approaches.

[C12] OTHER RETRIEVED GUIDELINE TEXT (not checked against this patient; use only as background): [KDIGO 2024 PP3.6.7, p.44] Continue ACEi or ARB in people with CKD even when the eGFR falls below 30 ml/min per 1.73 m².

REFERENCE:
Yes: consider prescribing PCSK-9 inhibitors to people with CKD who have an indication for their use (practice point).

ANSWER:
The evidence provided does not directly address the use of PCSK-9 inhibitors in people with CKD. The guideline text suggests considering PCSK-9 inhibitors for people with CKD who have an indication for their use, but it does not specify the exact conditions or provide a recommendation based on the patient's specific eGFR or other CKD stage. Therefore, the guideline does not support a specific recommendation for PCSK-9 inhibitors in this patient without additional information.

---

### R055
QUESTION:
An adult with CKD G4 (eGFR 22) had vitamin D deficiency, which has now been corrected, but symptoms of CKD–mineral and bone disorder persist. According to NICE NG203, what should be offered and what monitoring is needed?
Clarifying question: Has the patient had an episode of acute kidney injury; does the patient have diabetes, and if so which type; and what is the patient's urine albumin-to-creatinine ratio (ACR)?
Clinician's answer: I don't know; no further information is available.

CONTEXT (17 items):
[C1] APPLIES TO THIS CASE: [NICE NG203 1.12.2] grade [2008], p.65: test with: bone-mineral tests (calcium, phosphate, PTH, vitamin D) (Measure serum calcium, phosphate and parathyroid hormone concentrations; determine subsequent frequency by measured values and clinical circumstances)
met: age_group = adult ✓; eGFR < 30.0 mL/min/1.73m² ✓; ckd_g_category in ['G4', 'G5'] ✓
text: Measure serum calcium, phosphate and parathyroid hormone concentrations in adults with a GFR of less than 30 ml/min/1.73 m² (GFR category G4 or G5). Determine the subsequent frequency of testing by the measured values and the clinical circumstances. If doubt exists, seek specialist opinion.

[C2] APPLIES TO THIS CASE: [NICE NG203 1.12.4] grade [2014], p.66: avoid / do not use: vitamin D supplements (do not routinely offer vitamin D supplementation to manage or prevent CKD-mineral and bone disorders)
met: applies to everyone with CKD
text: Do not routinely offer vitamin D supplementation to manage or prevent CKD–mineral and bone disorders.

[C3] APPLIES TO THIS CASE: [NICE NG203 1.11.18] grade [2021], p.62: monitor: bone-mineral tests (calcium, phosphate, PTH, vitamin D) (assess serum phosphate control at every routine clinical review taking into account diet, adherence, vitamin D, PTH, ALP, serum calcium, medications, or dialysis)
met: applies to everyone with CKD
text: At every routine clinical review, assess the person's serum phosphate control, taking into account: • diet • whether they are taking the phosphate binders as prescribed • other relevant factors, such as vitamin D levels, serum parathyroid hormone levels, alkaline phosphatase, serum calcium, medications that might affect serum phosphate, or dialysis.

[C4] WOULD APPLY DEPENDING ON UNKNOWN FACTS: [NICE NG203 1.6.8] grade [2021], p.33: monitor: monitoring eGFR and ACR (per 1.3.1/1.3.2; consider discussing with a nephrologist if eGFR declines or ACR increases)
met: age_group = adult ✓
text: For adults with CKD but without diabetes: • refer for nephrology assessment and offer an ARB or an ACE inhibitor (titrated to the highest licensed dose that they can tolerate), if ACR is 70 mg/ mmol or more • monitor in line with recommendations 1.3.1 and 1.3.2 if ACR is above 30 but below 70 mg/mmol; consider discussing with a nephrologist if eGFR declines or ACR increases.
applies only if: diabetes_type = none AND uACR > 30.0 mg/mmol AND uACR < 70.0 mg/mmol (not known for this patient)

[C5] DOES NOT APPLY TO THIS PATIENT (a stated fact rules it out): [NICE NG203 1.12.1] p.65: avoid / do not use: bone-mineral tests (calcium, phosphate, PTH, vitamin D) (do not routinely measure calcium, phosphate, parathyroid hormone and vitamin D levels)
does not apply because: requires eGFR ≥ 30.0 mL/min/1.73m², but the patient has eGFR = 22 mL/min/1.73m²; requires ckd_g_category in ['G1', 'G2', 'G3a', 'G3b'], but the patient has eGFR = 22 mL/min/1.73m²
text: Do not routinely measure calcium, phosphate, parathyroid hormone and vitamin D levels in adults with a GFR of 30 ml/min/1.73 m² or more (GFR category G1, G2 or G3).

[C6] DOES NOT APPLY TO THIS PATIENT (a stated fact rules it out): [NICE NG203 1.6.6] p.32: monitor: monitoring eGFR and ACR (per 1.3.1/1.3.2; consider discussing with a nephrologist if eGFR declines or ACR increases)
does not apply because: requires age_group = child, but the patient has age not stated
text: For children and young people with CKD but without diabetes: • offer an ARB or an ACE inhibitor (titrated to the highest licensed dose that they can tolerate) if ACR is 70 mg/mol or more • monitor in line with recommendations 1.3.1 and 1.3.2 if ACR is above 30 mg/ mmol but below 70 mg/mmol; consider discussing with a nephrologist if eGFR declines or ACR increases.

[C7] DOES NOT APPLY TO THIS PATIENT (a stated fact rules it out): [NICE NG203 1.12.5] p.66: start / offer: vitamin D supplements (colecalciferol or ergocalciferol)
does not apply because: requires vitamin_d_deficiency = True, but the patient has vitamin_d_deficiency = no
text: Offer colecalciferol or ergocalciferol to treat vitamin D deficiency in people with CKD and vitamin D deficiency.

[C8] DOES NOT APPLY TO THIS PATIENT (a stated fact rules it out): [NICE NG203 1.1.25] p.15: monitor: monitoring eGFR and ACR (for at least 3 years after AKI (longer if AKI stage 3), even if eGFR has returned to baseline)
does not apply because: requires aki_history = True, but the patient has aki_history = no
text: Monitor adults, children and young people for the development or progression of CKD for at least 3 years after acute kidney injury (longer for people with acute kidney injury stage 3) even if eGFR has returned to baseline.

[C9] APPLIES ONLY IF (a condition that cannot be checked from the facts): [NICE NG203 1.12.6] grade [2014], p.66: start / offer: vitamin D supplements (alfacalcidol or calcitriol)
met: age_group = adult ✓; eGFR < 30.0 mL/min/1.73m² ✓; ckd_g_category in ['G4', 'G5'] ✓
text: If vitamin D deficiency has been corrected and symptoms of CKD–mineral and bone disorders persist, offer alfacalcidol (1-alpha-hydroxycholecalciferol) or calcitriol (1-25-dihydroxycholecalciferol) to people with a GFR of less than 30 ml/ min/1.73 m² (GFR category G4 or G5).
only if: vitamin D deficiency corrected; persistent symptoms of CKD-mineral and bone disorders

[C10] APPLIES ONLY IF (a condition that cannot be checked from the facts): [NICE NG203 1.11.10] grade [2021], p.60: test with: bone-mineral tests (calcium, phosphate, PTH, vitamin D) (Investigate possible causes of rising serum calcium other than the phosphate binder)
met: applies to everyone with CKD
text: If serum calcium increases towards, or above, the age-adjusted upper normal limit: • investigate possible causes other than the phosphate binder • consider reducing the dose of the calcium-based phosphate binder and adding sevelamer carbonate or switching to sevelamer carbonate alone.
only if: serum calcium increasing towards or above age-adjusted upper normal limit

[C11] APPLIES ONLY IF (a condition that cannot be checked from the facts): [NICE NG203 1.12.7] grade [2014], p.66: monitor: bone-mineral tests (calcium, phosphate, PTH, vitamin D) (serum calcium and phosphate concentrations)
met: age_group = adult ✓
text: Monitor serum calcium and phosphate concentrations in people receiving alfacalcidol or calcitriol supplements.
only if: receiving alfacalcidol or calcitriol supplements

[C12] EXCEPTION (when its conditions hold): avoid / do not use: vitamin D supplements (do not routinely offer vitamin D supplementation to manage or prevent CKD-mineral and bone disorders) [NICE NG203 1.12.4] overrides start / offer: vitamin D supplements (alfacalcidol or calcitriol) [NICE NG203 1.12.6]

[C13] ASSUMPTIONS: age_group = adult (assumed: not stated; some guidance differs for children — say so if it applies)

[C14] WHY (guideline rationale): [NICE NG203 rationale, p.63] There was a significant amount of evidence (of varying quality) for adults with stage 5 CKD who are having dialysis. However, evidence was limited for adults not on dialysis, and for children and young people. The committee agreed to extrapolate from the evidence for adults with stage 5 CKD on dialysis, so they could make recommendations for the other groups. People's preferences need to be taken into account when offering phosphate binders, because this could have an impact on adherence. The differences in phosphate binder formulations (for example, chewable and non-chewable) and the effect this has on how they are taken (before, with or after food) mean that people will often prefer one ph

[C15] WHY (guideline rationale): [NICE NG203 rationale, p.35] The interventions recommended are intended to improve a range of outcomes, including rates of progression to end-stage renal disease. There was evidence for adults, but not for children and young people. Paediatric experts on the committee agreed that the evidence for adults was also applicable to children and young people. Therefore, the committee did not make separate recommendations for different age groups. The evidence for adults covered people with proteinuria or albuminuria, and included people with diabetes. This allowed the committee to make separate recommendations for people with and without diabetes. In the committee's experience, many people with diabetes and CKD are frail, or a

[C16] OTHER RETRIEVED GUIDELINE TEXT (not checked against this patient; use only as background): [NICE NG203 1.12.6, p.66] If vitamin D deficiency has been corrected and symptoms of CKD–mineral and bone disorders persist, offer alfacalcidol (1-alpha-hydroxycholecalciferol) or calcitriol (1-25-dihydroxycholecalciferol) to people with a GFR of less than 30 ml/ min/1.73 m² (GFR category G4 or G5).

[C17] OTHER RETRIEVED GUIDELINE TEXT (not checked against this patient; use only as background): [NICE NG203 1.12.5, p.66] Offer colecalciferol or ergocalciferol to treat vitamin D deficiency in people with CKD and vitamin D deficiency.

REFERENCE:
Offer alfacalcidol or calcitriol (GFR below 30, deficiency corrected, symptoms persisting), and monitor serum calcium and phosphate while the person takes it.

ANSWER:
According to NICE NG203, bone-mineral tests (calcium, phosphate, PTH, vitamin D) should be tested in this adult with CKD G4 to assess serum calcium, phosphate, and parathyroid hormone concentrations, with subsequent frequency determined by measured values and clinical circumstances. Vitamin D supplements should not be routinely offered to manage or prevent CKD-mineral and bone disorders. If the patient's symptoms persist after vitamin D deficiency has been corrected, alfacalcidol or calcitriol may be considered, but this is contingent on the patient's symptoms persisting. Monitoring serum calcium and phosphate concentrations is recommended if the patient is receiving alfacalcidol or calcitriol supplements. If serum calcium increases towards or above the age-adjusted upper normal limit, possible causes other than the phosphate binder should be investigated, and the dose of the calcium-based phosphate binder may need to be adjusted.
