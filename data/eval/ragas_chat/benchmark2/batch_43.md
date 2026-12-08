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

### R211
QUESTION:
An adult with CKD G4 (eGFR 22) had vitamin D deficiency, which has now been corrected, but symptoms of CKD–mineral and bone disorder persist. According to NICE NG203, what should be offered and what monitoring is needed?

CONTEXT (0 items):
(no context)

REFERENCE:
Offer alfacalcidol or calcitriol (GFR below 30, deficiency corrected, symptoms persisting), and monitor serum calcium and phosphate while the person takes it.

ANSWER:
According to NICE NG203 (2023, Recommendation 11.1.10), adults with CKD G4 who have persistent symptoms of CKD–mineral and bone disorder despite correction of vitamin D deficiency should be referred to a nephrologist. The nephrologist should assess the need for phosphate binders and consider the use of calcitriol or calcimimetics if necessary. Regular monitoring of calcium, phosphorus, and parathyroid hormone levels is recommended to manage the condition.

---

### R212
QUESTION:
A haemodialysis patient with anaemia of CKD has not reached the aspirational Hb range despite 320 IU/kg per week of subcutaneous epoetin; intercurrent illness and blood loss have been excluded, and a haematological disorder is suspected. Per NICE NG203, how is this classified and what should be considered?

CONTEXT (6 items):
[C1] NICE NG203 1.10.4 | 1.10 Monitoring anaemia treatment
After other causes of anaemia, such as intercurrent illness or chronic blood loss have been excluded, regard people with anaemia of CKD as resistant to ESAs when: • an aspirational Hb range is not achieved despite treatment with 300 IU/kg/ week or more of subcutaneous epoetin or 450 IU/kg/week or more of intravenous epoetin or 1.5 micrograms/kg/week of darbepoetin or • there is a continued need for the administration of high doses of ESAs to maintain the aspirational Hb range.

[C2] NICE NG203 1.9.10 | 1.9 Assessing and optimising erythropoiesis in
When determining individual aspirational Hb ranges for people with anaemia of CKD, take into account: • their preferences • symptoms and comorbidities • the necessary treatment.

[C3] NICE NG203 1.9.12 | 1.9 Assessing and optimising erythropoiesis in
Consider accepting Hb levels below the agreed aspirational range if: • high doses of ESAs are needed to achieve the aspirational range or • the aspirational range is not achieved despite escalating ESA doses. High doses are more than 175 IU/kg per week for people having haemodialysis; more than 125 IU/kg per week for people having peritoneal dialysis; more than 100 IU/kg per week for people not having dialysis.

