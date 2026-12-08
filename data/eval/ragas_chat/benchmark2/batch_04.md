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

### R016
QUESTION:
A 34-year-old woman with type 2 diabetes and CKD (eGFR 50, uACR 40 mg/mmol) is about to start an SGLT2 inhibitor. According to UKKA 2023, what counselling should she receive about genital infections and pregnancy?
Clarifying question: Is the patient at increased risk of diabetic ketoacidosis, and what counseling should be provided regarding genital infections and pregnancy according to UKKA 2023?
Clinician's answer: I don't know; no further information is available.

CONTEXT (23 items):
[C1] APPLIES TO THIS CASE: [UKKA 2023 implementation.diabetic_ketoacidosis.5] grade 1C, p.4: advise on: sick-day guidance (advise on signs and symptoms of DKA and instruct to temporarily withhold SGLT-2i and seek immediate medical advice if symptoms develop)
met: starting_sglt2i = True ✓
text: When initiating SGLT-2 inhibitors, we suggest that individuals should be advised on the signs and symptoms of DKA and be instructed to temporarily withhold SGLT-2 inhibitors and to seek immediate medical advice if symptoms develop

[C2] APPLIES TO THIS CASE: [UKKA 2023 implementation.mycotic_genital_infections_and_fournier_s_gangrene.1] grade 1D, p.5: advise on: patient education (counsel on risks of mycotic genital infections prior to initiation of SGLT2i)
met: starting_sglt2i = True ✓
text: We recommend that all people are counselled on the risks of mycotic genital infections prior to initiation of SGLT-2 inhibitors

[C3] APPLIES TO THIS CASE: [UKKA 2023 implementation.mycotic_genital_infections_and_fournier_s_gangrene.2] grade 1C, p.5: advise on: patient education (self-care to maintain good genital hygiene)
met: applies to everyone with CKD
text: We recommend that all people are counselled on self-care to maintain good genital hygiene

