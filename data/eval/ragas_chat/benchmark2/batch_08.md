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

### R036
QUESTION:
A patient with type 2 diabetes and CKD is about to start an SGLT2 inhibitor. Can it be started routinely, according to UKKA 2023?
Clarifying question: Does the patient have active foot disease, including ulceration, infection, or ischaemia?
Clinician's answer: There is no increased risk of DKA.

CONTEXT (18 items):
[C1] WOULD APPLY DEPENDING ON UNKNOWN FACTS: [UKKA 2023 use.people_with_type_2_dm.1] grade 1A, p.3: start / offer: an SGLT2 inhibitor (established coronary disease)
met: diabetes_type = T2 ✓; kidney_transplant = False ✓; primary_kidney_disease ≠ ADPKD ✓
text: We recommend initiating SGLT-2 inhibition in people with chronic kidney disease and type 2 diabetes, irrespective of primary kidney disease, for any of the following 4 clinical scenarios: a) eGFR of 20–45 mL/min/1.73 m² b) eGFR of > 45 mL/min/1.73 m² and a urinary albumin-to-creatinine ratio (uACR) of ≥ 25 mg/mmol c) Symptomatic heart failure, irrespective of ejection fraction d) Established coronary disease [Footnote a: excludes people with polycystic kidney disease, type 1 diabetes, or a kidne
applies only if: ischemic_cvd = True (not known for this patient)

[C2] WOULD APPLY DEPENDING ON UNKNOWN FACTS: [UKKA 2023 use.people_with_type_2_dm.2] grade 2B, p.3: start / offer: an SGLT2 inhibitor (to modify cardiovascular risk and slow kidney function decline (eGFR > 45–60 mL/min/1.73 m²))
met: diabetes_type = T2 ✓
text: We suggest initiating SGLT-2 inhibition to modify cardiovascular risk and slow rate of kidney function decline in people with an eGFR > 45–60 mL/min/1.73 m² and a uACR of < 25 mg/mmol, recognising effects on glycaemic control will be limited
applies only if: eGFR > 45.0 mL/min/1.73m² AND uACR < 25.0 mg/mmol (not known for this patient)

[C3] WOULD APPLY DEPENDING ON UNKNOWN FACTS: [UKKA 2023 use.people_with_type_2_dm.3] grade 2B, p.3: start / offer: an SGLT2 inhibitor (consider initiating to slow progression)
met: diabetes_type = T2 ✓
text: We suggest clinicians consider initiating SGLT-2 inhibition in people with an eGFR below 20 mL/min/1.73 m² to slow progression of kidney disease
applies only if: eGFR < 20.0 mL/min/1.73m² (not known for this patient)

[C4] WOULD APPLY DEPENDING ON UNKNOWN FACTS: [UKKA 2023 implementation.acute_decompensated_heart_failure.1] grade 2B, p.5: start / offer: an SGLT2 inhibitor
met: applies to everyone with CKD
text: We suggest initiating SGLT-2 inhibition in people with CKD (eGFR ≥ 20 mL/min/1.73 m²) with acute decompensated heart failure
applies only if: eGFR ≥ 20.0 mL/min/1.73m² AND acute_decompensated_hf = True (not known for this patient)

[C5] DOES NOT APPLY TO THIS PATIENT (a stated fact rules it out): [UKKA 2023 use.people_without_dm.1] p.3: start / offer: an SGLT2 inhibitor
does not apply because: requires diabetes_type = none, but the patient has diabetes_type = T2
text: We recommend initiating SGLT-2 inhibition in people with chronic kidney disease, irrespective of primary kidney disease, for any of the following clinical scenarios: (a) eGFR of ≥ 20 mL/min/1.73 m² and a urinary albumin-to-creatinine ratio (uACR) of ≥ 25 mg/mmol (b) Symptomatic heart failure, irrespective of ejection fraction [Footnote a: excludes people with polycystic kidney disease, type 1 diab

[C6] DOES NOT APPLY TO THIS PATIENT (a stated fact rules it out): [UKKA 2023 implementation.people_with_or_without_dm_excluding_type_1.4] p.4: continue: an SGLT2 inhibitor (until the need for dialysis or kidney transplantation arises)
does not apply because: requires on_sglt2i = True, but the patient has on_sglt2i = no
text: We recommend that SGLT-2 inhibition can be continued until the need for dialysis or kidney transplantation arises

[C7] DOES NOT APPLY TO THIS PATIENT (a stated fact rules it out): [UKKA 2023 implementation.peripheral_vascular_disease_and_amputation_risk.1] p.4: avoid / do not use: an SGLT2 inhibitor (avoid initiation)
does not apply because: requires active_foot_disease = True, but the patient has active_foot_disease = no
text: We suggest avoiding initiation of SGLT-2 inhibitors in the presence of active foot disease (infection, ulceration and ischaemia) and withholding treatment in those who develop foot complications whilst taking an SGLT-2 inhibitor

[C8] DOES NOT APPLY TO THIS PATIENT (a stated fact rules it out): [UKKA 2023 implementation.urinary_tract_infection.1] p.5: temporarily withhold: an SGLT2 inhibitor (temporarily, while treating acute pyelonephritis or urosepsis (sick-day guidance))
does not apply because: requires on_sglt2i = True, but the patient has on_sglt2i = no
text: We recommend temporary discontinuation of SGLT-2 inhibitors when treating acute pyelonephritis or urosepsis (see sick-day guidance in Section 5a.1.2 of the supplementary appendix)

[C9] DOES NOT APPLY TO THIS PATIENT (a stated fact rules it out): [UKKA 2023 implementation.mycotic_genital_infections_and_fournier_s_gangrene.5] p.5: continue: an SGLT2 inhibitor (continue during treatment of mycotic genital infections)
does not apply because: requires on_sglt2i = True, but the patient has on_sglt2i = no
text: We suggest that SGLT-2 inhibitor therapy can be continued during the treatment of mycotic genital infections

[C10] DOES NOT APPLY TO THIS PATIENT (a stated fact rules it out): [UKKA 2023 implementation.acute_kidney_injury_hypovolaemia_and_potassium.5] p.4: temporarily withhold: an SGLT2 inhibitor (temporarily during acute illness (sick-day guidance))
does not apply because: requires on_sglt2i = True, but the patient has on_sglt2i = no
text: We recommend that SGLT-2 inhibitors are temporarily withheld during acute illness (see sick-day guidance in section 5a.1.2 of the supplementary appendix)

[C11] ASSUMPTIONS: kidney_transplant = False (assumed: exclusion in UKKA 2023 use.people_with_type_2_dm.1 (1A), p.3 not mentioned); primary_kidney_disease = other (assumed: exclusion in UKKA 2023 use.people_with_type_2_dm.1 (1A), p.3 not mentioned)

[C12] CAVEATS: stop: an SGLT2 inhibitor if pregnant = True — UKKA 2023 implementation.children_pregnancy_and_breastfeeding.2 (2D), p.5; avoid / do not use: an SGLT2 inhibitor (do not use in women who are breastfeeding) if sex = female and breastfeeding = True — UKKA 2023 implementation.children_pregnancy_and_breastfeeding.3 (2D), p.5

[C13] WHY (guideline rationale): [UKKA 2023 rationale, p.5] CREDENCE, DAPA-CKD and EMPA-KIDNEY have consistently shown that SGLT-2 inhibition significantly and importantly reduces the risk of progression of CKD in broad ranges of people with CKD, including in people with diabetic kidney disease and kidney disease of non-diabetic aetiology [1–4]. SGLT-2 inhibitors also reduce risk of acute kidney injury and cardiovascular disease [4, 5]. Participants were enrolled down to an estimated glomerular filtration rate (eGFR) of 20 mL/min/1.73 m² , and there is no evidence that the beneficial effects of SGLT-2 inhibition on kidney disease progression or cardiovascular risk are attenuated across the spectrum of eGFR studied [4]. In EMPA-KIDNEY, participants we

[C14] WHY (guideline rationale): [UKKA 2023 rationale, p.9] Clinical trials of SGLT-2 inhibition conducted in populations with CKD have continued SGLT-2 inhibition until the initiation of kidney replacement therapy, providing indirect evidence to support the use of this SGLT-2 inhibition in this population [1–3]. Furthermore, data from EMPA-KIDNEY indicates that the benefit of SGLT-2 inhibition in terms of progression of kidney disease is not attenuated in people with an eGFR < 20 mL/min/1.73 m² (Fig. 4). There is no suggestion from the data that kidney benefits of SGLT-2 inhibition begin to attenuate down to an eGFR of 15 mL/min/1.73 m² , and those with very low eGFR are at particularly high risk (Fig. 4). We outcome of EMPA-KIDNEY, by baseline eGFR

[C15] WHY (guideline rationale): [UKKA 2023 rationale, p.9] Meta-analysis of large randomised clinical trials of SGLT-2 inhibition indicates that cardiovascular benefits of SGLT-2 inhibition, particularly reducing the risk of cardiovascular death or hospitalisation for heart failure, are present irrespective of trial-level average eGFR [4]. The benefits of SGLT-2 inhibition in terms of reducing progression of kidney disease are also not modified by eGFR in individual trials [1–3]. eGFR slope analyses from heart failure and CKD trials consistently demonstrate reduced rates of kidney function decline among people treated with SGLT-2 inhibition, including those without significant albuminuria, as demonstrated in EMPA- KIDNEY (Fig. 3) [3, 8–12]. EMPEROR-

[C16] WHY (guideline rationale): [UKKA 2023 rationale, p.16] Multiple small-scale randomised controlled trials provide evidence that SGLT-2 inhibition is safe in a population presenting to hospital with acute decompensated heart failure (ADHF) [55–59]. Furthermore, the moderate-sized EMPULSE trial demonstrates that individuals treated with SGLT-2 inhibition for ADHF are more likely to yield clinical benefit than those treated with placebo [60]. Trials in ADHF enrolled people with eGFR > 15 mL/ min/1.73 m² , with the largest trial (EMPULSE) enrolling those with eGFR ≥ 20 mL/min/1.73 m² . More evidence from large, well-conducted randomised controlled trials (such as the DAPA ACT HF-TIMI 68 trial [61]) will provide more comprehensive evidence to support

[C17] OTHER RETRIEVED GUIDELINE TEXT (not checked against this patient; use only as background): [UKKA 2023 use.people_without_dm.1, p.3] We recommend initiating SGLT-2 inhibition in people with chronic kidney disease, irrespective of primary kidney disease, for any of the following clinical scenarios: (a) eGFR of ≥ 20 mL/min/1.73 m² and a urinary albumin-to-creatinine ratio (uACR) of ≥ 25 mg/mmol (b) Symptomatic heart failure, irrespective of ejection fraction [Footnote a: excludes people with polycystic kidney disease, type 1 diab

[C18] OTHER RETRIEVED GUIDELINE TEXT (not checked against this patient; use only as background): [UKKA 2023 implementation.people_with_or_without_dm_excluding_type_1.4, p.4] We recommend that SGLT-2 inhibition can be continued until the need for dialysis or kidney transplantation arises

REFERENCE:
It can be started, with advice on DKA symptoms and temporary withholding (DKA.5) and sick-day guidance (DKA.6).

ANSWER:
[UKKA 2023 use.people_with_type_2_dm.1] recommends starting an SGLT2 inhibitor in people with type 2 diabetes and chronic kidney disease, irrespective of the primary kidney disease, if the eGFR is 20–45 mL/min/1.73 m². Since the patient's eGFR is not specified, if the eGFR is 20–45 mL/min/1.73 m², the recommendation applies. [UKKA 2023 use.people_with_type_2_dm.2] suggests starting an SGLT2 inhibitor if the eGFR is > 45–60 mL/min/1.73 m² and the uACR is < 25 mg/mmol, but this does not apply as the eGFR and uACR are not known. [UKKA 2023 use.people_with_type_2_dm.3] suggests considering an SGLT2 inhibitor if the eGFR is < 20 mL/min/1.73 m², but this does not apply as the eGFR is not known. Since the patient's eGFR is not specified, the recommendation from [UKKA 2023 use.people_with_type_2_dm.1] applies if the eGFR is 20–45 mL/min/1.73 m².

---

### R037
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
[KDIGO 2024 PP4.1.3] advises to avoid or do not use nephrotoxic drugs, including over-the-counter medicines and dietary or herbal remedies that may be harmful for people with CKD. [KDIGO 2024 PP4.1.1] emphasizes the need to consider the benefits versus potential harms when prescribing potentially nephrotoxic medications. If the patient has any specific over-the-counter medicines or herbal remedies, these should be reviewed and limited as necessary. If the patient is already taking such medications, the benefits versus potential harms should be reassessed.

---

### R038
QUESTION:
A 12-year-old with CKD and no diabetes. Should an ACE inhibitor or ARB be started, and does the child need specialist referral?

CONTEXT (25 items):
[C1] WOULD APPLY DEPENDING ON UNKNOWN FACTS: [NICE NG203 1.6.6] grade [2021], p.32: start / offer: an ACE inhibitor or ARB (titrated to the highest licensed dose tolerated (source text says 'mg/mol', read as mg/mmol))
met: age_group = child ✓; diabetes_type = none ✓
text: For children and young people with CKD but without diabetes: • offer an ARB or an ACE inhibitor (titrated to the highest licensed dose that they can tolerate) if ACR is 70 mg/mol or more • monitor in line with recommendations 1.3.1 and 1.3.2 if ACR is above 30 mg/ mmol but below 70 mg/mmol; consider discussing with a nephrologist if eGFR declines or ACR increases.
applies only if: uACR ≥ 70.0 mg/mmol (not known for this patient)

[C2] WOULD APPLY DEPENDING ON UNKNOWN FACTS: [KDIGO 2024 PP5.1.2] grade n/a, p.51: refer for: referral to nephrology (any sustained decrease in eGFR)
met: age_group = child ✓
text: Refer children and adolescents to specialist kidney care services in the following circumstances: • an ACR of 30 mg/g (3 mg/mmol) or a PCR of 200 mg/g (20 mg/mmol) or more, confirmed on a repeat first morning void sample, when well and not during menstruation, • persistent hematuria, • any sustained decrease in eGFR, • hypertension, • kidney outflow obstruction or anomalies of the kidney and urinary tract, • known or suspected CKD, or • recurrent urinary tract infection.
applies only if: egfr_rapid_decline = True (not known for this patient)

[C3] WOULD APPLY DEPENDING ON UNKNOWN FACTS: [NICE NG203 1.5.6] grade [2021], p.26: refer for: referral to nephrology (specialist assessment for suspected renal artery stenosis)
met: age_group = child ✓
text: Refer children and young people with CKD for specialist assessment if they have any of the following: • an ACR of 3 mg/mmol or more, confirmed on a repeat early morning urine sample • haematuria • any decrease in eGFR • hypertension • known or suspected rare or genetic causes of CKD • suspected renal artery stenosis • renal outflow obstruction.
applies only if: renal_artery_stenosis_suspected = True (not known for this patient)

[C4] WOULD APPLY DEPENDING ON UNKNOWN FACTS: [KDIGO 2024 R3.6.2] grade 2C, p.43: start / offer: an ACE inhibitor or ARB (ACEi or ARB)
met: diabetes_type = none ✓
text: We suggest starting RASi (ACEi or ARB) for people with CKD and moderately increased albuminuria (G1–G4, A2) without diabetes (2C).
applies only if: ckd_g_category in ['G1', 'G2', 'G3a', 'G3b', 'G4'] AND uacr_a_category = A2 (not known for this patient)

[C5] WOULD APPLY DEPENDING ON UNKNOWN FACTS: [KDIGO 2024 R3.6.1] grade 1B, p.43: start / offer: an ACE inhibitor or ARB (ACEi or ARB)
met: diabetes_type = none ✓
text: We recommend starting renin-angiotensin-system inhibitors (RASi) (angiotensin-converting enzyme inhibitor [ACEi] or angiotensin II receptor blocker [ARB]) for people with CKD and severely increased albuminuria (G1–G4, A3) without diabetes (1B).
applies only if: ckd_g_category in ['G1', 'G2', 'G3a', 'G3b', 'G4'] AND uacr_a_category = A3 (not known for this patient)

[C6] WOULD APPLY DEPENDING ON UNKNOWN FACTS: [KDIGO 2024 PP2.2.1] grade n/a, p.41: refer for: referral to nephrology (5-year kidney failure risk 3–5% can be used, in addition to eGFR/ACR criteria)
met: applies to everyone with CKD
text: A 5-year kidney failure risk of 3%–5% can be used to determine need for nephrology referral in addition to criteria based on eGFR or urine ACR, and other clinical considerations.
applies only if: kfre_5yr ≥ 3.0 % (not known for this patient)

[C7] WOULD APPLY DEPENDING ON UNKNOWN FACTS: [ADA 2025 11.10] grade B, p.3: refer for: referral to nephrology (refer)
met: applies to everyone with CKD
text: Refer to a nephrologist for uncertainty about the etiology of kidney disease, difficult management issues, and rapidly progressing kidney disease.
applies only if: egfr_rapid_decline = True (not known for this patient)

[C8] WOULD APPLY DEPENDING ON UNKNOWN FACTS: [ADA 2025 11.9] grade A, p.2: refer for: referral to nephrology
met: applies to everyone with CKD
text: Individuals should be referred for evaluation by a nephrologist if they have continuously increasing urinary albumin levels and/or continuously decreasing eGFR and/or if the eGFR is <30 mL/min/1.73 m².
applies only if: uacr_increasing = True (not known for this patient)

[C9] DOES NOT APPLY TO THIS PATIENT (a stated fact rules it out): [NICE NG203 1.6.8] p.33: refer for: referral to nephrology (for nephrology assessment)
does not apply because: requires age_group = adult, but the patient has age = 12 years
text: For adults with CKD but without diabetes: • refer for nephrology assessment and offer an ARB or an ACE inhibitor (titrated to the highest licensed dose that they can tolerate), if ACR is 70 mg/ mmol or more • monitor in line with recommendations 1.3.1 and 1.3.2 if ACR is above 30 but below 70 mg/mmol; consider discussing with a nephrologist if eGFR declines or ACR increases.

[C10] DOES NOT APPLY TO THIS PATIENT (a stated fact rules it out): [NICE NG203 1.6.8] p.33: start / offer: an ACE inhibitor or ARB (titrated to highest tolerated licensed dose)
does not apply because: requires age_group = adult, but the patient has age = 12 years
text: For adults with CKD but without diabetes: • refer for nephrology assessment and offer an ARB or an ACE inhibitor (titrated to the highest licensed dose that they can tolerate), if ACR is 70 mg/ mmol or more • monitor in line with recommendations 1.3.1 and 1.3.2 if ACR is above 30 but below 70 mg/mmol; consider discussing with a nephrologist if eGFR declines or ACR increases.

[C11] DOES NOT APPLY TO THIS PATIENT (a stated fact rules it out): [NICE NG203 1.6.5] p.32: start / offer: an ACE inhibitor or ARB (titrated to highest licensed dose tolerated)
does not apply because: requires has_diabetes = True, but the patient has diabetes_type = none
text: For children and young people with CKD and diabetes (type 1 or type 2), offer an ARB or an ACE inhibitor (titrated to the highest licensed dose that they can tolerate) if ACR is 3 mg/mmol or more.

[C12] DOES NOT APPLY TO THIS PATIENT (a stated fact rules it out): [NICE NG203 1.6.21] p.37: reduce the dose of: an ACE inhibitor or ARB (reduce RAS antagonist to a previously tolerated lower dose if no other cause is found)
does not apply because: requires age_group = adult, but the patient has age = 12 years
text: If an adult's eGFR change is 25% or more, or the change in serum creatinine is 30% or more: • investigate other causes of a deterioration in kidney function, such as volume depletion or concurrent medication (for example, NSAIDs) • if no other cause for the deterioration in kidney function is found, stop the renin–angiotensin system antagonist or reduce the dose to a previously tolerated lower dos

[C13] DOES NOT APPLY TO THIS PATIENT (a stated fact rules it out): [NICE NG203 1.6.15] p.37: avoid / do not use: an ACE inhibitor or ARB (do not routinely START if pretreatment potassium > 5.0 mmol/L (applies before treatment, not to people already taking one))
does not apply because: requires age_group = adult, but the patient has age = 12 years
text: Do not routinely offer a renin–angiotensin system antagonist to adults with CKD if their pretreatment serum potassium concentration is greater than 5.0 mmol/litre.

[C14] DOES NOT APPLY TO THIS PATIENT (a stated fact rules it out): [NICE NG203 1.6.18] p.37: stop: an ACE inhibitor or ARB (after other hyperkalaemia-promoting medicines have been stopped)
does not apply because: requires age_group = adult, but the patient has age = 12 years
text: Stop renin–angiotensin system antagonists in adults if the serum potassium concentration increases to 6.0 mmol/litre or more and other medicines known to promote hyperkalaemia have been discontinued.

[C15] APPLIES ONLY IF (a condition that cannot be checked from the facts): [KDIGO 2024 PP5.1.2] grade n/a, p.51: refer for: referral to nephrology (PCR ≥200 mg/g confirmed on repeat first morning void sample when well and not during menstruation)
met: age_group = child ✓
text: Refer children and adolescents to specialist kidney care services in the following circumstances: • an ACR of 30 mg/g (3 mg/mmol) or a PCR of 200 mg/g (20 mg/mmol) or more, confirmed on a repeat first morning void sample, when well and not during menstruation, • persistent hematuria, • any sustained decrease in eGFR, • hypertension, • kidney outflow obstruction or anomalies of the kidney and urinary tract, • known or suspected CKD, or • recurrent urinary tract infection.
only if: PCR ≥200 mg/g confirmed on repeat first morning void sample when well and not during menstruation

[C16] APPLIES ONLY IF (a condition that cannot be checked from the facts): [UKKA 2023 implementation.people_with_or_without_dm_excluding_type_1.2] grade 1A, p.4: start / offer: an ACE inhibitor or ARB (single agent RAS blockade in combination with SGLT-2 inhibition, wherever indicated and tolerated)
met: diabetes_type ≠ T1 ✓
text: We recommend using clinically appropriate single agent renin-angiotensin-system (RAS) blockade in combination with SGLT-2 inhibition, wherever RAS blockade is indicated and tolerated
only if: RAS blockade indicated and tolerated (used with an SGLT2i)

[C17] APPLIES ONLY IF (a condition that cannot be checked from the facts): [ADA 2025 11.10] grade B, p.3: refer for: referral to nephrology (refer for uncertainty about etiology of kidney disease or difficult management issues)
met: applies to everyone with CKD
text: Refer to a nephrologist for uncertainty about the etiology of kidney disease, difficult management issues, and rapidly progressing kidney disease.
only if: uncertainty about the etiology of kidney disease or difficult management issues

[C18] APPLIES ONLY IF (a condition that cannot be checked from the facts): [NICE NG203 1.5.7] grade [2021], p.26: refer for: referral to nephrology (discuss management with a specialist by letter, email, telephone or virtual meeting)
met: applies to everyone with CKD
text: Consider discussing management with a specialist by letter, email, telephone, or virtual meeting, if there are concerns but the person with CKD does not need to see a specialist.
only if: clinical concerns present without meeting criteria for in-person specialist review

[C19] APPLIES ONLY IF (a condition that cannot be checked from the facts): [NICE NG203 1.5.6] grade [2021], p.26: refer for: referral to nephrology (specialist assessment for any decrease in eGFR)
met: age_group = child ✓
text: Refer children and young people with CKD for specialist assessment if they have any of the following: • an ACR of 3 mg/mmol or more, confirmed on a repeat early morning urine sample • haematuria • any decrease in eGFR • hypertension • known or suspected rare or genetic causes of CKD • suspected renal artery stenosis • renal outflow obstruction.
only if: any decrease in eGFR

[C20] CAVEATS: avoid / do not use: an ACE inhibitor or ARB (avoid antihypertensives harmful in pregnancy; switch before conception) if childbearing_potential = True and reliable_contraception = False — ADA 2025 11.6 (B), p.2; stop: an ACE inhibitor or ARB (consider discontinuing) if on_rasi = True and symptomatic_hypotension = True — KDIGO 2024 PP3.6.5, p.44; reduce the dose of: an ACE inhibitor or ARB (consider reducing the dose) if on_rasi = True and hyperkalemia_uncontrolled = True — KDIGO 2024 PP3.6.5, p.44

[C21] WHY (guideline rationale): [NICE NG203 rationale, p.35] The interventions recommended are intended to improve a range of outcomes, including rates of progression to end-stage renal disease. There was evidence for adults, but not for children and young people. Paediatric experts on the committee agreed that the evidence for adults was also applicable to children and young people. Therefore, the committee did not make separate recommendations for different age groups. The evidence for adults covered people with proteinuria or albuminuria, and included people with diabetes. This allowed the committee to make separate recommendations for people with and without diabetes. In the committee's experience, many people with diabetes and CKD are frail, or a

[C22] WHY (guideline rationale): [NICE NG203 rationale, p.35] For people with type 2 diabetes, ARBs reduced the risk of end-stage renal disease and heart failure. The committee also recommended ACE inhibitors because the evidence did not show a clear difference between ACE inhibitors and ARBs on the following outcomes: • adverse events (hypotension) • hospitalisation. There was no evidence comparing ACE inhibitors with placebo in people with type 2 diabetes. The evidence for people without diabetes did show that ACE inhibitors reduced the risk of end-stage renal disease, compared with placebo. The committee used this evidence to make the recommendation for people with diabetes. Full details of the evidence and the committee's discussion are in evidence

[C23] WHY (guideline rationale): [ADA 2025 rationale, p.10] Health care professionals should consider referral to a nephrologist if the individual with diabetes has continuously rising UACR levels and/or continuously declining eGFR, if there is uncertainty about the etiology of kidney disease, for difficult management issues (anemia, secondary hyperparathyroidism, significant increases in albuminuria despite good blood pressure management, metabolic bone disease, resistant hypertension, or electrolyte disturbances), or when there is advanced kidney disease (eGFR <30 mL/min/1.73 m² ) requiring discussion of renal replacement therapy for ESKD (1). The threshold for referral may vary depending on the frequency with which a health care professional encou

[C24] WHY (guideline rationale): [KDIGO 2024 rationale, p.86] Pediatric considerations. Work from the CKiD group (2015) provides a risk calculator for disease progression, using age, sex, glomerular versus nonglomerular disease, eGFR, hypertension and laboratory parameters (calculator available at https://www. Figure 15 | Transition from an estimated glomerular filtration rate (eGFR)-based to a risk-based approach to chronic kidney disease care. KF, kidney failure.

[C25] OTHER RETRIEVED GUIDELINE TEXT (not checked against this patient; use only as background): [NICE NG203 1.6.5, p.32] For children and young people with CKD and diabetes (type 1 or type 2), offer an ARB or an ACE inhibitor (titrated to the highest licensed dose that they can tolerate) if ACR is 3 mg/mmol or more.

REFERENCE:
ACR >= 70 mg/mmol: Offer an ARB or ACE inhibitor titrated to the highest tolerated dose (NICE 1.6.6) and refer for specialist assessment (NICE 1.5.6). | ACR 30–70 mg/mmol: Do not start; monitor and consider discussing with a nephrologist (NICE 1.6.6). Refer for specialist assessment, since ACR is 3 mg/mmol or more (NICE 1.5.6).

ANSWER:
For a 12-year-old with CKD and no diabetes, the guidelines recommend starting an ACE inhibitor or ARB (titrated to the highest licensed dose tolerated) if the urine albumin-to-creatinine ratio (uACR) is 70 mg/mmol or more [NICE NG203 2021, p.32]. If the uACR is between 30 and 70 mg/mmol, monitoring is advised. Referral to a nephrologist is recommended if there is any sustained decrease in eGFR [KDIGO 2024, p.51]. If the uACR is increasing or if there is uncertainty about the etiology of kidney disease, referral to a nephrologist is also advised [ADA 2025, p.3].

---

### R039
QUESTION:
A 79-year-old with CKD G5 (eGFR 11) tells you he does not want dialysis or a transplant. What does KDIGO 2024 advise?

CONTEXT (0 items):
(no context)

REFERENCE:
Make sure he has been informed about the options for kidney replacement therapy and comprehensive conservative care, and support comprehensive conservative management as an option since he chooses not to pursue KRT.

ANSWER:
Insufficient evidence from the provided guidelines addresses the specific advice for a 79-year-old with CKD G5 who declines dialysis or transplant. KDIGO 2024, NICE NG203, ADA Standards of Care 2024 and 2025, and the UK Kidney Association 2023 SGLT2 inhibitor guideline do not provide detailed recommendations for end-of-life care preferences in this specific scenario.

---

### R040
QUESTION:
Should an adult with CKD G3b be given vitamin D supplements to protect against CKD–mineral and bone disorder?

CONTEXT (6 items):
[C1] NICE NG203 1.12.4 | 1.12 Other complications in adults
Do not routinely offer vitamin D supplementation to manage or prevent CKD–mineral and bone disorders.

[C2] NICE NG203 1.12.6 | 1.12 Other complications in adults
If vitamin D deficiency has been corrected and symptoms of CKD–mineral and bone disorders persist, offer alfacalcidol (1-alpha-hydroxycholecalciferol) or calcitriol (1-25-dihydroxycholecalciferol) to people with a GFR of less than 30 ml/ min/1.73 m² (GFR category G4 or G5).

[C3] NICE NG203 1.12.5 | 1.12 Other complications in adults
Offer colecalciferol or ergocalciferol to treat vitamin D deficiency in people with CKD and vitamin D deficiency.

[C4] KDIGO 2024 | 3.11.5 Dietary considerations > Special considerations
Low-phosphorus diets and binders are used to help lower serum phosphate to reduce the long-term complications of CKD-MBD, although more research is needed to fully understand the disease-modifying impact of these interventions.605 Similarly, despite evidence suggesting no benefit on clinical outcomes,606 vitamin D replacement and calcimimetics to control PTH levels and to maintain calcium within the normal range are also common strategies. For recommendations regarding selection and dosing with specific therapeutic agents and research, please see the KDIGO 2017 Clinical Practice Guideline Update for the Diagnosis, Evaluation, Prevention, and Treatment of Chronic Kidney Disease–Mineral and Bone Disorder (CKD-MBD).20

[C5] KDIGO 2024 R3.3.1.1 | 3.3.1 Protein intake
We suggest maintaining a protein intake of 0.8 g/kg body weight/d in adults with CKD G3–G5 (2C).

[C6] KDIGO 2024 | 3.11.5 Dietary considerations > Special considerations
Reproduced from American Journal of Kidney Diseases, volume 73, issue 2, Inker LA, Grams ME, Levey AS, et al. Relationship of estimated GFR and albuminuria to concurrent laboratory abnormalities: an individual participant data meta-analysis in a Global Consortium, 3.13 CKD-Mineral Bone Disorder (CKD-MBD) The Work Group highlights the KDIGO 2017 Clinical Practice Guideline Update for the Diagnosis, Evaluation, Prevention, and Treatment of Chronic Kidney Disease–Mineral and Bone Disorder (CKD-MBD).20 Please refer to this publication for specific recommendations, selection, dosing of specific therapeutic agents, and research recommendations. Changes in bone mineral metabolism and alterations in calcium and phosphate homeostasis occur early in the course of CKD and progress as eGFR declines (Figure 35541). These are detectable as abnormalities of serum calcium, phosphate, vitamin D metabolites, and circulating hormones (i.e., parathyroid hormone [PTH] and fibroblast growth factor23). These changes are grouped under the umbrella term CKD-MBD, which also includes renal osteodystrophy and Table 29 | Variation of laboratory values in a large population databasea by age group, sex, and eGFR; hemoglobin, g/dl, mean GFR category (ml/min per 1.73 m²) Measure, mean (SD) Age (yr) eGFR, estimated glomerular filtration rate; GFR, glomerular filtration rate. Data from the Optum Labs Data Warehouse, a longitudinal, real-world data asset with deidentified administrative claims and electronic health record data.

REFERENCE:
Vitamin D deficient: Offer colecalciferol or ergocalciferol to treat the deficiency (NICE 1.12.5). | Not deficient: Do not routinely offer vitamin D supplementation to manage or prevent CKD–MBD (NICE 1.12.4).

ANSWER:
The provided guidelines do not directly address whether vitamin D supplements should be given to adults with CKD G3b to protect against CKD–mineral and bone disorder. [NICE NG203 1.12.4] explicitly states not to routinely offer vitamin D supplementation for this purpose, but [KDIGO 2024 rationale] mentions that the evidence for vitamin D replacement is not fully established. More specific recommendations are suggested to be found in the KDIGO 2017 Clinical Practice Guideline Update for CKD-MBD, but this information is not included in the provided passages.
