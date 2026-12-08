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

### R131
QUESTION:
How much physical activity should a person with CKD G3 be encouraged to do, according to KDIGO 2024?

CONTEXT (6 items):
[C1] KDIGO 2024 | 3.2.2 Physical activity and optimum weight
The Work Group concurs with all the recommendation and practice points relating to physical activity from the KDIGO 2022 Clinical Practice Guideline for Diabetes Management in Chronic Kidney Disease23 and considers that they should extend to all adults with CKD. We draw attention to the following statements:

[C2] KDIGO 2024 R3.2.2.1 | 3.2.2 Physical activity and optimum weight
We recommend that people with CKD be advised to undertake moderate-intensity physical activity for a cumulative duration of at least 150 minutes per week, or to a level compatible with their cardiovascular and physical tolerance (1D).

[C3] KDIGO 2024 PP3.2.2.2 | 3.2.2 Physical activity and optimum weight
People with CKD should be advised to avoid sedentary behavior.

[C4] KDIGO 2024 PP3.2.2.4 | 3.2.2 Physical activity and optimum weight
Physicians should consider advising/encouraging people with obesity and CKD to lose weight.

[C5] KDIGO 2024 PP3.2.2.5 | 3.2.2 Physical activity and optimum weight
Encourage children with CKD to undertake physical activity aiming for World Health Organization (WHO)-advised levels (i.e., ≥60 minutes daily) and to achieve a healthy weight.

[C6] KDIGO 2024 R3.3.1.1 | 3.3.1 Protein intake
We suggest maintaining a protein intake of 0.8 g/kg body weight/d in adults with CKD G3–G5 (2C).

REFERENCE:
Child: Encourage at least 60 minutes of physical activity daily (WHO level) and a healthy weight (PP3.2.2.5). | Adult: Encourage physical activity compatible with cardiovascular health, tolerance and frailty, an optimal BMI, and not using tobacco (PP3.2.1).

ANSWER:
According to KDIGO 2024, a person with CKD G3 should be encouraged to undertake moderate-intensity physical activity for a cumulative duration of at least 150 minutes per week, or to a level compatible with their cardiovascular and physical tolerance. Sedentary behavior should be avoided, and weight management should be considered.

---

### R132
QUESTION:
An adult with CKD G4 (eGFR 22) had vitamin D deficiency, which has now been corrected, but symptoms of CKD–mineral and bone disorder persist. According to NICE NG203, what should be offered and what monitoring is needed?

CONTEXT (18 items):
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

[C5] WOULD APPLY DEPENDING ON UNKNOWN FACTS: [NICE NG203 1.1.25] grade [2021], p.15: monitor: monitoring eGFR and ACR (for at least 3 years after AKI (longer if AKI stage 3), even if eGFR has returned to baseline)
met: applies to everyone with CKD
text: Monitor adults, children and young people for the development or progression of CKD for at least 3 years after acute kidney injury (longer for people with acute kidney injury stage 3) even if eGFR has returned to baseline.
applies only if: aki_history = True (not known for this patient)

[C6] DOES NOT APPLY TO THIS PATIENT (a stated fact rules it out): [NICE NG203 1.12.1] p.65: avoid / do not use: bone-mineral tests (calcium, phosphate, PTH, vitamin D) (do not routinely measure calcium, phosphate, parathyroid hormone and vitamin D levels)
does not apply because: requires eGFR ≥ 30.0 mL/min/1.73m², but the patient has eGFR = 22 mL/min/1.73m²; requires ckd_g_category in ['G1', 'G2', 'G3a', 'G3b'], but the patient has eGFR = 22 mL/min/1.73m²
text: Do not routinely measure calcium, phosphate, parathyroid hormone and vitamin D levels in adults with a GFR of 30 ml/min/1.73 m² or more (GFR category G1, G2 or G3).

[C7] DOES NOT APPLY TO THIS PATIENT (a stated fact rules it out): [NICE NG203 1.6.6] p.32: monitor: monitoring eGFR and ACR (per 1.3.1/1.3.2; consider discussing with a nephrologist if eGFR declines or ACR increases)
does not apply because: requires age_group = child, but the patient has age not stated
text: For children and young people with CKD but without diabetes: • offer an ARB or an ACE inhibitor (titrated to the highest licensed dose that they can tolerate) if ACR is 70 mg/mol or more • monitor in line with recommendations 1.3.1 and 1.3.2 if ACR is above 30 mg/ mmol but below 70 mg/mmol; consider discussing with a nephrologist if eGFR declines or ACR increases.