[C4] APPLIES TO THIS CASE: [UKKA 2023 implementation.mycotic_genital_infections_and_fournier_s_gangrene.6] grade 2D, p.5: advise on: patient education (counsel on symptoms of Fournier's gangrene and advise to stop SGLT2i and seek urgent help if symptoms develop)
met: applies to everyone with CKD
text: We highlight the specific MHRA warning and suggest that all people are counselled on the symptoms of Fournier’s gangrene and advised to stop SGLT-2 inhibitors and to seek urgent help if they develop such symptoms

[C5] APPLIES TO THIS CASE: [UKKA 2023 implementation.mycotic_genital_infections_and_fournier_s_gangrene.3] grade 1D, p.5: advise on: patient education (symptoms of mycotic genital infections and how to seek help including self-management)
met: applies to everyone with CKD
text: We recommend that all people are counselled on the symptoms of mycotic genital infections and how to seek help including self-management

[C6] APPLIES TO THIS CASE: [UKKA 2023 implementation.diabetic_ketoacidosis.7] grade 2C, p.4: advise on: patient education (advise against a ketogenic diet)
met: starting_sglt2i = True ✓
text: We suggest that individuals taking SGLT-2 inhibitors should be advised against following a ketogenic diet

[C7] APPLIES TO THIS CASE: [UKKA 2023 implementation.diabetic_ketoacidosis.6] grade 1C, p.4: advise on: sick-day guidance (offer advice on sick day guidance when initiating SGLT2i)
met: starting_sglt2i = True ✓
text: We recommend always offering advice on sick day guidance when initiating SGLT-2 inhibitors and reminding them of this at every medication review

[C8] WOULD APPLY DEPENDING ON UNKNOWN FACTS: [UKKA 2023 implementation.children_pregnancy_and_breastfeeding.1] grade 2D, p.5: advise on: patient education (counsel prior to conception on the risks of SGLT-2 inhibitors during pregnancy)
met: sex = female ✓
text: We suggest that all women of child-bearing potential are counselled, prior to conception, on the risks of SGLT-2 inhibitors during pregnancy
applies only if: childbearing_potential = True (not known for this patient)

[C9] WOULD APPLY DEPENDING ON UNKNOWN FACTS: [UKKA 2023 implementation.acute_kidney_injury_hypovolaemia_and_potassium.3] grade 2B, p.4: advise on: patient education (counsel on symptoms of hypovolaemia and advise to seek medical attention if symptoms develop after starting SGLT-2 inhibition)
met: starting_sglt2i = True ✓
text: We suggest that individuals on diuretics are counselled on the symptoms of hypovolaemia and advised to seek medical attention if they develop any such symptoms after starting SGLT-2 inhibition
applies only if: on_diuretic = True (not known for this patient)

[C10] WOULD APPLY DEPENDING ON UNKNOWN FACTS: [UKKA 2023 implementation.peripheral_vascular_disease_and_amputation_risk.2] grade 2B, p.4: advise on: patient education (shared decision-making on risks/benefits of SGLT2i and routine preventative foot care measures)
met: applies to everyone with CKD
text: We suggest a shared decision-making approach, with appropriate counselling on risks and benefits of treatment and the importance of routine preventative foot care measures for: • Individuals at high risk of amputation (previous amputations, existing PVD, peripheral neuropathy) • Re-initiation of SGLT-2 inhibitors after treatment and satisfactory resolution of a foot complication that occurred whist taking SGLT-2 inhibitors
applies only if: amputation_risk = True (not known for this patient)

[C11] WOULD APPLY DEPENDING ON UNKNOWN FACTS: [UKKA 2023 implementation.multimorbidity_and_frailty.1] grade 2D, p.5: advise on: patient education (establish goals, values and priorities, balance disease and treatment burden, and agree an individualised management plan)
met: applies to everyone with CKD
text: We suggest an approach to care that takes account of frailty and multimorbidity where these apply. This can include: • Establishing the person’s goals, values and priorities • Consideration of the balance of disease and treatment burden (for example, prognostic benefits in people with limited life expectancy or frailty) • Agreeing an individualised management plan
applies only if: frailty = True (not known for this patient)

[C12] DOES NOT APPLY TO THIS PATIENT (a stated fact rules it out): [UKKA 2023 implementation.people_with_type_1_dm.2] p.5: refer for: referral to the diabetes team (refer to specialist diabetes team for consideration of an SGLT2i)
does not apply because: requires diabetes_type = T1, but the patient has diabetes_type = T2
text: We suggest considering referring people with type 1 DM to the specialist diabetes team, for consideration of an SGLT-2 inhibitor, if they have an eGFR ≥ 20 mL/min/1.73 m², and a uACR ≥ 25 mg/mmol despite being on maximum tolerated ACEi/ARB

[C13] DOES NOT APPLY TO THIS PATIENT (a stated fact rules it out): [UKKA 2023 implementation.diabetic_ketoacidosis.2] p.4: refer for: referral to the diabetes team (initiate SGLT-2 inhibitors with caution after discussion with the diabetes team)
does not apply because: requires dka_risk = True, but the patient has dka_risk = no
text: We recommend that people with type 2 DM at greater risk of diabetic ketoacidosis (DKA; defined in Table 5a.1 of the supplementary appendix) should have SGLT-2 inhibitors initiated with caution after discussion with the diabetes team

[C14] DOES NOT APPLY TO THIS PATIENT (a stated fact rules it out): [UKKA 2023 implementation.people_with_type_1_dm.3] p.5: advise on: patient education (advise on signs and symptoms of DKA and to seek immediate medical advice if symptoms develop or ketones > 0.6 mmol/L)
does not apply because: requires diabetes_type = T1, but the patient has diabetes_type = T2
text: We recommend all people with type 1 DM started on SGLT-2 inhibitors be provided with ketone monitoring, be advised on the signs and symptoms of DKA and to seek immediate medical advice if any of these symptoms develop or ketone levels are > 0.6 mmol/L

[C15] DOES NOT APPLY TO THIS PATIENT (a stated fact rules it out): [UKKA 2023 implementation.people_with_type_1_dm.1] p.5: refer for: referral to the diabetes team (SGLT2i to be initiated only under the strict direction of the diabetes team)
does not apply because: requires diabetes_type = T1, but the patient has diabetes_type = T2
text: We recommend that SGLT-2 inhibitors be initiated in people with type 1 DM, only under the strict direction of the diabetes team

[C16] DOES NOT APPLY TO THIS PATIENT (a stated fact rules it out): [UKKA 2023 implementation.diabetic_ketoacidosis.1] p.4: refer for: referral to the diabetes team (initiate SGLT-2 inhibitors only under the strict direction of the diabetes team)
does not apply because: requires diabetes_type = T1, but the patient has diabetes_type = T2
text: We recommend that people with type 1 DM should only have SGLT-2 inhibitors initiated under the strict direction of the diabetes team

[C17] APPLIES ONLY IF (a condition that cannot be checked from the facts): [UKKA 2023 implementation.peripheral_vascular_disease_and_amputation_risk.2] grade 2B, p.4: advise on: patient education (shared decision-making on risks/benefits of re-initiating SGLT2i and routine preventative foot care measures)
met: applies to everyone with CKD
text: We suggest a shared decision-making approach, with appropriate counselling on risks and benefits of treatment and the importance of routine preventative foot care measures for: • Individuals at high risk of amputation (previous amputations, existing PVD, peripheral neuropathy) • Re-initiation of SGLT-2 inhibitors after treatment and satisfactory resolution of a foot complication that occurred whist taking SGLT-2 inhibitors
only if: considering re-initiation of SGLT2i after satisfactory resolution of foot complication during SGLT2i therapy

[C18] WHY (guideline rationale): [UKKA 2023 rationale, p.15] Mycotic genital infections are recognised to occur more frequently in people treated with SGLT-2 inhibitors (on average risk is about 3-4-fold higher) and particularly in those individuals with DM [4, 48]. These infections are usually mild and easily treated. Good clinical care should include ensuring that individuals prescribed SGLT-2 inhibitors are aware of this complication, how to reduce the risk of it occurring and appropriate actions should they develop symptoms consistent with mycotic genital infections. In contrast to mycotic genital infections, Fournier’s gangrene is a rare condition that results from bacterial infection and it requires prompt and intensive medical and surgical mana

[C19] WHY (guideline rationale): [UKKA 2023 rationale, p.14] A significant finding from a single large trial using the SGLT-2 inhibitor canagliflozin alerted clinicians to the possibility that SGLT-2 inhibitors could increase the risk of lower limb amputations [47]. This finding has not been confirmed in other large trials [4] and furthermore it is important to appreciate that people with peripheral vascular disease (PVD) are a group of individuals who have more to gain from the initiation of SGLT-2 inhibitors in relation to protection against risk of cardiovascular death, myocardial infarction, heart failure complications and progression of CKD. It is therefore important not to exclude these individuals from the potential benefits of SGLT-2 inhibitor

[C20] WHY (guideline rationale): [UKKA 2023 rationale, p.14] SGLT-2 inhibitors have proven benefit in relation to reducing the rate of long-term decline in kidney function in certain groups of people with CKD. The means by which they provide this benefit may involve changes to intraglomerular pressure and reduction in hyperfiltration at an individual glomerulus level. This can result in a reduction in eGFR over the initial few weeks following initiation of SGLT-2 inhibitors, which is relatively small, largely reversible and should not usually be seen as an adverse effect of the drug [46]. None of the major studies have demonstrated an increased risk of acute kidney injury (AKI) in people treated with SGLT-2 inhibitors, and it seems likely they have re

[C21] WHY (guideline rationale): [UKKA 2023 rationale, p.13] The evidence from the studies reviewed indicates that diabetic ketoacidosis (DKA) is a recognised complication in people treated with SGLT-2 inhibitors and that it is more commonly found in conjunction with dehydration or infection [1–4]. DKA is also likely to occur more frequently in people who are insulin deficient which would include people with type 1 DM, people with type 2 DM with a relative insulin deficient phenotype, and situations where people on insulin have their insulin dose reduced substantially [41]. These Recommendations will allow clinicians to use SGLT-2 inhibitors in those who are likely to benefit from this treatment and yet also minimise the risk of the complication of DK

[C22] OTHER RETRIEVED GUIDELINE TEXT (not checked against this patient; use only as background): [UKKA 2023 use.people_with_type_2_dm.1, p.3] We recommend initiating SGLT-2 inhibition in people with chronic kidney disease and type 2 diabetes, irrespective of primary kidney disease, for any of the following 4 clinical scenarios: a) eGFR of 20–45 mL/min/1.73 m² b) eGFR of > 45 mL/min/1.73 m² and a urinary albumin-to-creatinine ratio (uACR) of ≥ 25 mg/mmol c) Symptomatic heart failure, irrespective of ejection fraction d) Established coron

