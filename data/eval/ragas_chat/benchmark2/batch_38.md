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

### R186
QUESTION:
An adult with anaemia of CKD who is receiving ESA therapy and is not on haemodialysis is found to be iron deficient; there is no contraindication to intravenous iron. Per NICE NG203, which iron route and regimen should be offered?

CONTEXT (6 items):
[C1] NICE NG203 1.9.21 | 1.9 Assessing and optimising erythropoiesis in
Offer iron therapy to adults, children and young people with anaemia of CKD who are iron deficient and who are not receiving ESA therapy, before discussing ESA therapy. (In August 2021, this was an off-label use of intravenous iron products for some ages of children and young people. See NICE's information on prescribing medicines). • Discuss the risks and benefits of treatment options. Take into account the person's choice. • For people who are not having haemodialysis, consider a trial of oral iron before offering intravenous iron therapy. If they are intolerant of oral iron or target Hb levels are not reached within 3 months (see recommendation 1.9.11), offer intravenous iron therapy. • For people who are having haemodialysis, offer intravenous iron therapy. Offer oral iron therapy to people who are having haemodialysis only if: － intravenous iron therapy is contraindicated or － the person chooses not to have intravenous iron therapy after discussing the relative efficacy and side effects of oral and intravenous iron therapy.

[C2] NICE NG203 1.9.23 | 1.9 Assessing and optimising erythropoiesis in
Offer iron therapy to adults, children and young people with anaemia of CKD who are iron deficient and who are receiving ESA therapy. (In August 2021, this was an off-label use of intravenous iron products for some ages of children and young people. See NICE's information on prescribing medicines). • Discuss the risks and benefits of treatment options. Take into account the person's choice. • For adults and young people, offer intravenous iron therapy. • For children who are having haemodialysis, offer intravenous iron therapy. • For children who are not having haemodialysis, consider oral iron. If the child is intolerant of oral iron or target Hb levels are not reached within 3 months (see recommendation 1.9.11), offer intravenous iron therapy.

[C3] NICE NG203 1.9.24 | 1.9 Assessing and optimising erythropoiesis in
Offer oral iron therapy to adults and young people who are receiving ESA therapy only if: • intravenous iron therapy is contraindicated or • the person chooses not to have intravenous iron therapy after discussing the relative efficacy and side effects of oral and intravenous iron therapy.

[C4] NICE NG203 1.8.1 | 1.8 Managing anaemia
ESA (erythropoietic stimulating agent) therapy should not be started in the presence of absolute iron deficiency without also managing the iron deficiency.

[C5] NICE NG203 1.9.17 | 1.9 Assessing and optimising erythropoiesis in
Offer iron therapy to adults, children and young people with anaemia of CKD who are receiving ESAs to achieve: • percentage of hypochromic red blood cells less than 6% (unless ferritin is greater than 800 micrograms/litre) • reticulocyte Hb count or equivalent tests above 29 pg (unless serum ferritin is greater than 800 micrograms/litre). If these tests are not available or the person has thalassaemia or thalassaemia trait, iron therapy should maintain transferrin saturation greater than 20% and serum ferritin level greater than 100 micrograms/litre (unless serum ferritin is greater than 800 micrograms/litre). Most adults will need 500 to 1,000 mg of iron (equivalent doses for children) in a single or divided dose depending on the preparation. Intravenous iron should be administered in a setting with facilities for resuscitation.

[C6] NICE NG203 1.9.1 | 1.9 Assessing and optimising erythropoiesis in
Offer treatment with ESAs to adults, children and young people with anaemia of CKD who are likely to benefit in terms of quality of life and physical function.

REFERENCE:
Offer intravenous iron (oral iron only if IV iron is contraindicated or the person declines it after discussion). Because she is not on haemodialysis, consider high-dose, low-frequency IV iron (at most 2 infusions of at least 500 mg each), taking into account preferences, costs and resuscitation facilities.

ANSWER:
According to NICE NG203, for adults with anaemia of CKD who are receiving ESA therapy and are not on haemodialysis, intravenous iron therapy should be offered if they are iron deficient and oral iron therapy is not tolerated or target Hb levels are not reached within 3 months. This is based on [NICE NG203 1.9.23, p.55].

---

### R187
QUESTION:
A patient with diabetes and CKD (eGFR 40, uACR 30 mg/mmol) is on a maximum tolerated ACE inhibitor. Should an SGLT2 inhibitor be started, according to UKKA 2023?
Clarifying question: Is the patient already taking an SGLT2 inhibitor?
Clinician's answer: The patient has type 1 diabetes.
Clarifying question: Does the patient have active foot disease (ulceration, infection, or ischaemia)?
Clinician's answer: As I said: The patient has type 1 diabetes. Nothing else is known.

CONTEXT (11 items):
[C1] WOULD APPLY DEPENDING ON UNKNOWN FACTS: [UKKA 2023 implementation.acute_decompensated_heart_failure.1] grade 2B, p.5: start / offer: an SGLT2 inhibitor
met: eGFR ≥ 20.0 mL/min/1.73m² ✓
text: We suggest initiating SGLT-2 inhibition in people with CKD (eGFR ≥ 20 mL/min/1.73 m²) with acute decompensated heart failure
applies only if: acute_decompensated_hf = True (not known for this patient)

[C2] DOES NOT APPLY TO THIS PATIENT (a stated fact rules it out): [UKKA 2023 use.people_without_dm.1] p.3: start / offer: an SGLT2 inhibitor
does not apply because: requires diabetes_type = none, but the patient has diabetes_type = T1
text: We recommend initiating SGLT-2 inhibition in people with chronic kidney disease, irrespective of primary kidney disease, for any of the following clinical scenarios: (a) eGFR of ≥ 20 mL/min/1.73 m² and a urinary albumin-to-creatinine ratio (uACR) of ≥ 25 mg/mmol (b) Symptomatic heart failure, irrespective of ejection fraction [Footnote a: excludes people with polycystic kidney disease, type 1 diab

[C3] DOES NOT APPLY TO THIS PATIENT (a stated fact rules it out): [UKKA 2023 use.people_without_dm.2] p.3: start / offer: an SGLT2 inhibitor (to slow rate of kidney function decline)
does not apply because: requires diabetes_type = none, but the patient has diabetes_type = T1; requires uACR < 25.0 mg/mmol, but the patient has uACR = 30 mg/mmol
text: We recommend initiating SGLT-2 inhibition to slow rate of kidney function decline in people with an eGFR of 20–45 mL/min/1.73 m² and a uACR of < 25 mg/mmol [Footnote b: urinary protein-to-creatinine ratio of 35 mg/mmol can be considered equivalent]

[C4] DOES NOT APPLY TO THIS PATIENT (a stated fact rules it out): [UKKA 2023 implementation.peripheral_vascular_disease_and_amputation_risk.1] p.4: avoid / do not use: an SGLT2 inhibitor (avoid initiation)
does not apply because: requires active_foot_disease = True, but the patient has active_foot_disease = no
text: We suggest avoiding initiation of SGLT-2 inhibitors in the presence of active foot disease (infection, ulceration and ischaemia) and withholding treatment in those who develop foot complications whilst taking an SGLT-2 inhibitor

[C5] DOES NOT APPLY TO THIS PATIENT (a stated fact rules it out): [UKKA 2023 implementation.urinary_tract_infection.1] p.5: temporarily withhold: an SGLT2 inhibitor (temporarily, while treating acute pyelonephritis or urosepsis (sick-day guidance))
does not apply because: requires on_sglt2i = True, but the patient has on_sglt2i = no
text: We recommend temporary discontinuation of SGLT-2 inhibitors when treating acute pyelonephritis or urosepsis (see sick-day guidance in Section 5a.1.2 of the supplementary appendix)

[C6] DOES NOT APPLY TO THIS PATIENT (a stated fact rules it out): [UKKA 2023 use.people_with_type_2_dm.1] p.3: start / offer: an SGLT2 inhibitor (established coronary disease)
does not apply because: requires diabetes_type = T2, but the patient has diabetes_type = T1
text: We recommend initiating SGLT-2 inhibition in people with chronic kidney disease and type 2 diabetes, irrespective of primary kidney disease, for any of the following 4 clinical scenarios: a) eGFR of 20–45 mL/min/1.73 m² b) eGFR of > 45 mL/min/1.73 m² and a urinary albumin-to-creatinine ratio (uACR) of ≥ 25 mg/mmol c) Symptomatic heart failure, irrespective of ejection fraction d) Established coron