[C8] DOES NOT APPLY TO THIS PATIENT (a stated fact rules it out): [NICE NG203 1.12.5] p.66: start / offer: vitamin D supplements (colecalciferol or ergocalciferol)
does not apply because: requires vitamin_d_deficiency = True, but the patient has vitamin_d_deficiency = no
text: Offer colecalciferol or ergocalciferol to treat vitamin D deficiency in people with CKD and vitamin D deficiency.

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

[C15] WHY (guideline rationale): [NICE NG203 rationale, p.15] For children and young people, the evidence showed that acute kidney injury and solitary functioning kidney were clinically significant risk factors for developing CKD. The committee highlighted that solitary functioning kidney was not due to kidney donation but to nephrectomy secondary to congenital anomalies of the kidney and urinary tract or to a lack of a kidney at birth or a non-functioning kidney. The committee highlighted that there were other important risk factors for developing CKD in children and young people, but that no evidence was found for these. Based on their clinical knowledge and experience, they added 'gout' as a risk factor for adults and 'low birth weight' as a risk fa

[C16] WHY (guideline rationale): [NICE NG203 rationale, p.35] The interventions recommended are intended to improve a range of outcomes, including rates of progression to end-stage renal disease. There was evidence for adults, but not for children and young people. Paediatric experts on the committee agreed that the evidence for adults was also applicable to children and young people. Therefore, the committee did not make separate recommendations for different age groups. The evidence for adults covered people with proteinuria or albuminuria, and included people with diabetes. This allowed the committee to make separate recommendations for people with and without diabetes. In the committee's experience, many people with diabetes and CKD are frail, or a

[C17] OTHER RETRIEVED GUIDELINE TEXT (not checked against this patient; use only as background): [NICE NG203 1.12.6, p.66] If vitamin D deficiency has been corrected and symptoms of CKD–mineral and bone disorders persist, offer alfacalcidol (1-alpha-hydroxycholecalciferol) or calcitriol (1-25-dihydroxycholecalciferol) to people with a GFR of less than 30 ml/ min/1.73 m² (GFR category G4 or G5).

[C18] OTHER RETRIEVED GUIDELINE TEXT (not checked against this patient; use only as background): [NICE NG203 1.12.5, p.66] Offer colecalciferol or ergocalciferol to treat vitamin D deficiency in people with CKD and vitamin D deficiency.

REFERENCE:
Offer alfacalcidol or calcitriol (GFR below 30, deficiency corrected, symptoms persisting), and monitor serum calcium and phosphate while the person takes it.

ANSWER:
[NICE NG203 1.12.2] recommends testing with bone-mineral tests (calcium, phosphate, PTH, vitamin D) to assess serum calcium, phosphate, and parathyroid hormone concentrations in adults with a GFR of less than 30 ml/min/1.73 m² (GFR category G4 or G5). [NICE NG203 1.11.18] advises monitoring serum phosphate control at every routine clinical review. [NICE NG203 1.12.4] states that vitamin D supplements should not be routinely offered to manage or prevent CKD-mineral and bone disorders. If vitamin D deficiency has been corrected and symptoms persist, [NICE NG203 1.12.6] suggests offering alfacalcidol or calcitriol, but this does not apply to this patient as the symptoms persist and vitamin D deficiency has been corrected. Therefore, monitoring and assessing the patient's bone-mineral status is recommended.

---

### R133
QUESTION:
A patient with type 2 diabetes and CKD is about to start an SGLT2 inhibitor. Can it be started routinely, according to UKKA 2023?

CONTEXT (15 items):
[C1] APPLIES TO THIS CASE: [UKKA 2023 use.people_with_type_2_dm.3] grade 2B, p.3: start / offer: an SGLT2 inhibitor (consider initiating to slow progression)
met: diabetes_type = T2 ✓; eGFR < 20.0 mL/min/1.73m² ✓
text: We suggest clinicians consider initiating SGLT-2 inhibition in people with an eGFR below 20 mL/min/1.73 m² to slow progression of kidney disease