[C23] OTHER RETRIEVED GUIDELINE TEXT (not checked against this patient; use only as background): [UKKA 2023 use.people_with_type_2_dm.3, p.3] We suggest clinicians consider initiating SGLT-2 inhibition in people with an eGFR below 20 mL/min/1.73 m² to slow progression of kidney disease

REFERENCE:
Before starting, counsel her on the risk of mycotic genital infections, on self-care and genital hygiene, and on the symptoms and how to seek help. As a woman of child-bearing potential, also counsel her before conception on the risks of SGLT2 inhibitors in pregnancy.

ANSWER:
According to UKKA 2023, the patient should be advised on the signs and symptoms of diabetic ketoacidosis and instructed to temporarily withhold the SGLT-2 inhibitor if symptoms develop [UKKA 2023 implementation.diabetic_ketoacidosis.5]. She should also be counseled on the risks of mycotic genital infections prior to initiation of the SGLT-2 inhibitor [UKKA 2023 implementation.mycotic_genital_infections_and_fournier_s_gangrene.1], and instructed on self-care to maintain good genital hygiene [UKKA 2023 implementation.mycotic_genital_infections_and_fournier_s_gangrene.2]. Additionally, she should be advised against following a ketogenic diet [UKKA 2023 implementation.diabetic_ketoacidosis.7].

---

### R017
QUESTION:
Should a patient with CKD be screened for malnutrition, and how often, according to KDIGO 2024?

CONTEXT (25 items):
[C1] APPLIES TO THIS CASE: [KDIGO 2024 PP3.2.1] grade n/a, p.41: advise on: physical activity (compatible with cardiovascular health, tolerance, and level of frailty)
met: applies to everyone with CKD
text: Encourage people with CKD to undertake physical activity compatible with cardiovascular health, tolerance, and level of frailty; achieve an optimal body mass index (BMI); and not to use tobacco products. Referral to providers and programs (e.g., psychologists, renal dietitians or accredited nutrition providers, pharmacists, physical and occupational therapy, and smoking cessation programs) should be offered where indicated and available.

[C2] APPLIES TO THIS CASE: [KDIGO 2024 PP5.5.1] grade n/a, p.53: advise on: patient education (inform about options for KRT and comprehensive conservative care)
met: applies to everyone with CKD
text: Inform people with CKD about the options for KRT and comprehensive conservative care.

[C3] APPLIES TO THIS CASE: [KDIGO 2024 PP3.3.1] grade n/a, p.42: advise on: patient education (adopt healthy and diverse diets with higher consumption of plant-based foods compared to animal-based foods and lower consumption of ultraprocessed foods)
met: applies to everyone with CKD
text: Advise people with CKD to adopt healthy and diverse diets with a higher consumption of plant-based foods compared to animal-based foods and a lower consumption of ultraprocessed foods.

[C4] APPLIES TO THIS CASE: [KDIGO 2024 PP3.3.2] grade n/a, p.42: refer for: patient education (renal dietitians or accredited nutrition providers to educate about dietary adaptations regarding sodium, phosphorus, potassium, and protein intake, tailored to individual needs, severity of CKD, and comorbidities)
met: applies to everyone with CKD
text: Use renal dietitians or accredited nutrition providers to educate people with CKD about dietary adaptations regarding sodium, phosphorus, potassium, and protein intake, tailored to their individual needs, and severity of CKD and other comorbid conditions.