[C7] DOES NOT APPLY TO THIS PATIENT (a stated fact rules it out): [UKKA 2023 implementation.mycotic_genital_infections_and_fournier_s_gangrene.5] p.5: continue: an SGLT2 inhibitor (continue during treatment of mycotic genital infections)
does not apply because: requires on_sglt2i = True, but the patient has on_sglt2i = no
text: We suggest that SGLT-2 inhibitor therapy can be continued during the treatment of mycotic genital infections

[C8] CAVEATS: stop: an SGLT2 inhibitor if pregnant = True — UKKA 2023 implementation.children_pregnancy_and_breastfeeding.2 (2D), p.5; avoid / do not use: an SGLT2 inhibitor (do not use in women who are breastfeeding) if sex = female and breastfeeding = True — UKKA 2023 implementation.children_pregnancy_and_breastfeeding.3 (2D), p.5

[C9] WHY (guideline rationale): [UKKA 2023 rationale, p.16] Multiple small-scale randomised controlled trials provide evidence that SGLT-2 inhibition is safe in a population presenting to hospital with acute decompensated heart failure (ADHF) [55–59]. Furthermore, the moderate-sized EMPULSE trial demonstrates that individuals treated with SGLT-2 inhibition for ADHF are more likely to yield clinical benefit than those treated with placebo [60]. Trials in ADHF enrolled people with eGFR > 15 mL/ min/1.73 m² , with the largest trial (EMPULSE) enrolling those with eGFR ≥ 20 mL/min/1.73 m² . More evidence from large, well-conducted randomised controlled trials (such as the DAPA ACT HF-TIMI 68 trial [61]) will provide more comprehensive evidence to support