[C2] WOULD APPLY DEPENDING ON UNKNOWN FACTS: [UKKA 2023 use.people_with_type_2_dm.1] grade 1A, p.3: start / offer: an SGLT2 inhibitor (established coronary disease)
met: diabetes_type = T2 ✓; primary_kidney_disease ≠ ADPKD ✓
text: We recommend initiating SGLT-2 inhibition in people with chronic kidney disease and type 2 diabetes, irrespective of primary kidney disease, for any of the following 4 clinical scenarios: a) eGFR of 20–45 mL/min/1.73 m² b) eGFR of > 45 mL/min/1.73 m² and a urinary albumin-to-creatinine ratio (uACR) of ≥ 25 mg/mmol c) Symptomatic heart failure, irrespective of ejection fraction d) Established coronary disease [Footnote a: excludes people with polycystic kidney disease, type 1 diabetes, or a kidne
applies only if: ischemic_cvd = True AND kidney_transplant = False (not known for this patient)

[C3] WOULD APPLY DEPENDING ON UNKNOWN FACTS: [UKKA 2023 implementation.people_with_or_without_dm_excluding_type_1.4] grade 1A, p.4: continue: an SGLT2 inhibitor (until the need for dialysis or kidney transplantation arises)
met: diabetes_type ≠ T1 ✓
text: We recommend that SGLT-2 inhibition can be continued until the need for dialysis or kidney transplantation arises
applies only if: on_sglt2i = True AND dialysis = False AND kidney_transplant = False (not known for this patient)

[C4] DOES NOT APPLY TO THIS PATIENT (a stated fact rules it out): [UKKA 2023 use.people_without_dm.1] p.3: start / offer: an SGLT2 inhibitor
does not apply because: requires diabetes_type = none, but the patient has diabetes_type = T2; requires eGFR ≥ 20.0 mL/min/1.73m², but the patient has eGFR not stated
text: We recommend initiating SGLT-2 inhibition in people with chronic kidney disease, irrespective of primary kidney disease, for any of the following clinical scenarios: (a) eGFR of ≥ 20 mL/min/1.73 m² and a urinary albumin-to-creatinine ratio (uACR) of ≥ 25 mg/mmol (b) Symptomatic heart failure, irrespective of ejection fraction [Footnote a: excludes people with polycystic kidney disease, type 1 diab

[C5] DOES NOT APPLY TO THIS PATIENT (a stated fact rules it out): [UKKA 2023 use.people_with_type_2_dm.2] p.3: start / offer: an SGLT2 inhibitor (to modify cardiovascular risk and slow kidney function decline (eGFR > 45–60 mL/min/1.73 m²))
does not apply because: requires eGFR > 45.0 mL/min/1.73m², but the patient has eGFR not stated
text: We suggest initiating SGLT-2 inhibition to modify cardiovascular risk and slow rate of kidney function decline in people with an eGFR > 45–60 mL/min/1.73 m² and a uACR of < 25 mg/mmol, recognising effects on glycaemic control will be limited

[C6] DOES NOT APPLY TO THIS PATIENT (a stated fact rules it out): [UKKA 2023 use.people_without_dm.3] p.3: start / offer: an SGLT2 inhibitor (to slow progression of kidney disease)
does not apply because: requires diabetes_type = none, but the patient has diabetes_type = T2
text: We suggest clinicians consider initiating SGLT-2 inhibition in people with an eGFR below 20 mL/min/1.73 m² to slow progression of kidney disease

[C7] DOES NOT APPLY TO THIS PATIENT (a stated fact rules it out): [UKKA 2023 use.people_without_dm.2] p.3: start / offer: an SGLT2 inhibitor (to slow rate of kidney function decline)
does not apply because: requires diabetes_type = none, but the patient has diabetes_type = T2; requires eGFR between 20.0–45.0 mL/min/1.73m², but the patient has eGFR not stated
text: We recommend initiating SGLT-2 inhibition to slow rate of kidney function decline in people with an eGFR of 20–45 mL/min/1.73 m² and a uACR of < 25 mg/mmol [Footnote b: urinary protein-to-creatinine ratio of 35 mg/mmol can be considered equivalent]

[C8] DOES NOT APPLY TO THIS PATIENT (a stated fact rules it out): [UKKA 2023 implementation.acute_decompensated_heart_failure.1] p.5: start / offer: an SGLT2 inhibitor
does not apply because: requires eGFR ≥ 20.0 mL/min/1.73m², but the patient has eGFR not stated
text: We suggest initiating SGLT-2 inhibition in people with CKD (eGFR ≥ 20 mL/min/1.73 m²) with acute decompensated heart failure

[C9] ASSUMPTIONS: primary_kidney_disease = other (assumed: exclusion in UKKA 2023 use.people_with_type_2_dm.1 (1A), p.3 not mentioned)

[C10] CAVEATS: stop: an SGLT2 inhibitor if pregnant = True — UKKA 2023 implementation.children_pregnancy_and_breastfeeding.2 (2D), p.5; temporarily withhold: an SGLT2 inhibitor (temporarily, while treating acute pyelonephritis or urosepsis (sick-day guidance)) if on_sglt2i = True and acute_illness = True — UKKA 2023 implementation.urinary_tract_infection.1 (1C), p.5; avoid / do not use: an SGLT2 inhibitor (do not use in women who are breastfeeding) if sex = female and breastfeeding = True — UKKA 2023 implementation.children_pregnancy_and_breastfeeding.3 (2D), p.5; temporarily withhold: an SGLT2 inhibitor (temporarily during acute illness (sick-day guidance)) if on_sglt2i = True and acute_illness = True — UKKA 2023 implementation.acute_kidney_injury_hypovolaemia_and_potassium.5 (1C), p.4; stop: an SGLT2 inhibitor if dka_episode = True and on_sglt2i = True — UKKA 2023 implementation.diabetic_ketoacidosis.3 (1A), p.4

[C11] WHY (guideline rationale): [UKKA 2023 rationale, p.9] Clinical trials of SGLT-2 inhibition conducted in populations with CKD have continued SGLT-2 inhibition until the initiation of kidney replacement therapy, providing indirect evidence to support the use of this SGLT-2 inhibition in this population [1–3]. Furthermore, data from EMPA-KIDNEY indicates that the benefit of SGLT-2 inhibition in terms of progression of kidney disease is not attenuated in people with an eGFR < 20 mL/min/1.73 m² (Fig. 4). There is no suggestion from the data that kidney benefits of SGLT-2 inhibition begin to attenuate down to an eGFR of 15 mL/min/1.73 m² , and those with very low eGFR are at particularly high risk (Fig. 4). We outcome of EMPA-KIDNEY, by baseline eGFR

[C12] WHY (guideline rationale): [UKKA 2023 rationale, p.5] Among CKD populations, cardiovascular death or hospitalisation for heart failure has been shown to be reduced by SGLT-2 inhibition in CREDENCE, SCORED and DAPA-CKD [1, 2, 15]. The totality of evidence indicates a reduction of these outcomes of approximately one quarter in people treated with SGLT-2 inhibition compared to placebo [4]. We therefore provide grade 1A Recommendation for use in people with CKD for this indication. Those with prior coronary disease are at high risk of major adverse cardiovascular events (MACE) and heart failure and are included in this Recommendation based on the totality of the evidence [5]. of change in eGFR (mL/min/1.73 m² /year) from baseline to final follow-up

[C13] WHY (guideline rationale): [UKKA 2023 rationale, p.12] Data from CKD trials include many hundreds of participants with an eGFR below 20 mL/min/1.73 m² [1–3]. Continued use of SGLT-2 inhibitors until the need for dialysis or kidney transplantation was the practice in these trials, which have confirmed benefits exceed any harms. In subgroup analyses, kidney benefits are unmodified by baseline eGFR. At a population level, people with a low eGFR are at highest absolute risk of kidney failure, and are therefore most likely to benefit (in absolute terms).

[C14] OTHER RETRIEVED GUIDELINE TEXT (not checked against this patient; use only as background): [UKKA 2023 implementation.kidney_transplant_recipients.2, p.5] Any use of SGLT-2 inhibition to treat diabetes mellitus in a kidney transplant recipient should be evaluated by multi-disciplinary discussion

[C15] OTHER RETRIEVED GUIDELINE TEXT (not checked against this patient; use only as background): [UKKA 2023 use.people_without_dm.1, p.3] We recommend initiating SGLT-2 inhibition in people with chronic kidney disease, irrespective of primary kidney disease, for any of the following clinical scenarios: (a) eGFR of ≥ 20 mL/min/1.73 m² and a urinary albumin-to-creatinine ratio (uACR) of ≥ 25 mg/mmol (b) Symptomatic heart failure, irrespective of ejection fraction [Footnote a: excludes people with polycystic kidney disease, type 1 diab

REFERENCE:
Increased DKA risk: Initiate only with caution after discussion with the diabetes team (DKA.2), plus DKA advice and sick-day guidance. | No increased DKA risk: It can be started, with advice on DKA symptoms and temporary withholding (DKA.5) and sick-day guidance (DKA.6).

ANSWER:
[UKKA 2023 use.people_with_type_2_dm.3] recommends considering initiating an SGLT2 inhibitor to slow progression of kidney disease in patients with an eGFR below 20 mL/min/1.73 m², which applies to this patient. If the patient has established coronary disease, [UKKA 2023 use.people_with_type_2_dm.1] also supports starting an SGLT2 inhibitor, but this is not known for this patient. The recommendation to continue an SGLT2 inhibitor until the need for dialysis or kidney transplantation arises [UKKA 2023 implementation.people_with_or_without_dm_excluding_type_1.4] also applies, but this depends on the patient not being on dialysis or having a kidney transplant.

---

### R134
QUESTION:
A 34-year-old woman with type 2 diabetes and CKD (eGFR 50, uACR 40 mg/mmol) is about to start an SGLT2 inhibitor. According to UKKA 2023, what counselling should she receive about genital infections and pregnancy?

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

[C9] WOULD APPLY DEPENDING ON UNKNOWN FACTS: [UKKA 2023 implementation.diabetic_ketoacidosis.2] grade 1C, p.4: refer for: referral to the diabetes team (initiate SGLT-2 inhibitors with caution after discussion with the diabetes team)
met: diabetes_type = T2 ✓
text: We recommend that people with type 2 DM at greater risk of diabetic ketoacidosis (DKA; defined in Table 5a.1 of the supplementary appendix) should have SGLT-2 inhibitors initiated with caution after discussion with the diabetes team
applies only if: dka_risk = True (not known for this patient)

[C10] WOULD APPLY DEPENDING ON UNKNOWN FACTS: [UKKA 2023 implementation.acute_kidney_injury_hypovolaemia_and_potassium.3] grade 2B, p.4: advise on: patient education (counsel on symptoms of hypovolaemia and advise to seek medical attention if symptoms develop after starting SGLT-2 inhibition)
met: starting_sglt2i = True ✓
text: We suggest that individuals on diuretics are counselled on the symptoms of hypovolaemia and advised to seek medical attention if they develop any such symptoms after starting SGLT-2 inhibition
applies only if: on_diuretic = True (not known for this patient)

[C11] WOULD APPLY DEPENDING ON UNKNOWN FACTS: [UKKA 2023 implementation.peripheral_vascular_disease_and_amputation_risk.2] grade 2B, p.4: advise on: patient education (shared decision-making on risks/benefits of SGLT2i and routine preventative foot care measures)
met: applies to everyone with CKD
text: We suggest a shared decision-making approach, with appropriate counselling on risks and benefits of treatment and the importance of routine preventative foot care measures for: • Individuals at high risk of amputation (previous amputations, existing PVD, peripheral neuropathy) • Re-initiation of SGLT-2 inhibitors after treatment and satisfactory resolution of a foot complication that occurred whist taking SGLT-2 inhibitors
applies only if: amputation_risk = True (not known for this patient)

[C12] WOULD APPLY DEPENDING ON UNKNOWN FACTS: [UKKA 2023 implementation.multimorbidity_and_frailty.1] grade 2D, p.5: advise on: patient education (establish goals, values and priorities, balance disease and treatment burden, and agree an individualised management plan)
met: applies to everyone with CKD
text: We suggest an approach to care that takes account of frailty and multimorbidity where these apply. This can include: • Establishing the person’s goals, values and priorities • Consideration of the balance of disease and treatment burden (for example, prognostic benefits in people with limited life expectancy or frailty) • Agreeing an individualised management plan
applies only if: frailty = True (not known for this patient)

[C13] DOES NOT APPLY TO THIS PATIENT (a stated fact rules it out): [UKKA 2023 implementation.people_with_type_1_dm.2] p.5: refer for: referral to the diabetes team (refer to specialist diabetes team for consideration of an SGLT2i)
does not apply because: requires diabetes_type = T1, but the patient has diabetes_type = T2
text: We suggest considering referring people with type 1 DM to the specialist diabetes team, for consideration of an SGLT-2 inhibitor, if they have an eGFR ≥ 20 mL/min/1.73 m², and a uACR ≥ 25 mg/mmol despite being on maximum tolerated ACEi/ARB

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
The patient should be advised on the signs and symptoms of diabetic ketoacidosis (DKA) and instructed to temporarily withhold the SGLT-2 inhibitor and seek immediate medical advice if symptoms develop [UKKA 2023 implementation.diabetic_ketoacidosis.5]. Additionally, she should be counseled on the risks of mycotic genital infections prior to initiation of the SGLT-2 inhibitor [UKKA 2023 implementation.mycotic_genital_infections_and_fournier_s_gangrene.1]. The patient should also be advised on self-care to maintain good genital hygiene [UKKA 2023 implementation.mycotic_genital_infections_and_fournier_s_gangrene.2]. Furthermore, she should be informed about the symptoms of Fournier's gangrene and advised to stop the SGLT-2 inhibitor and seek urgent help if symptoms develop [UKKA 2023 implementation.mycotic_genital_infections_and_fournier_s_gangrene.6]. Lastly, the patient should be advised against following a ketogenic diet [UKKA 2023 implementation.diabetic_ketoacidosis.7].

---

### R135
QUESTION:
A patient taking an SGLT2 inhibitor develops a mycotic genital infection. Should the SGLT2 inhibitor be stopped?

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

[C6] WOULD APPLY DEPENDING ON UNKNOWN FACTS: [KDIGO 2024 PP3.7.1] grade n/a, p.44: continue: an SGLT2 inhibitor (unless not tolerated or KRT is initiated)
met: on_sglt2i = True ✓; sglt2i_unsuitable = False ✓; dialysis = False ✓
text: Once an SGLT2i is initiated, it is reasonable to continue an SGLT2i even if the eGFR falls below 20 ml/min per 1.73 m², unless it is not tolerated or KRT is initiated.
applies only if: eGFR < 20.0 mL/min/1.73m² (not known for this patient)

[C7] WOULD APPLY DEPENDING ON UNKNOWN FACTS: [UKKA 2023 implementation.diabetic_ketoacidosis.3] grade 1A, p.4: stop: an SGLT2 inhibitor
met: on_sglt2i = True ✓
text: We recommend SGLT-2 inhibitors are discontinued when an individual develops DKA
applies only if: dka_episode = True (not known for this patient)

[C8] WOULD APPLY DEPENDING ON UNKNOWN FACTS: [UKKA 2023 implementation.peripheral_vascular_disease_and_amputation_risk.1] grade 2B, p.4: temporarily withhold: an SGLT2 inhibitor (withhold while foot complication is active)
met: on_sglt2i = True ✓
text: We suggest avoiding initiation of SGLT-2 inhibitors in the presence of active foot disease (infection, ulceration and ischaemia) and withholding treatment in those who develop foot complications whilst taking an SGLT-2 inhibitor
applies only if: active_foot_disease = True (not known for this patient)

[C9] WOULD APPLY DEPENDING ON UNKNOWN FACTS: [UKKA 2023 implementation.diabetic_ketoacidosis.8] grade 2D, p.4: temporarily withhold: an SGLT2 inhibitor (for the duration of the fasting period, particularly for those who are elderly, on diuretics or have CKD)
met: on_sglt2i = True ✓
text: We suggest that for people who choose to intermittently fast (e.g. for Ramadan), and particularly for those who are elderly, on diuretics or have CKD, consider withholding SGLT-2 inhibitors for the duration of the fasting period and for those people with diabetes ketone testing should be undertaken if unwell
applies only if: intermittent_fasting = True (not known for this patient)

[C10] DOES NOT APPLY TO THIS PATIENT (a stated fact rules it out): [UKKA 2023 implementation.children_pregnancy_and_breastfeeding.3] p.5: avoid / do not use: an SGLT2 inhibitor (do not use in women who are breastfeeding)
does not apply because: requires sex = female, but the patient has sex = male
text: We suggest SGLT-2 inhibitors are not used in women who are breastfeeding

[C11] DOES NOT APPLY TO THIS PATIENT (a stated fact rules it out): [UKKA 2023 implementation.peripheral_vascular_disease_and_amputation_risk.1] p.4: avoid / do not use: an SGLT2 inhibitor (avoid initiation)
does not apply because: requires on_sglt2i = False, but the patient has on_sglt2i = yes
text: We suggest avoiding initiation of SGLT-2 inhibitors in the presence of active foot disease (infection, ulceration and ischaemia) and withholding treatment in those who develop foot complications whilst taking an SGLT-2 inhibitor

[C12] APPLIES ONLY IF (a condition that cannot be checked from the facts): [KDIGO 2024 PP3.7.3] grade n/a, p.44: continue: an SGLT2 inhibitor (reversible decrease in eGFR on initiation is generally not an indication to discontinue therapy)
met: on_sglt2i = True ✓
text: SGLT2i initiation or use does not necessitate alteration of frequency of CKD monitoring and the reversible decrease in eGFR on initiation is generally not an indication to discontinue therapy.
only if: reversible decrease in eGFR on initiation

[C13] APPLIES ONLY IF (a condition that cannot be checked from the facts): [UKKA 2023 implementation.acute_kidney_injury_hypovolaemia_and_potassium.2] grade 2B, p.4: continue: an SGLT2 inhibitor (interpret early post-initiation eGFR decline with caution as expected drug effect to avoid unwarranted discontinuation)
met: on_sglt2i = True ✓
text: We suggest that if an individual has a kidney function assessment within the first few weeks post initiation of an SGLT-2 inhibitor, a decline in eGFR needs to be interpreted with caution and in the context of an expected drug effect to avoid unwarranted discontinuation of treatment
only if: kidney function assessment within first few weeks post initiation; decline in eGFR

[C14] EXCEPTION (when its conditions hold): temporarily withhold: an SGLT2 inhibitor (withhold during prolonged fasting) [KDIGO 2024 PP3.7.2] overrides continue: an SGLT2 inhibitor (unless not tolerated or KRT is initiated) [KDIGO 2024 PP3.7.1]; continue: an SGLT2 inhibitor (reversible decrease in eGFR on initiation is generally not an indication to discontinue therapy) [KDIGO 2024 PP3.7.3]; continue: an SGLT2 inhibitor (until the need for dialysis or kidney transplantation arises) [UKKA 2023 implementation.people_with_or_without_dm_excluding_type_1.4] and 2 more

[C15] EXCEPTION (when its conditions hold): temporarily withhold: an SGLT2 inhibitor (for the duration of the fasting period, particularly for those who are elderly, on diuretics or have CKD) [UKKA 2023 implementation.diabetic_ketoacidosis.8] overrides continue: an SGLT2 inhibitor (unless not tolerated or KRT is initiated) [KDIGO 2024 PP3.7.1]; continue: an SGLT2 inhibitor (reversible decrease in eGFR on initiation is generally not an indication to discontinue therapy) [KDIGO 2024 PP3.7.3]; continue: an SGLT2 inhibitor (until the need for dialysis or kidney transplantation arises) [UKKA 2023 implementation.people_with_or_without_dm_excluding_type_1.4] and 2 more

[C16] EXCEPTION (when its conditions hold): temporarily withhold: an SGLT2 inhibitor (temporarily during acute illness (sick-day guidance)) [UKKA 2023 implementation.acute_kidney_injury_hypovolaemia_and_potassium.5] overrides continue: an SGLT2 inhibitor (unless not tolerated or KRT is initiated) [KDIGO 2024 PP3.7.1]; continue: an SGLT2 inhibitor (reversible decrease in eGFR on initiation is generally not an indication to discontinue therapy) [KDIGO 2024 PP3.7.3]; continue: an SGLT2 inhibitor (until the need for dialysis or kidney transplantation arises) [UKKA 2023 implementation.people_with_or_without_dm_excluding_type_1.4] and 2 more

[C17] EXCEPTION (when its conditions hold): temporarily withhold: an SGLT2 inhibitor (temporarily, while treating acute pyelonephritis or urosepsis (sick-day guidance)) [UKKA 2023 implementation.urinary_tract_infection.1] overrides continue: an SGLT2 inhibitor (unless not tolerated or KRT is initiated) [KDIGO 2024 PP3.7.1]; continue: an SGLT2 inhibitor (reversible decrease in eGFR on initiation is generally not an indication to discontinue therapy) [KDIGO 2024 PP3.7.3]; continue: an SGLT2 inhibitor (until the need for dialysis or kidney transplantation arises) [UKKA 2023 implementation.people_with_or_without_dm_excluding_type_1.4] and 2 more

[C18] EXCEPTION (when its conditions hold): temporarily withhold: an SGLT2 inhibitor (withhold while foot complication is active) [UKKA 2023 implementation.peripheral_vascular_disease_and_amputation_risk.1] overrides continue: an SGLT2 inhibitor (unless not tolerated or KRT is initiated) [KDIGO 2024 PP3.7.1]; continue: an SGLT2 inhibitor (reversible decrease in eGFR on initiation is generally not an indication to discontinue therapy) [KDIGO 2024 PP3.7.3]; continue: an SGLT2 inhibitor (until the need for dialysis or kidney transplantation arises) [UKKA 2023 implementation.people_with_or_without_dm_excluding_type_1.4] and 2 more

[C19] EXCEPTION (when its conditions hold): stop: an SGLT2 inhibitor [UKKA 2023 implementation.diabetic_ketoacidosis.3] overrides continue: an SGLT2 inhibitor (unless not tolerated or KRT is initiated) [KDIGO 2024 PP3.7.1]; continue: an SGLT2 inhibitor (reversible decrease in eGFR on initiation is generally not an indication to discontinue therapy) [KDIGO 2024 PP3.7.3]; continue: an SGLT2 inhibitor (until the need for dialysis or kidney transplantation arises) [UKKA 2023 implementation.people_with_or_without_dm_excluding_type_1.4] and 2 more

[C20] COVERAGE DIFFERENCE on an SGLT2 inhibitor: recommended by KDIGO 2024, NICE NG203, UKKA 2023; no applicable recommendation in ADA 2025

[C21] ASSUMPTIONS: diabetes_type = none (assumed: exclusion in UKKA 2023 implementation.people_with_or_without_dm_excluding_type_1.4 (1A), p.4 not mentioned); kidney_transplant = False (assumed: exclusion in UKKA 2023 implementation.people_with_or_without_dm_excluding_type_1.4 (1A), p.4 not mentioned); dialysis = False (assumed: exclusion in UKKA 2023 implementation.people_with_or_without_dm_excluding_type_1.4 (1A), p.4 not mentioned); sglt2i_unsuitable = False (assumed: exclusion in KDIGO 2024 PP3.7.1, p.44 not mentioned)

[C22] CAVEATS: stop: an SGLT2 inhibitor if pregnant = True — UKKA 2023 implementation.children_pregnancy_and_breastfeeding.2 (2D), p.5

[C23] WHY (guideline rationale): [UKKA 2023 rationale, p.15] Mycotic genital infections are recognised to occur more frequently in people treated with SGLT-2 inhibitors (on average risk is about 3-4-fold higher) and particularly in those individuals with DM [4, 48]. These infections are usually mild and easily treated. Good clinical care should include ensuring that individuals prescribed SGLT-2 inhibitors are aware of this complication, how to reduce the risk of it occurring and appropriate actions should they develop symptoms consistent with mycotic genital infections. In contrast to mycotic genital infections, Fournier’s gangrene is a rare condition that results from bacterial infection and it requires prompt and intensive medical and surgical mana

[C24] WHY (guideline rationale): [UKKA 2023 rationale, p.15] Randomised data from major trials show the increased risk of urinary tract infections (UTIs) with SGLT-2 inhibitors is small [4]. However, these drugs are being prescribed in people who have a high risk of UTIs and effective prompt management of these infections should be undertaken.

[C25] WHY (guideline rationale): [KDIGO 2024 rationale, p.100] Meta-analysis estimates of absolute benefits and harms for each 1000 people with CKD and T2D treated for 1 year with an SGLT2i were 11 fewer cardiovascular deaths or hospitalizations for heart failure, for approximately 1 episode of ketoacidosis and approximately 1 lower-limb amputation, respectively (and also 11 fewer people developing kidney disease progression and 4 fewer people with AKI). The corresponding benefits in people with CKD without diabetes were 15 fewer people with kidney disease progression, 5 fewer with AKI, and 2 fewer cardiovascular deaths or hospitalizations for heart failure per 1000 patient-years of treatment with no excess risk of ketoacidosis or amputation observed.51

REFERENCE:
First episode: No; continue the SGLT2 inhibitor while treating the infection (UKKA). | Recurrent infections: Continue it, and consider prophylactic antifungal treatment, reviewed after 6 months or earlier if indicated (UKKA).

ANSWER:
The SGLT2 inhibitor should continue to be used. According to the UKKA 2023 guidelines, SGLT2 inhibitors can be continued during the treatment of mycotic genital infections [UKKA 2023 implementation.mycotic_genital_infections_and_fournier_s_gangrene.5]. Additionally, the KDIGO 2024 guidelines suggest continuing SGLT2 inhibitors unless they are not tolerated or kidney replacement therapy (KRT) is initiated [KDIGO 2024 PP3.7.1]. There is no evidence that the current mycotic genital infection necessitates discontinuation of the SGLT2 inhibitor.