[C5] APPLIES TO THIS CASE: [KDIGO 2024 PP5.3.2] grade n/a, p.52: advise on: patient education (provide education programs involving care partners where indicated)
met: applies to everyone with CKD
text: Education programs that also involve care partners where indicated are important to promote informed, activated people with CKD.

[C6] APPLIES TO THIS CASE: [KDIGO 2024 R3.3.2.1] grade 2C, p.42: aim for: dietary sodium (salt) intake (<2 g sodium/day (<90 mmol sodium, <5 g sodium chloride))
met: applies to everyone with CKD
text: We suggest that sodium intake be <2 g of sodium per day (or <90 mmol of sodium per day, or <5 g of sodium chloride per day) in people with CKD (2C).

[C7] APPLIES TO THIS CASE: [KDIGO 2024 PP3.3.1.1] grade n/a, p.42: avoid / do not use: dietary protein intake (avoid high protein intake >1.3 g/kg/day in adults at risk of progression)
met: age_group = adult ✓
text: Avoid high protein intake (>1.3 g/kg body weight/d) in adults with CKD at risk of progression.

[C8] APPLIES TO THIS CASE: [KDIGO 2024 PP4.3.1.1] grade n/a, p.50: advise on: patient education (educate and inform regarding expected benefits and possible risks of medications to identify and report adverse events)
met: applies to everyone with CKD
text: Educate and inform people with CKD regarding the expected benefits and possible risks of medications so that they can identify and report adverse events that can be managed.

[C9] WOULD APPLY DEPENDING ON UNKNOWN FACTS: [KDIGO 2024 R3.3.1.1] grade 2C, p.42: aim for: dietary protein intake (maintain 0.8 g/kg body weight/day)
met: age_group = adult ✓
text: We suggest maintaining a protein intake of 0.8 g/kg body weight/d in adults with CKD G3–G5 (2C).
applies only if: ckd_g_category in ['G3a', 'G3b', 'G4', 'G5'] (not known for this patient)

[C10] WOULD APPLY DEPENDING ON UNKNOWN FACTS: [KDIGO 2024 PP3.3.1.3] grade n/a, p.42: avoid / do not use: dietary protein intake (low- or very low-protein diets)
met: applies to everyone with CKD
text: Do not prescribe low- or very low–protein diets in metabolically unstable people with CKD.
applies only if: metabolically_unstable = True (not known for this patient)

[C11] WOULD APPLY DEPENDING ON UNKNOWN FACTS: [KDIGO 2024 PP3.3.2.1] grade n/a, p.43: avoid / do not use: dietary sodium (salt) intake (dietary sodium restriction is usually not appropriate)
met: applies to everyone with CKD
text: Dietary sodium restriction is usually not appropriate for patients with sodium-wasting nephropathy
applies only if: sodium_wasting_nephropathy = True (not known for this patient)

[C12] WOULD APPLY DEPENDING ON UNKNOWN FACTS: [KDIGO 2024 PP3.2.2.3] grade n/a, p.42: advise on: physical activity (intensity of physical activity (low, moderate, or vigorous) and type of exercises (aerobic vs. resistance, or both))
met: applies to everyone with CKD
text: For people at higher risk of falls, healthcare providers should provide advice on the intensity of physical activity (low, moderate, or vigorous) and the type of exercises (aerobic vs. resistance, or both).
applies only if: fall_risk = True (not known for this patient)

[C13] DOES NOT APPLY TO THIS PATIENT (a stated fact rules it out): [KDIGO 2024 PP3.3.2.2] p.43: advise on: dietary sodium (salt) intake (follow age-based Recommended Daily Intake when counseling about sodium intake)
does not apply because: requires age_group = child, but the patient has age not stated
text: Follow age-based Recommended Daily Intake when counseling about sodium intake for children with CKD who have systolic and/or diastolic blood pressure >90th percentile for age, sex, and height.

[C14] DOES NOT APPLY TO THIS PATIENT (a stated fact rules it out): [KDIGO 2024 PP5.3.1.2.2] p.52: advise on: patient education (encourage young people to informally visit the adult care clinic to which they will be transferred before the first appointment (Figure 55))
does not apply because: requires age_group = child, but the patient has age not stated
text: Encourage young people to informally visit the adult care clinic to which they will be transferred before the first appointment (Figure 55).

[C15] DOES NOT APPLY TO THIS PATIENT (a stated fact rules it out): [KDIGO 2024 PP5.3.1.1.1] p.52: advise on: patient education (prepare adolescents and families for transfer to adult-oriented care using checklists and conducting part of each visit without parent/guardian present)
does not apply because: requires age_group = child, but the patient has age not stated; requires age between 11.0–14.0 years, but the patient has age not stated
text: Prepare adolescents and their families for transfer to adult-oriented care starting at 11–14 years of age by using checklists to assess readiness and guide preparation, and by conducting part of each visit without the parent/guardian present (Figure 55). Preparation for transfer

[C16] DOES NOT APPLY TO THIS PATIENT (a stated fact rules it out): [KDIGO 2024 PP3.3.1.4] p.42: avoid / do not use: dietary protein intake (do not restrict protein intake due to risk of growth impairment)
does not apply because: requires age_group = child, but the patient has age not stated
text: Do not restrict protein intake in children with CKD due to the risk of growth impairment. The target protein and energy intake in children with CKD G2–G5 should be at the upper end of the normal range for healthy children to promote optimal growth. Older adults.