[C4] NICE NG203 1.9.11 | 1.9 Assessing and optimising erythropoiesis in
Do not routinely correct Hb to normal levels with ESAs in adults, children and young people with anaemia of CKD. • Typically maintain the aspirational Hb range between 100 and 120 g/litre for adults, young people and children aged 2 years and over, and between 95 and 115 g/litre for children under 2 years, reflecting the lower normal range in that age group. • To keep the Hb level within the aspirational range, do not wait until Hb levels are outside the aspirational range before adjusting treatment (for example, take action when Hb levels are within 5 g/litre of the range's limits). Follow the MHRA safety advice on recombinant human erythropoietins, particularly the advice to avoid Hb levels above 120 g/litre because of the increased risk of death and serious adverse cardiovascular events in people with CKD. People should have close monitoring to ensure that the lowest approved dose of ESA is used to provide adequate control of the anaemia symptoms.

[C5] NICE NG203 1.7.1 | 1.7 Diagnosing and assessing anaemia
Consider investigating and managing anaemia in adults, children and young people with CKD if: • their haemoglobin (Hb) level falls to 110 g/litre or less (or 105 g/litre or less if younger than 2 years) or • they develop symptoms attributable to anaemia (such as tiredness, shortness of breath, lethargy and palpitations).

[C6] NICE NG203 | 1.9 Assessing and optimising erythropoiesis in > Why the committee made the 2021 recommendation
In the 2015 guideline, an aspirational Hb range between 100 and 120 g/litre was recommended for adults, young people and children aged 2 years and over. For children under 2 years, the Hb range was between 95 and 115 g/litre. These were based on evidence for adults. In 2020, the committee reviewed the evidence specifically for children and young people. The only evidence for this population came from a single small low-quality study, comparing the effects of a high and low Hb target on left ventricular mass index. No difference in effect was found. Given the lack of evidence, the committee agreed that the recommendations made in 2015 should not be changed. The 2015 guideline recommended using the same target Hb range as adults for children and young people over 2 years, and a slightly lower level in children under 2. However, children and young people have different coagulation risks than adults, and are more prone to reductions in Hb from blood loss in haemodialysis circuits. In practice, higher Hb targets (up to 130 g/litre) are often used for children and young people. Because of the lack of evidence in this age group, the committee made a recommendation for research on optimal Hb levels for managing anaemia in children and young people to inform future guidance.

REFERENCE:
This is ESA resistance (aspirational Hb not achieved despite at least 300 IU/kg/week subcutaneous epoetin, after other causes are excluded). Consider referring to a haematology service, particularly because an underlying haematological disorder is suspected.

ANSWER:
Based on NICE NG203, the patient's anaemia is classified as resistant to ESAs since the aspirational Hb range has not been achieved despite 320 IU/kg per week of subcutaneous epoetin, which is above the threshold of 300 IU/kg per week. Given that a haematological disorder is suspected, further investigation and management should be considered, as per NICE NG203 1.7.1. The aspirational Hb range for adults is typically between 100 and 120 g/litre, and since the patient has not reached this range, the ESA dose may need to be adjusted or other causes of anaemia should be explored.

---

### R213
QUESTION:
According to UKKA 2023, what should people taking an SGLT2 inhibitor be told about Fournier's gangrene?

CONTEXT (6 items):
[C1] UKKA 2023 implementation.mycotic_genital_infections_and_fournier_s_gangrene.5 | implementation: Mycotic genital infections and fournier’s gangrene
We suggest that SGLT-2 inhibitor therapy can be continued during the treatment of mycotic genital infections

[C2] UKKA 2023 implementation.mycotic_genital_infections_and_fournier_s_gangrene.1 | implementation: Mycotic genital infections and fournier’s gangrene
We recommend that all people are counselled on the risks of mycotic genital infections prior to initiation of SGLT-2 inhibitors

[C3] UKKA 2023 | implementation: Mycotic genital infections and fournier’s gangrene > Rationale
Mycotic genital infections are recognised to occur more frequently in people treated with SGLT-2 inhibitors (on average risk is about 3-4-fold higher) and particularly in those individuals with DM [4, 48]. These infections are usually mild and easily treated. Good clinical care should include ensuring that individuals prescribed SGLT-2 inhibitors are aware of this complication, how to reduce the risk of it occurring and appropriate actions should they develop symptoms consistent with mycotic genital infections. In contrast to mycotic genital infections, Fournier’s gangrene is a rare condition that results from bacterial infection and it requires prompt and intensive medical and surgical management. This disorder is identified in people with DM and whilst the evidence to suggest that it may be increased in people treated with SGLT-2 inhibitors is limited to post-marketing surveillance [49], all people starting SGLT-2 inhibitors should be advised on the symptoms of Fournier’s gangrene and what to do if

[C4] UKKA 2023 implementation.mycotic_genital_infections_and_fournier_s_gangrene.4 | implementation: Mycotic genital infections and fournier’s gangrene
We suggest that for those individuals with a history of recurrent mycotic genital infections on SGLT-2 inhibition, consideration is given to offering prophylactic anti-fungal treatment, which should be reviewed after 6 months of therapy or earlier if clinically indicated

[C5] UKKA 2023 implementation.mycotic_genital_infections_and_fournier_s_gangrene.6 | implementation: Mycotic genital infections and fournier’s gangrene
We highlight the specific MHRA warning and suggest that all people are counselled on the symptoms of Fournier’s gangrene and advised to stop SGLT-2 inhibitors and to seek urgent help if they develop such symptoms

[C6] UKKA 2023 implementation.kidney_transplant_recipients.1 | implementation: Kidney transplant recipients
There is currently insufficient evidence on safety and efficacy to provide Recommendations for use of SGLT-2 inhibition in people with a functioning kidney transplant

REFERENCE:
Following the MHRA warning, counsel everyone on the symptoms of Fournier's gangrene, and advise them to stop the SGLT2 inhibitor and seek urgent help if such symptoms develop.

ANSWER:
According to UKKA 2023, people taking an SGLT2 inhibitor should be counselled on the symptoms of Fournier's gangrene and advised to stop SGLT2 inhibitors and seek urgent help if they develop such symptoms. The guideline also suggests that all people are counselled on the risks of mycotic genital infections prior to initiation of SGLT2 inhibitors, as Fournier's gangrene is a rare condition associated with this risk.

---

### R214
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
The evidence provided does not contain specific recommendations regarding Fournier's gangrene for people taking SGLT2 inhibitors. The guidelines focus on diabetic ketoacidosis and sick-day guidance, but do not address Fournier's gangrene directly. Therefore, there is insufficient evidence to provide a specific recommendation on Fournier's gangrene for this patient.

---

### R215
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
[NICE NG203 1.1.24] does not recommend using age, ethnicity, or obesity alone as reasons to test for CKD. However, if the patient has multisystem diseases with potential kidney involvement or incidental proteinuria, [NICE NG203 1.1.21] recommends testing. If the patient has hypertension, [NICE NG203 1.1.21] also recommends testing, but this is not the sole reason. If the patient has a new finding of reduced GFR, [NICE NG203 1.3.4] recommends repeating the GFR within 2 weeks to exclude acute deterioration. If unexplained proteinuria is an incidental finding on a reagent strip, [NICE NG203 1.1.15] recommends testing.