[C10] OTHER RETRIEVED GUIDELINE TEXT (not checked against this patient; use only as background): [UKKA 2023 use.people_with_type_2_dm.1, p.3] We recommend initiating SGLT-2 inhibition in people with chronic kidney disease and type 2 diabetes, irrespective of primary kidney disease, for any of the following 4 clinical scenarios: a) eGFR of 20–45 mL/min/1.73 m² b) eGFR of > 45 mL/min/1.73 m² and a urinary albumin-to-creatinine ratio (uACR) of ≥ 25 mg/mmol c) Symptomatic heart failure, irrespective of ejection fraction d) Established coron

[C11] OTHER RETRIEVED GUIDELINE TEXT (not checked against this patient; use only as background): [UKKA 2023 use.people_without_dm.1, p.3] We recommend initiating SGLT-2 inhibition in people with chronic kidney disease, irrespective of primary kidney disease, for any of the following clinical scenarios: (a) eGFR of ≥ 20 mL/min/1.73 m² and a urinary albumin-to-creatinine ratio (uACR) of ≥ 25 mg/mmol (b) Symptomatic heart failure, irrespective of ejection fraction [Footnote a: excludes people with polycystic kidney disease, type 1 diab

REFERENCE:
Do not start in primary care; consider referral to the specialist diabetes team, which alone should initiate it (eGFR >= 20 and uACR >= 25 despite max ACEi).

ANSWER:
According to the UKKA 2023 guidelines, an SGLT2 inhibitor should not be started for this patient with type 1 diabetes and chronic kidney disease (eGFR 40, uACR 30 mg/mmol). The guideline [UKKA 2023 use.people_without_dm.1] and [UKKA 2023 use.people_with_type_2_dm.1] both recommend initiating SGLT2 inhibition, but these recommendations are limited to patients with type 2 diabetes. Since the patient has type 1 diabetes, these recommendations do not apply. If the patient were to develop acute decompensated heart failure, the guideline [UKKA 2023 implementation.acute_decompensated_heart_failure.1] would suggest starting an SGLT2 inhibitor, but this is not applicable given the current information.

---

### R188
QUESTION:
A 34-year-old woman with type 2 diabetes and CKD (eGFR 50, uACR 40 mg/mmol) is about to start an SGLT2 inhibitor. According to UKKA 2023, what counselling should she receive about genital infections and pregnancy?

CONTEXT (0 items):
(no context)

REFERENCE:
Before starting, counsel her on the risk of mycotic genital infections, on self-care and genital hygiene, and on the symptoms and how to seek help. As a woman of child-bearing potential, also counsel her before conception on the risks of SGLT2 inhibitors in pregnancy.

ANSWER:
According to the UK Kidney Association 2023 SGLT2 inhibitor guideline, patients starting SGLT2 inhibitors should be advised about the increased risk of genital infections and should be counselled on the need for contraception to avoid pregnancy, as SGLT2 inhibitors are not recommended during pregnancy.

---

### R189
QUESTION:
How much physical activity should a person with CKD G3 be encouraged to do, according to KDIGO 2024?

CONTEXT (11 items):
[C1] APPLIES TO THIS CASE: [KDIGO 2024 PP3.2.2.2] grade n/a, p.42: advise on: physical activity (avoid sedentary behavior)
met: applies to everyone with CKD
text: People with CKD should be advised to avoid sedentary behavior.

[C2] APPLIES TO THIS CASE: [KDIGO 2024 R3.2.2.1] grade 1D, p.42: advise on: physical activity (moderate intensity, ≥150 min/week, or as tolerated)
met: applies to everyone with CKD
text: We recommend that people with CKD be advised to undertake moderate-intensity physical activity for a cumulative duration of at least 150 minutes per week, or to a level compatible with their cardiovascular and physical tolerance (1D).

[C3] APPLIES TO THIS CASE: [KDIGO 2024 PP3.2.1] grade n/a, p.41: advise on: physical activity (compatible with cardiovascular health, tolerance, and level of frailty)
met: applies to everyone with CKD
text: Encourage people with CKD to undertake physical activity compatible with cardiovascular health, tolerance, and level of frailty; achieve an optimal body mass index (BMI); and not to use tobacco products. Referral to providers and programs (e.g., psychologists, renal dietitians or accredited nutrition providers, pharmacists, physical and occupational therapy, and smoking cessation programs) should be offered where indicated and available.

[C4] WOULD APPLY DEPENDING ON UNKNOWN FACTS: [KDIGO 2024 PP3.2.2.3] grade n/a, p.42: advise on: physical activity (intensity of physical activity (low, moderate, or vigorous) and type of exercises (aerobic vs. resistance, or both))
met: applies to everyone with CKD
text: For people at higher risk of falls, healthcare providers should provide advice on the intensity of physical activity (low, moderate, or vigorous) and the type of exercises (aerobic vs. resistance, or both).
applies only if: fall_risk = True (not known for this patient)

[C5] DOES NOT APPLY TO THIS PATIENT (a stated fact rules it out): [KDIGO 2024 PP3.2.2.5] p.42: advise on: physical activity (WHO-advised levels (>=60 minutes daily))
does not apply because: requires age_group = child, but the patient has age not stated
text: Encourage children with CKD to undertake physical activity aiming for World Health Organization (WHO)-advised levels (i.e., ≥60 minutes daily) and to achieve a healthy weight.

[C6] ASSUMPTIONS: age_group = adult (assumed: not stated; some guidance differs for children — say so if it applies)

[C7] WHY (guideline rationale): [KDIGO 2024 rationale, p.92] The Work Group concurs with all the recommendation and practice points relating to physical activity from the KDIGO 2022 Clinical Practice Guideline for Diabetes Management in Chronic Kidney Disease23 and considers that they should extend to all adults with CKD. We draw attention to the following statements:

[C8] WHY (guideline rationale): [KDIGO 2024 rationale, p.90] We also appreciate that different healthcare systems and regions will have variable access to such specialized services or teams, and thus availability may be an issue. 3.2.1 Avoiding use of tobacco products The Work Group concurs with the previous KDIGO recommendations to advise people with diabetes and CKD who use tobacco to quit using tobacco products23 and extends that advice to all people with CKD who use tobacco products to reduce the risk of associated premature mortality from CVD, as well as risk of respiratory diseases and cancer.437 Intensive nurse-led programs appear effective at supporting smoking abstinence and can be combined with pharmacological intervention (e.g., nicotine re

[C9] WHY (guideline rationale): [KDIGO 2024 rationale, p.92] BMI relates to levels of adiposity on a population scale (though imperfectly), and a BMI of over 25 kg/m2 in adults (i.e., overweight or obese) is associated with an increased risk of multiple chronic diseases including development of CKD.439,440 Such adiposityCKD associations appear to be causal.441,442 BMI can overestimate risk in people with high muscle mass,443 and risk for a given BMI may vary by ethnicity (with Asians being at higher risk of metabolic disorders at lower BMIs than Europeans).443,444 Nevertheless, it is important to provide people with CKD advice about their weight using BMI in conjunction with other information, including ethnicity, diet, comorbidity, physical activity

[C10] OTHER RETRIEVED GUIDELINE TEXT (not checked against this patient; use only as background): [KDIGO 2024 PP3.2.2.4, p.42] Physicians should consider advising/encouraging people with obesity and CKD to lose weight.

[C11] OTHER RETRIEVED GUIDELINE TEXT (not checked against this patient; use only as background): [KDIGO 2024 PP3.2.2.5, p.42] Encourage children with CKD to undertake physical activity aiming for World Health Organization (WHO)-advised levels (i.e., ≥60 minutes daily) and to achieve a healthy weight.

REFERENCE:
Child: Encourage at least 60 minutes of physical activity daily (WHO level) and a healthy weight (PP3.2.2.5). | Adult: Encourage physical activity compatible with cardiovascular health, tolerance and frailty, an optimal BMI, and not using tobacco (PP3.2.1).

ANSWER:
According to KDIGO 2024, people with CKD G3 should avoid sedentary behavior [KDIGO 2024 PP3.2.2.2]. They should also be advised to undertake moderate-intensity physical activity for a cumulative duration of at least 150 minutes per week, or to a level compatible with their cardiovascular and physical tolerance [KDIGO 2024 R3.2.2.1]. If the patient has a higher risk of falls, healthcare providers should provide advice on the intensity of physical activity and the type of exercises [KDIGO 2024 PP3.2.2.3].

---

### R190
QUESTION:
An adult with CKD stage 4 has hyperphosphataemia despite dietary measures. Which phosphate binder should be offered first?

CONTEXT (6 items):
[C1] NICE NG203 1.11.5 | 1.11 Hyperphosphataemia in people with CKD stage
Before starting phosphate binders for adults, children and young people with CKD stage 4 or 5, optimise: • diet (see recommendations 1.4.7 to 1.4.9 for adults) • dialysis, for people who are having this.

[C2] NICE NG203 | 1.11 Hyperphosphataemia in people with CKD stage > Why the committee made the 2021 recommendations
Therefore, before offering phosphate binders it is important to provide dietary advice and ensure people are on the dialysis regime that works best for them. The committee made a recommendation for research to address the lack of evidence in adults not on dialysis. Full details of the evidence and the committee's discussion are in evidence review L: use of phosphate binders.

[C3] NICE NG203 1.11.16 | 1.11 Hyperphosphataemia in people with CKD stage
If adults with CKD stage 4 or 5 remain hyperphosphataemic after taking the maximum dose recommended in the BNF (or the maximum dose they can tolerate if that is lower), of a calcium-based phosphate binder: • check they are taking it as prescribed • consider combining a calcium-based phosphate binder with a non-calciumbased phosphate binder.

[C4] NICE NG203 1.11.17 | 1.11 Hyperphosphataemia in people with CKD stage
For all adults who are taking more than 1 phosphate binder, titrate the dosage to achieve the best possible control of serum phosphate while keeping serum calcium levels below the upper normal limit.

[C5] NICE NG203 1.11.8 | 1.11 Hyperphosphataemia in people with CKD stage
If the person has problems taking the first phosphate binder offered, consider switching to the next recommended one (see recommendations 1.11.9 to 1.11.15).

[C6] NICE NG203 1.11.11 | 1.11 Hyperphosphataemia in people with CKD stage
For all children and young people who are taking more than 1 phosphate binder, titrate the dosage to achieve the best possible control of serum phosphate while keeping serum calcium levels below the upper normal limit.

REFERENCE:
Normal calcium and PTH: Offer calcium acetate (NICE 1.11.12). | Hypercalcaemia or low PTH (or calcium acetate not tolerated): Offer sevelamer carbonate instead (NICE 1.11.13).

ANSWER:
The passages do not provide specific recommendations for the first phosphate binder to be offered to an adult with CKD stage 4 and hyperphosphataemia despite dietary measures. The guidelines suggest optimizing diet and dialysis before starting phosphate binders, but do not specify which type of phosphate binder to use first.