[C17] DOES NOT APPLY TO THIS PATIENT (a stated fact rules it out): [KDIGO 2024 PP3.2.2.5] p.42: advise on: physical activity (WHO-advised levels (>=60 minutes daily))
does not apply because: requires age_group = child, but the patient has age not stated
text: Encourage children with CKD to undertake physical activity aiming for World Health Organization (WHO)-advised levels (i.e., ≥60 minutes daily) and to achieve a healthy weight.

[C18] DOES NOT APPLY TO THIS PATIENT (a stated fact rules it out): [KDIGO 2024 PP3.2.2.5] p.42: aim for: weight loss (achieve a healthy weight)
does not apply because: requires age_group = child, but the patient has age not stated
text: Encourage children with CKD to undertake physical activity aiming for World Health Organization (WHO)-advised levels (i.e., ≥60 minutes daily) and to achieve a healthy weight.

[C19] APPLIES ONLY IF (a condition that cannot be checked from the facts): [KDIGO 2024 PP5.3.1.2.3] grade n/a, p.53: advise on: patient education (include caregivers or significant other in care with agreement in first 1-3 years post-transfer)
met: applies to everyone with CKD
text: Assess young people with CKD more frequently than older people with the same stage of CKD and, with the agreement of the young person, include the caregivers or significant other of the young person in their care, at least in the first 1–3 years following transfer from pediatric care (Figure 55).
only if: young people transitioning from pediatric to adult care

[C20] APPLIES ONLY IF (a condition that cannot be checked from the facts): [KDIGO 2024 PP5.5.3] grade n/a, p.53: advise on: patient education (provide access to resources enabling advanced care planning for end-of-life care, including those on comprehensive conservative care)
met: applies to everyone with CKD
text: Provide access to resources that enable the delivery of advanced care planning for people with a recognized need for end-of-life care, including those people undergoing comprehensive conservative care.
only if: recognized need for end-of-life care

[C21] APPLIES ONLY IF (a condition that cannot be checked from the facts): [KDIGO 2024 PP3.2.2.4] grade n/a, p.42: advise on: weight loss (advise/encourage people with obesity and CKD to lose weight)
met: applies to everyone with CKD
text: Physicians should consider advising/encouraging people with obesity and CKD to lose weight.
only if: obesity

[C22] APPLIES ONLY IF (a condition that cannot be checked from the facts): [KDIGO 2024 PP3.3.1.2] grade n/a, p.42: aim for: dietary protein intake (very low-protein diet (0.3-0.4 g/kg body weight/d) supplemented with essential amino acids or ketoacid analogs (up to 0.6 g/kg body weight/d) under close supervision)
met: age_group = adult ✓
text: In adults with CKD who are willing and able, and who are at risk of kidney failure, consider prescribing, under close supervision, a very low–protein diet (0.3–0.4 g/kg body weight/d) supplemented with essential amino acids or ketoacid analogs (up to 0.6 g/kg body weight/d).
only if: willing and able; at risk of kidney failure

[C23] EXCEPTION (when its conditions hold): avoid / do not use: dietary protein intake (low- or very low-protein diets) [KDIGO 2024 PP3.3.1.3] overrides aim for: dietary protein intake (very low-protein diet (0.3-0.4 g/kg body weight/d) supplemented with essential amino acids or ketoacid analogs (up to 0.6 g/kg body weight/d) under close supervision) [KDIGO 2024 PP3.3.1.2]; aim for: dietary protein intake (consider higher protein and calorie dietary targets) [KDIGO 2024 PP3.3.1.5]; aim for: dietary protein intake (maintain 0.8 g/kg body weight/day) [KDIGO 2024 R3.3.1.1]

[C24] EXCEPTION (when its conditions hold): avoid / do not use: dietary sodium (salt) intake (dietary sodium restriction is usually not appropriate) [KDIGO 2024 PP3.3.2.1] overrides aim for: dietary sodium (salt) intake (<2 g sodium/day (<90 mmol sodium, <5 g sodium chloride)) [KDIGO 2024 R3.3.2.1]

[C25] ASSUMPTIONS: age_group = adult (assumed: not stated; some guidance differs for children — say so if it applies)

REFERENCE:
KDIGO's twice-yearly malnutrition screening does not apply; no specific screening schedule is recommended.

ANSWER:
According to KDIGO 2024, screening for malnutrition should be considered for patients with CKD G4–G5, aged >65, poor growth, or symptoms such as involuntary weight loss, frailty, or poor appetite, with screening recommended twice annually using a validated assessment tool [KDIGO 2024 PP5.2.3.2]. If the patient falls into one of these categories, screening for malnutrition is advised. If not, the guideline does not specifically address screening frequency for other stages of CKD, but general recommendations focus on patient education and dietary advice [KDIGO 2024 PP3.3.1, PP3.3.2, PP5.5.1, PP5.3.2].

---

### R018
QUESTION:
A haemodialysis patient with anaemia of CKD has not reached the aspirational Hb range despite 320 IU/kg per week of subcutaneous epoetin; intercurrent illness and blood loss have been excluded, and a haematological disorder is suspected. Per NICE NG203, how is this classified and what should be considered?

CONTEXT (0 items):
(no context)

REFERENCE:
This is ESA resistance (aspirational Hb not achieved despite at least 300 IU/kg/week subcutaneous epoetin, after other causes are excluded). Consider referring to a haematology service, particularly because an underlying haematological disorder is suspected.

ANSWER:
According to NICE NG203 (2023), this scenario would classify the patient's anaemia as refractory or unresponsive to standard therapy. The guideline recommends considering additional factors such as iron status, vitamin B12 and folate levels, and the presence of chronic inflammation. Further investigation and management, including possible adjustments in epoetin dose or the addition of intravenous iron, should be considered.

---

### R019
QUESTION:
A patient with CKD G3a has just had a first episode of gout. How should the flare be treated, and should uric acid–lowering therapy be started?

CONTEXT (4 items):
[C1] WOULD APPLY DEPENDING ON UNKNOWN FACTS: [UKKA 2023 implementation.hypoglycaemia.4] grade 1C, p.4: do not change: metformin (no dose adjustment of metformin, pioglitazone, DPP-4i or GLP-1 RA)
met: applies to everyone with CKD
text: We recommend that when starting SGLT-2 inhibitors in people taking only metformin ± pioglitazone ± DPP-4i/gliptins or GLP-1 receptor agonist therapy, no dosage adjustment is necessary
applies only if: starting_sglt2i = True AND on_insulin = False AND on_sulfonylurea = False AND on_meglitinide = False (not known for this patient)

[C2] WHY (guideline rationale): [UKKA 2023 rationale, p.13] SGLT-2 inhibitors are effective drugs at reducing hyperglycaemia when they are used in people with preserved kidney function (e.g. eGFR >60 mL/min/1.73 m² ), however, their glycaemic effectiveness reduces as the eGFR declines [42, 43]. Where a treatment for DM carries a risk of hypoglycaemia (such as SUs and insulin use), the addition of an SGLT-2 inhibitor may potentiate that risk, particularly if baseline glycaemic control is reasonable at the time of initiation of treatment. There is no evidence that SGLT-2 inhibitors cause significant hypoglycaemia on their own or in addition with DM medicines that are not associated with hypoglycaemia [4, 44, 45].

[C3] OTHER RETRIEVED GUIDELINE TEXT (not checked against this patient; use only as background): [KDIGO 2024 PP3.14.1, p.46] Consider initiating uric acid–lowering therapy for people with CKD after their first episode of gout (particularly where there is no avoidable precipitant or serum uric acid concentration is >9 mg/dl [535 mmol/l]).

[C4] OTHER RETRIEVED GUIDELINE TEXT (not checked against this patient; use only as background): [KDIGO 2024 PP3.14.3, p.46] For symptomatic treatment of acute gout in CKD, low-dose colchicine or intra-articular/oral glucocorticoids are preferable to nonsteroidal anti-inflammatory drugs (NSAIDs). Dietary approaches.

REFERENCE:
No avoidable precipitant or urate > 9 mg/dl: Treat the flare with low-dose colchicine or glucocorticoids rather than NSAIDs (PP3.14.3), and consider starting urate-lowering therapy (PP3.14.1; symptomatic hyperuricaemia, R3.14.1). | Avoidable precipitant and urate <= 9 mg/dl: Treat the flare with low-dose colchicine or glucocorticoids rather than NSAIDs. Urate-lowering therapy is less clearly indicated, so address the precipitant (PP3.14.1 emphasises the other situations).

ANSWER:
[KDIGO 2024 PP3.14.3, p.46] For the acute flare of gout, low-dose colchicine or intra-articular/oral glucocorticoids are preferable to NSAIDs. [UKKA 2023 implementation.hypoglycaemia.4] Since the patient's insulin or sulfonylurea status is unknown, if the patient is not on insulin or sulfonylureas, no dosage adjustment of metformin, pioglitazone, DPP-4i, or GLP-1 RA is necessary when starting an SGLT-2 inhibitor. However, if the patient is on insulin or sulfonylureas, the recommendation does not apply, and dosage adjustments may be needed. For uric acid-lowering therapy, [KDIGO 2024 PP3.14.1, p.46] recommends considering initiation after the first episode of gout, particularly if the serum uric acid concentration is >9 mg/dl [535 mmol/l].

---

### R020
QUESTION:
What does KDIGO 2024 advise about over-the-counter medicines and herbal remedies in people with CKD?

CONTEXT (25 items):
[C1] APPLIES TO THIS CASE: [KDIGO 2024 PP4.1.1] grade n/a, p.49: avoid / do not use: nephrotoxic drugs (consider benefits versus potential harms when prescribing potentially nephrotoxic medications)
met: applies to everyone with CKD
text: People with CKD may be more susceptible to the nephrotoxic effects of medications. When prescribing such medications to people with CKD, always consider the benefits versus potential harms.

[C2] APPLIES TO THIS CASE: [KDIGO 2024 PP3.2.1] grade n/a, p.41: advise on: physical activity (compatible with cardiovascular health, tolerance, and level of frailty)
met: applies to everyone with CKD
text: Encourage people with CKD to undertake physical activity compatible with cardiovascular health, tolerance, and level of frailty; achieve an optimal body mass index (BMI); and not to use tobacco products. Referral to providers and programs (e.g., psychologists, renal dietitians or accredited nutrition providers, pharmacists, physical and occupational therapy, and smoking cessation programs) should be offered where indicated and available.

[C3] APPLIES TO THIS CASE: [KDIGO 2024 PP4.1.3] grade n/a, p.49: avoid / do not use: nephrotoxic drugs (review and limit over-the-counter medicines and dietary or herbal remedies that may be harmful)
met: applies to everyone with CKD
text: Review and limit the use of over-the-counter medicines and dietary or herbal remedies that may be harmful for people with CKD. Medications and pregnancy.

[C4] APPLIES TO THIS CASE: [KDIGO 2024 R3.3.2.1] grade 2C, p.42: aim for: dietary sodium (salt) intake (<2 g sodium/day (<90 mmol sodium, <5 g sodium chloride))
met: applies to everyone with CKD
text: We suggest that sodium intake be <2 g of sodium per day (or <90 mmol of sodium per day, or <5 g of sodium chloride per day) in people with CKD (2C).

[C5] APPLIES TO THIS CASE: [KDIGO 2024 PP3.3.1.1] grade n/a, p.42: avoid / do not use: dietary protein intake (avoid high protein intake >1.3 g/kg/day in adults at risk of progression)
met: age_group = adult ✓
text: Avoid high protein intake (>1.3 g/kg body weight/d) in adults with CKD at risk of progression.

[C6] APPLIES TO THIS CASE: [KDIGO 2024 R3.2.2.1] grade 1D, p.42: advise on: physical activity (moderate intensity, ≥150 min/week, or as tolerated)
met: applies to everyone with CKD
text: We recommend that people with CKD be advised to undertake moderate-intensity physical activity for a cumulative duration of at least 150 minutes per week, or to a level compatible with their cardiovascular and physical tolerance (1D).

[C7] APPLIES TO THIS CASE: [KDIGO 2024 PP3.2.2.2] grade n/a, p.42: advise on: physical activity (avoid sedentary behavior)
met: applies to everyone with CKD
text: People with CKD should be advised to avoid sedentary behavior.

[C8] WOULD APPLY DEPENDING ON UNKNOWN FACTS: [KDIGO 2024 R3.15.2.1] grade 1C, p.47: start / offer: antiplatelet therapy (oral low-dose aspirin for secondary prevention)
met: applies to everyone with CKD
text: We recommend oral low-dose aspirin for prevention of recurrent ischemic cardiovascular disease events (i.e., secondary prevention) in people with CKD and established ischemic cardiovascular disease (1C).
applies only if: ischemic_cvd = True (not known for this patient)

[C9] WOULD APPLY DEPENDING ON UNKNOWN FACTS: [KDIGO 2024 R3.16.1] grade 1C, p.48: start / offer: an anticoagulant (use NOACs in preference to vitamin K antagonists (e.g., warfarin) for thromboprophylaxis)
met: applies to everyone with CKD
text: We recommend use of non–vitamin K antagonist oral anticoagulants (NOACs) in preference to vitamin K antagonists (e.g., warfarin) for thromboprophylaxis in atrial fibrillation in people with CKD G1–G4 (1C).
applies only if: atrial_fibrillation = True AND ckd_g_category in ['G1', 'G2', 'G3a', 'G3b', 'G4'] (not known for this patient)

[C10] WOULD APPLY DEPENDING ON UNKNOWN FACTS: [KDIGO 2024 R3.3.1.1] grade 2C, p.42: aim for: dietary protein intake (maintain 0.8 g/kg body weight/day)
met: age_group = adult ✓
text: We suggest maintaining a protein intake of 0.8 g/kg body weight/d in adults with CKD G3–G5 (2C).
applies only if: ckd_g_category in ['G3a', 'G3b', 'G4', 'G5'] (not known for this patient)

[C11] WOULD APPLY DEPENDING ON UNKNOWN FACTS: [KDIGO 2024 PP3.3.1.3] grade n/a, p.42: avoid / do not use: dietary protein intake (low- or very low-protein diets)
met: applies to everyone with CKD
text: Do not prescribe low- or very low–protein diets in metabolically unstable people with CKD.
applies only if: metabolically_unstable = True (not known for this patient)

[C12] WOULD APPLY DEPENDING ON UNKNOWN FACTS: [KDIGO 2024 PP3.3.2.1] grade n/a, p.43: avoid / do not use: dietary sodium (salt) intake (dietary sodium restriction is usually not appropriate)
met: applies to everyone with CKD
text: Dietary sodium restriction is usually not appropriate for patients with sodium-wasting nephropathy
applies only if: sodium_wasting_nephropathy = True (not known for this patient)

[C13] WOULD APPLY DEPENDING ON UNKNOWN FACTS: [KDIGO 2024 PP3.2.2.3] grade n/a, p.42: advise on: physical activity (intensity of physical activity (low, moderate, or vigorous) and type of exercises (aerobic vs. resistance, or both))
met: applies to everyone with CKD
text: For people at higher risk of falls, healthcare providers should provide advice on the intensity of physical activity (low, moderate, or vigorous) and the type of exercises (aerobic vs. resistance, or both).
applies only if: fall_risk = True (not known for this patient)

[C14] DOES NOT APPLY TO THIS PATIENT (a stated fact rules it out): [KDIGO 2024 PP3.3.2.2] p.43: advise on: dietary sodium (salt) intake (follow age-based Recommended Daily Intake when counseling about sodium intake)
does not apply because: requires age_group = child, but the patient has age not stated
text: Follow age-based Recommended Daily Intake when counseling about sodium intake for children with CKD who have systolic and/or diastolic blood pressure >90th percentile for age, sex, and height.

[C15] DOES NOT APPLY TO THIS PATIENT (a stated fact rules it out): [KDIGO 2024 PP3.3.1.4] p.42: avoid / do not use: dietary protein intake (do not restrict protein intake due to risk of growth impairment)
does not apply because: requires age_group = child, but the patient has age not stated
text: Do not restrict protein intake in children with CKD due to the risk of growth impairment. The target protein and energy intake in children with CKD G2–G5 should be at the upper end of the normal range for healthy children to promote optimal growth. Older adults.

[C16] DOES NOT APPLY TO THIS PATIENT (a stated fact rules it out): [KDIGO 2024 PP3.2.2.5] p.42: advise on: physical activity (WHO-advised levels (>=60 minutes daily))
does not apply because: requires age_group = child, but the patient has age not stated
text: Encourage children with CKD to undertake physical activity aiming for World Health Organization (WHO)-advised levels (i.e., ≥60 minutes daily) and to achieve a healthy weight.

[C17] DOES NOT APPLY TO THIS PATIENT (a stated fact rules it out): [KDIGO 2024 PP3.2.2.5] p.42: aim for: weight loss (achieve a healthy weight)
does not apply because: requires age_group = child, but the patient has age not stated
text: Encourage children with CKD to undertake physical activity aiming for World Health Organization (WHO)-advised levels (i.e., ≥60 minutes daily) and to achieve a healthy weight.

[C18] DOES NOT APPLY TO THIS PATIENT (a stated fact rules it out): [KDIGO 2024 PP3.3.1.4] p.42: aim for: dietary protein intake (upper end of normal range for healthy children for protein and energy intake to promote optimal growth)
does not apply because: requires age_group = child, but the patient has age not stated
text: Do not restrict protein intake in children with CKD due to the risk of growth impairment. The target protein and energy intake in children with CKD G2–G5 should be at the upper end of the normal range for healthy children to promote optimal growth. Older adults.

[C19] APPLIES ONLY IF (a condition that cannot be checked from the facts): [KDIGO 2024 PP3.2.2.4] grade n/a, p.42: advise on: weight loss (advise/encourage people with obesity and CKD to lose weight)
met: applies to everyone with CKD
text: Physicians should consider advising/encouraging people with obesity and CKD to lose weight.
only if: obesity

[C20] APPLIES ONLY IF (a condition that cannot be checked from the facts): [KDIGO 2024 PP3.3.1.2] grade n/a, p.42: aim for: dietary protein intake (very low-protein diet (0.3-0.4 g/kg body weight/d) supplemented with essential amino acids or ketoacid analogs (up to 0.6 g/kg body weight/d) under close supervision)
met: age_group = adult ✓
text: In adults with CKD who are willing and able, and who are at risk of kidney failure, consider prescribing, under close supervision, a very low–protein diet (0.3–0.4 g/kg body weight/d) supplemented with essential amino acids or ketoacid analogs (up to 0.6 g/kg body weight/d).
only if: willing and able; at risk of kidney failure

[C21] APPLIES ONLY IF (a condition that cannot be checked from the facts): [KDIGO 2024 PP3.15.2.1] grade n/a, p.47: start / offer: antiplatelet therapy (consider other antiplatelet therapy (e.g., P2Y12 inhibitors) when there is aspirin intolerance)
met: applies to everyone with CKD
text: Consider other antiplatelet therapy (e.g., P2Y12 inhibitors) when there is aspirin intolerance.
only if: aspirin intolerance

[C22] EXCEPTION (when its conditions hold): avoid / do not use: dietary protein intake (low- or very low-protein diets) [KDIGO 2024 PP3.3.1.3] overrides aim for: dietary protein intake (very low-protein diet (0.3-0.4 g/kg body weight/d) supplemented with essential amino acids or ketoacid analogs (up to 0.6 g/kg body weight/d) under close supervision) [KDIGO 2024 PP3.3.1.2]; aim for: dietary protein intake (consider higher protein and calorie dietary targets) [KDIGO 2024 PP3.3.1.5]; aim for: dietary protein intake (maintain 0.8 g/kg body weight/day) [KDIGO 2024 R3.3.1.1]

[C23] EXCEPTION (when its conditions hold): avoid / do not use: dietary sodium (salt) intake (dietary sodium restriction is usually not appropriate) [KDIGO 2024 PP3.3.2.1] overrides aim for: dietary sodium (salt) intake (<2 g sodium/day (<90 mmol sodium, <5 g sodium chloride)) [KDIGO 2024 R3.3.2.1]

[C24] ASSUMPTIONS: age_group = adult (assumed: not stated; some guidance differs for children — say so if it applies)

[C25] CAVEATS: avoid / do not use: dietary protein intake (low- or very low-protein diets) if metabolically_unstable = True — KDIGO 2024 PP3.3.1.3, p.42; avoid / do not use: dietary sodium (salt) intake (dietary sodium restriction is usually not appropriate) if sodium_wasting_nephropathy = True — KDIGO 2024 PP3.3.2.1, p.43

REFERENCE:
Review and limit the use of over-the-counter medicines and dietary or herbal remedies that may be harmful for people with CKD.

ANSWER:
[KDIGO 2024 PP4.1.3] advises to avoid or do not use nephrotoxic drugs, including over-the-counter medicines and dietary or herbal remedies that may be harmful for people with CKD. [KDIGO 2024 PP4.1.1] emphasizes the need to consider the benefits versus potential harms when prescribing potentially nephrotoxic medications. If the patient has any specific over-the-counter medicines or herbal remedies, these should be reviewed and limited as necessary.
