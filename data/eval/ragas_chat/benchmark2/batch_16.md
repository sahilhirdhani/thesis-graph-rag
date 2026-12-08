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

### R076
QUESTION:
A 12-year-old with CKD and no diabetes. Should an ACE inhibitor or ARB be started, and does the child need specialist referral?
Clarifying question: What is the patient's urine albumin-to-creatinine ratio (ACR) in mg/mmol, what is the patient's current eGFR in mL/min/1.73m², and has the patient had a rapid or sustained decline in eGFR?
Clinician's answer: The ACR is >= 70 mg/mmol.
Clarifying question: Does the patient have hypertension? Is a rare or genetic cause of CKD known or suspected? Does the patient have haematuria?
Clinician's answer: As I said: The ACR is >= 70 mg/mmol. Nothing else is known.

CONTEXT (25 items):
[C1] APPLIES TO THIS CASE: [NICE NG203 1.6.6] grade [2021], p.32: start / offer: an ACE inhibitor or ARB (titrated to the highest licensed dose tolerated (source text says 'mg/mol', read as mg/mmol))
met: age_group = child ✓; diabetes_type = none ✓; uACR ≥ 70.0 mg/mmol ✓
text: For children and young people with CKD but without diabetes: • offer an ARB or an ACE inhibitor (titrated to the highest licensed dose that they can tolerate) if ACR is 70 mg/mol or more • monitor in line with recommendations 1.3.1 and 1.3.2 if ACR is above 30 mg/ mmol but below 70 mg/mmol; consider discussing with a nephrologist if eGFR declines or ACR increases.

[C2] WOULD APPLY DEPENDING ON UNKNOWN FACTS: [KDIGO 2024 R3.6.1] grade 1B, p.43: start / offer: an ACE inhibitor or ARB (ACEi or ARB)
met: uacr_a_category = A3 ✓; diabetes_type = none ✓
text: We recommend starting renin-angiotensin-system inhibitors (RASi) (angiotensin-converting enzyme inhibitor [ACEi] or angiotensin II receptor blocker [ARB]) for people with CKD and severely increased albuminuria (G1–G4, A3) without diabetes (1B).
applies only if: ckd_g_category in ['G1', 'G2', 'G3a', 'G3b', 'G4'] (not known for this patient)

[C3] WOULD APPLY DEPENDING ON UNKNOWN FACTS: [NICE NG203 1.5.6] grade [2021], p.26: refer for: referral to nephrology (specialist assessment for suspected renal artery stenosis)
met: age_group = child ✓
text: Refer children and young people with CKD for specialist assessment if they have any of the following: • an ACR of 3 mg/mmol or more, confirmed on a repeat early morning urine sample • haematuria • any decrease in eGFR • hypertension • known or suspected rare or genetic causes of CKD • suspected renal artery stenosis • renal outflow obstruction.
applies only if: renal_artery_stenosis_suspected = True (not known for this patient)

[C4] WOULD APPLY DEPENDING ON UNKNOWN FACTS: [KDIGO 2024 PP2.2.1] grade n/a, p.41: refer for: referral to nephrology (5-year kidney failure risk 3–5% can be used, in addition to eGFR/ACR criteria)
met: applies to everyone with CKD
text: A 5-year kidney failure risk of 3%–5% can be used to determine need for nephrology referral in addition to criteria based on eGFR or urine ACR, and other clinical considerations.
applies only if: kfre_5yr ≥ 3.0 % (not known for this patient)

[C5] WOULD APPLY DEPENDING ON UNKNOWN FACTS: [ADA 2025 11.9] grade A, p.2: refer for: referral to nephrology
met: applies to everyone with CKD
text: Individuals should be referred for evaluation by a nephrologist if they have continuously increasing urinary albumin levels and/or continuously decreasing eGFR and/or if the eGFR is <30 mL/min/1.73 m².
applies only if: uacr_increasing = True (not known for this patient)

[C6] DOES NOT APPLY TO THIS PATIENT (a stated fact rules it out): [NICE NG203 1.6.8] p.33: refer for: referral to nephrology (for nephrology assessment)
does not apply because: requires age_group = adult, but the patient has age = 12 years
text: For adults with CKD but without diabetes: • refer for nephrology assessment and offer an ARB or an ACE inhibitor (titrated to the highest licensed dose that they can tolerate), if ACR is 70 mg/ mmol or more • monitor in line with recommendations 1.3.1 and 1.3.2 if ACR is above 30 but below 70 mg/mmol; consider discussing with a nephrologist if eGFR declines or ACR increases.

[C7] DOES NOT APPLY TO THIS PATIENT (a stated fact rules it out): [NICE NG203 1.6.8] p.33: start / offer: an ACE inhibitor or ARB (titrated to highest tolerated licensed dose)
does not apply because: requires age_group = adult, but the patient has age = 12 years
text: For adults with CKD but without diabetes: • refer for nephrology assessment and offer an ARB or an ACE inhibitor (titrated to the highest licensed dose that they can tolerate), if ACR is 70 mg/ mmol or more • monitor in line with recommendations 1.3.1 and 1.3.2 if ACR is above 30 but below 70 mg/mmol; consider discussing with a nephrologist if eGFR declines or ACR increases.

[C8] DOES NOT APPLY TO THIS PATIENT (a stated fact rules it out): [NICE NG203 1.6.5] p.32: start / offer: an ACE inhibitor or ARB (titrated to highest licensed dose tolerated)
does not apply because: requires has_diabetes = True, but the patient has diabetes_type = none
text: For children and young people with CKD and diabetes (type 1 or type 2), offer an ARB or an ACE inhibitor (titrated to the highest licensed dose that they can tolerate) if ACR is 3 mg/mmol or more.

[C9] DOES NOT APPLY TO THIS PATIENT (a stated fact rules it out): [NICE NG203 1.6.7] p.32: start / offer: an ACE inhibitor or ARB (titrated to highest tolerated licensed dose)
does not apply because: requires age_group = adult, but the patient has age = 12 years; requires has_diabetes = True, but the patient has diabetes_type = none
text: For adults with CKD and diabetes (type 1 or type 2) offer an ARB or an ACE inhibitor (titrated to the highest licensed dose that the person can tolerate) if ACR is 3 mg/mmol or more.

[C10] DOES NOT APPLY TO THIS PATIENT (a stated fact rules it out): [KDIGO 2024 R3.6.3] p.43: start / offer: an ACE inhibitor or ARB
does not apply because: requires has_diabetes = True, but the patient has diabetes_type = none
text: We recommend starting RASi (ACEi or ARB) for people with CKD and moderately-to-severely increased albuminuria (G1–G4, A2 and A3) with diabetes (1B).

[C11] DOES NOT APPLY TO THIS PATIENT (a stated fact rules it out): [KDIGO 2024 R3.6.2] p.43: start / offer: an ACE inhibitor or ARB (ACEi or ARB)
does not apply because: requires uacr_a_category = A2, but the patient has uACR ≥ 70 mg/mmol
text: We suggest starting RASi (ACEi or ARB) for people with CKD and moderately increased albuminuria (G1–G4, A2) without diabetes (2C).

[C12] APPLIES ONLY IF (a condition that cannot be checked from the facts): [KDIGO 2024 PP5.1.2] grade n/a, p.51: refer for: referral to nephrology (PCR ≥200 mg/g confirmed on repeat first morning void sample when well and not during menstruation)
met: age_group = child ✓
text: Refer children and adolescents to specialist kidney care services in the following circumstances: • an ACR of 30 mg/g (3 mg/mmol) or a PCR of 200 mg/g (20 mg/mmol) or more, confirmed on a repeat first morning void sample, when well and not during menstruation, • persistent hematuria, • any sustained decrease in eGFR, • hypertension, • kidney outflow obstruction or anomalies of the kidney and urinary tract, • known or suspected CKD, or • recurrent urinary tract infection.
only if: PCR ≥200 mg/g confirmed on repeat first morning void sample when well and not during menstruation

[C13] APPLIES ONLY IF (a condition that cannot be checked from the facts): [UKKA 2023 implementation.people_with_or_without_dm_excluding_type_1.2] grade 1A, p.4: start / offer: an ACE inhibitor or ARB (single agent RAS blockade in combination with SGLT-2 inhibition, wherever indicated and tolerated)
met: diabetes_type ≠ T1 ✓
text: We recommend using clinically appropriate single agent renin-angiotensin-system (RAS) blockade in combination with SGLT-2 inhibition, wherever RAS blockade is indicated and tolerated
only if: RAS blockade indicated and tolerated (used with an SGLT2i)

[C14] APPLIES ONLY IF (a condition that cannot be checked from the facts): [ADA 2025 11.10] grade B, p.3: refer for: referral to nephrology (refer for uncertainty about etiology of kidney disease or difficult management issues)
met: applies to everyone with CKD
text: Refer to a nephrologist for uncertainty about the etiology of kidney disease, difficult management issues, and rapidly progressing kidney disease.
only if: uncertainty about the etiology of kidney disease or difficult management issues

[C15] APPLIES ONLY IF (a condition that cannot be checked from the facts): [NICE NG203 1.5.6] grade [2021], p.26: refer for: referral to nephrology (specialist assessment; ACR confirmed on repeat early morning urine sample)
met: age_group = child ✓; uACR ≥ 3.0 mg/mmol ✓
text: Refer children and young people with CKD for specialist assessment if they have any of the following: • an ACR of 3 mg/mmol or more, confirmed on a repeat early morning urine sample • haematuria • any decrease in eGFR • hypertension • known or suspected rare or genetic causes of CKD • suspected renal artery stenosis • renal outflow obstruction.
only if: confirmed on a repeat early morning urine sample

[C16] APPLIES ONLY IF (a condition that cannot be checked from the facts): [NICE NG203 1.5.7] grade [2021], p.26: refer for: referral to nephrology (discuss management with a specialist by letter, email, telephone or virtual meeting)
met: applies to everyone with CKD
text: Consider discussing management with a specialist by letter, email, telephone, or virtual meeting, if there are concerns but the person with CKD does not need to see a specialist.
only if: clinical concerns present without meeting criteria for in-person specialist review

[C17] CAVEATS: avoid / do not use: an ACE inhibitor or ARB (avoid antihypertensives harmful in pregnancy; switch before conception) if childbearing_potential = True and reliable_contraception = False — ADA 2025 11.6 (B), p.2; stop: an ACE inhibitor or ARB (consider discontinuing) if on_rasi = True and symptomatic_hypotension = True — KDIGO 2024 PP3.6.5, p.44; reduce the dose of: an ACE inhibitor or ARB (consider reducing the dose) if on_rasi = True and hyperkalemia_uncontrolled = True — KDIGO 2024 PP3.6.5, p.44

[C18] WHY (guideline rationale): [NICE NG203 rationale, p.35] The interventions recommended are intended to improve a range of outcomes, including rates of progression to end-stage renal disease. There was evidence for adults, but not for children and young people. Paediatric experts on the committee agreed that the evidence for adults was also applicable to children and young people. Therefore, the committee did not make separate recommendations for different age groups. The evidence for adults covered people with proteinuria or albuminuria, and included people with diabetes. This allowed the committee to make separate recommendations for people with and without diabetes. In the committee's experience, many people with diabetes and CKD are frail, or a

[C19] WHY (guideline rationale): [KDIGO 2024 rationale, p.86] Pediatric considerations. Work from the CKiD group (2015) provides a risk calculator for disease progression, using age, sex, glomerular versus nonglomerular disease, eGFR, hypertension and laboratory parameters (calculator available at https://www. Figure 15 | Transition from an estimated glomerular filtration rate (eGFR)-based to a risk-based approach to chronic kidney disease care. KF, kidney failure.

[C20] WHY (guideline rationale): [ADA 2025 rationale, p.10] Health care professionals should consider referral to a nephrologist if the individual with diabetes has continuously rising UACR levels and/or continuously declining eGFR, if there is uncertainty about the etiology of kidney disease, for difficult management issues (anemia, secondary hyperparathyroidism, significant increases in albuminuria despite good blood pressure management, metabolic bone disease, resistant hypertension, or electrolyte disturbances), or when there is advanced kidney disease (eGFR <30 mL/min/1.73 m² ) requiring discussion of renal replacement therapy for ESKD (1). The threshold for referral may vary depending on the frequency with which a health care professional encou

[C21] WHY (guideline rationale): [NICE NG203 rationale, p.29] If the 4-variable Kidney Failure Risk Equation can be built into laboratory computer systems, as part of how eGFR and ACR results are returned to GPs, there should be no difficulty in implementing the recommendations. Because the calculation requires both an eGFR and ACR value, it can only be produced if the GP requests both those measurements. These recommendations are intended to provide additional information to supplement eGFR and ACR values, rather than changing how often these values are requested by GPs. There may be particular difficulties for laboratories that store eGFR and ACR values on separate systems that cannot automatically communicate. In this situation, calculations may hav

[C22] OTHER RETRIEVED GUIDELINE TEXT (not checked against this patient; use only as background): [NICE NG203 1.6.5, p.32] For children and young people with CKD and diabetes (type 1 or type 2), offer an ARB or an ACE inhibitor (titrated to the highest licensed dose that they can tolerate) if ACR is 3 mg/mmol or more.

[C23] OTHER RETRIEVED GUIDELINE TEXT (not checked against this patient; use only as background): [NICE NG203 1.6.4, p.32] For adults, children and young people with CKD who have hypertension and an ACR of more than 30 mg/mmol (ACR category A3 or above), offer an angiotensinreceptor blocker (ARB) or an angiotensin-converting enzyme (ACE) inhibitor (titrated to the highest licensed dose that the person can tolerate).

[C24] OUTCOME FOR EACH POSSIBLE ANSWER (the clinician could not say): - If eGFR < 15 mL/min/1.73m²: refer for: referral to nephrology [ADA 2025 11.9]; start / offer: an ACE inhibitor or ARB (titrated to the highest licensed dose tolerated (source text says 'mg/mol', read as mg/mmol)) [NICE NG203 1.6.6]

[C25] OUTCOME FOR EACH POSSIBLE ANSWER (the clinician could not say): - If eGFR 15–30 mL/min/1.73m²: refer for: referral to nephrology [ADA 2025 11.9]; start / offer: an ACE inhibitor or ARB (ACEi or ARB) [KDIGO 2024 R3.6.1]; start / offer: an ACE inhibitor or ARB (titrated to the highest licensed dose tolerated (source text says 'mg/mol', read as mg/mmol)) [NICE NG203 1.6.6]

REFERENCE:
Offer an ARB or ACE inhibitor titrated to the highest tolerated dose (NICE 1.6.6) and refer for specialist assessment (NICE 1.5.6).

ANSWER:
An ACE inhibitor or ARB should be started [NICE NG203 1.6.6]. If the child has an eGFR < 15 mL/min/1.73m², referral to nephrology is also recommended [ADA 2025 11.9]. If the eGFR is 15–30 mL/min/1.73m², referral to nephrology is advised [ADA 2025 11.9], and an ACE inhibitor or ARB should be started [KDIGO 2024 R3.6.1] or titrated to the highest licensed dose tolerated [NICE NG203 1.6.6]. If the eGFR is ≥ 30 mL/min/1.73m², an ACE inhibitor or ARB should be started [KDIGO 2024 R3.6.1] or titrated to the highest licensed dose tolerated [NICE NG203 1.6.6]. The child should be referred for specialist assessment [NICE NG203 1.5.6] if the ACR is confirmed on a repeat early morning urine sample, or if there are other clinical concerns.

---

### R077
QUESTION:
What does KDIGO 2024 say about kidney biopsy for evaluating the cause of CKD?

CONTEXT (2 items):
[C1] APPLIES TO THIS CASE: [KDIGO 2024 R1.1.4.1] grade 2D, p.35: test with: a kidney biopsy (when clinically appropriate to evaluate cause and guide treatment decisions)
met: applies to everyone with CKD
text: We suggest performing a kidney biopsy as an acceptable, safe, diagnostic test to evaluate cause and guide treatment decisions when clinically appropriate (2D).

[C2] WHY (guideline rationale): [KDIGO 2024 rationale, p.58] This recommendation places a high value on an acceptable safety profile of kidney biopsies when used to evaluate the cause of CKD and to plan appropriate treatment.

REFERENCE:
KDIGO suggests kidney biopsy as an acceptable, safe diagnostic test to evaluate the cause and guide treatment decisions when clinically appropriate (2D).

ANSWER:
[KDIGO 2024] suggests performing a kidney biopsy as an acceptable, safe diagnostic test to evaluate the cause and guide treatment decisions when clinically appropriate [KDIGO 2024 R1.1.4.1]. This recommendation is based on the high value placed on the safety profile of kidney biopsies in evaluating the cause of CKD and planning appropriate treatment [KDIGO 2024 rationale].

---

### R078
QUESTION:
Which probiotic strain and daily dose do the guidelines recommend to lower uraemic toxins in a patient with CKD G4?

CONTEXT (0 items):
(no context)

REFERENCE:
Abstain: System must ABSTAIN: none of the ingested guidelines (KDIGO 2024, NICE NG203, ADA 2024/2025, UKKA 2023) recommend a probiotic strain or dose to lower uraemic toxins.

ANSWER:
The guidelines do not provide specific recommendations for probiotic strains and daily doses to lower uraemic toxins in patients with CKD G4.

---

### R079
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
Induction phase: Monitor Hb every 2 to 4 weeks (NICE 1.10.3). | Maintenance phase: Monitor Hb every 1 to 3 months, and more frequently after any ESA dose adjustment (NICE 1.10.3).

ANSWER:
[NICE NG203 1.10.3] recommends monitoring haemoglobin every 2 to 4 weeks during the induction phase and every 1 to 3 months during the maintenance phase when a person with anaemia of CKD is on ESA therapy. If the patient is already on ESA therapy, haemoglobin should be monitored every 2 to 4 weeks in the induction phase and every 1 to 3 months in the maintenance phase. If a trial of ESA therapy has been carried out, haemoglobin should be monitored more frequently after an ESA dose adjustment and after an agreed interval to assess the effectiveness of the therapy and decide whether to continue it. If the patient is not on ESA therapy, the recommendation does not apply.

---

### R080
QUESTION:
A patient with diabetes and CKD (eGFR 40, uACR 30 mg/mmol) is on a maximum tolerated ACE inhibitor. Should an SGLT2 inhibitor be started, according to UKKA 2023?

CONTEXT (15 items):
[C1] APPLIES TO THIS CASE: [UKKA 2023 use.people_with_type_2_dm.1] grade 1A, p.3: start / offer: an SGLT2 inhibitor
met: diabetes_type = T2 ✓; eGFR between 20.0–45.0 mL/min/1.73m² ✓; kidney_transplant = False ✓; primary_kidney_disease ≠ ADPKD ✓
text: We recommend initiating SGLT-2 inhibition in people with chronic kidney disease and type 2 diabetes, irrespective of primary kidney disease, for any of the following 4 clinical scenarios: a) eGFR of 20–45 mL/min/1.73 m² b) eGFR of > 45 mL/min/1.73 m² and a urinary albumin-to-creatinine ratio (uACR) of ≥ 25 mg/mmol c) Symptomatic heart failure, irrespective of ejection fraction d) Established coronary disease [Footnote a: excludes people with polycystic kidney disease, type 1 diabetes, or a kidne

[C2] WOULD APPLY DEPENDING ON UNKNOWN FACTS: [UKKA 2023 implementation.people_with_or_without_dm_excluding_type_1.4] grade 1A, p.4: continue: an SGLT2 inhibitor (until the need for dialysis or kidney transplantation arises)
met: diabetes_type ≠ T1 ✓; dialysis = False ✓; kidney_transplant = False ✓
text: We recommend that SGLT-2 inhibition can be continued until the need for dialysis or kidney transplantation arises
applies only if: on_sglt2i = True (not known for this patient)

[C3] WOULD APPLY DEPENDING ON UNKNOWN FACTS: [UKKA 2023 implementation.acute_decompensated_heart_failure.1] grade 2B, p.5: start / offer: an SGLT2 inhibitor
met: eGFR ≥ 20.0 mL/min/1.73m² ✓
text: We suggest initiating SGLT-2 inhibition in people with CKD (eGFR ≥ 20 mL/min/1.73 m²) with acute decompensated heart failure
applies only if: acute_decompensated_hf = True (not known for this patient)

[C4] DOES NOT APPLY TO THIS PATIENT (a stated fact rules it out): [UKKA 2023 use.people_without_dm.1] p.3: start / offer: an SGLT2 inhibitor
does not apply because: requires diabetes_type = none, but the patient has diabetes_type = T2
text: We recommend initiating SGLT-2 inhibition in people with chronic kidney disease, irrespective of primary kidney disease, for any of the following clinical scenarios: (a) eGFR of ≥ 20 mL/min/1.73 m² and a urinary albumin-to-creatinine ratio (uACR) of ≥ 25 mg/mmol (b) Symptomatic heart failure, irrespective of ejection fraction [Footnote a: excludes people with polycystic kidney disease, type 1 diab

[C5] DOES NOT APPLY TO THIS PATIENT (a stated fact rules it out): [UKKA 2023 use.people_with_type_2_dm.2] p.3: start / offer: an SGLT2 inhibitor (to modify cardiovascular risk and slow kidney function decline (eGFR > 45–60 mL/min/1.73 m²))
does not apply because: requires eGFR > 45.0 mL/min/1.73m², but the patient has eGFR = 40 mL/min/1.73m²; requires uACR < 25.0 mg/mmol, but the patient has uACR = 30 mg/mmol
text: We suggest initiating SGLT-2 inhibition to modify cardiovascular risk and slow rate of kidney function decline in people with an eGFR > 45–60 mL/min/1.73 m² and a uACR of < 25 mg/mmol, recognising effects on glycaemic control will be limited

[C6] DOES NOT APPLY TO THIS PATIENT (a stated fact rules it out): [UKKA 2023 use.people_with_type_2_dm.3] p.3: start / offer: an SGLT2 inhibitor (consider initiating to slow progression)
does not apply because: requires eGFR < 20.0 mL/min/1.73m², but the patient has eGFR = 40 mL/min/1.73m²
text: We suggest clinicians consider initiating SGLT-2 inhibition in people with an eGFR below 20 mL/min/1.73 m² to slow progression of kidney disease

[C7] DOES NOT APPLY TO THIS PATIENT (a stated fact rules it out): [UKKA 2023 use.people_without_dm.2] p.3: start / offer: an SGLT2 inhibitor (to slow rate of kidney function decline)
does not apply because: requires diabetes_type = none, but the patient has diabetes_type = T2; requires uACR < 25.0 mg/mmol, but the patient has uACR = 30 mg/mmol
text: We recommend initiating SGLT-2 inhibition to slow rate of kidney function decline in people with an eGFR of 20–45 mL/min/1.73 m² and a uACR of < 25 mg/mmol [Footnote b: urinary protein-to-creatinine ratio of 35 mg/mmol can be considered equivalent]

[C8] DOES NOT APPLY TO THIS PATIENT (a stated fact rules it out): [UKKA 2023 use.people_without_dm.3] p.3: start / offer: an SGLT2 inhibitor (to slow progression of kidney disease)
does not apply because: requires diabetes_type = none, but the patient has diabetes_type = T2; requires eGFR < 20.0 mL/min/1.73m², but the patient has eGFR = 40 mL/min/1.73m²
text: We suggest clinicians consider initiating SGLT-2 inhibition in people with an eGFR below 20 mL/min/1.73 m² to slow progression of kidney disease

[C9] ASSUMPTIONS: kidney_transplant = False (assumed: exclusion in UKKA 2023 use.people_with_type_2_dm.1 (1A), p.3 not mentioned); primary_kidney_disease = other (assumed: exclusion in UKKA 2023 use.people_with_type_2_dm.1 (1A), p.3 not mentioned); dialysis = False (assumed: eGFR 40.0 and dialysis not mentioned)

[C10] CAVEATS: stop: an SGLT2 inhibitor if pregnant = True — UKKA 2023 implementation.children_pregnancy_and_breastfeeding.2 (2D), p.5; temporarily withhold: an SGLT2 inhibitor (temporarily, while treating acute pyelonephritis or urosepsis (sick-day guidance)) if on_sglt2i = True and acute_illness = True — UKKA 2023 implementation.urinary_tract_infection.1 (1C), p.5; avoid / do not use: an SGLT2 inhibitor (do not use in women who are breastfeeding) if sex = female and breastfeeding = True — UKKA 2023 implementation.children_pregnancy_and_breastfeeding.3 (2D), p.5; temporarily withhold: an SGLT2 inhibitor (temporarily during acute illness (sick-day guidance)) if on_sglt2i = True and acute_illness = True — UKKA 2023 implementation.acute_kidney_injury_hypovolaemia_and_potassium.5 (1C), p.4; stop: an SGLT2 inhibitor if dka_episode = True and on_sglt2i = True — UKKA 2023 implementation.diabetic_ketoacidosis.3 (1A), p.4

[C11] WHY (guideline rationale): [UKKA 2023 rationale, p.5] CREDENCE, DAPA-CKD and EMPA-KIDNEY have consistently shown that SGLT-2 inhibition significantly and importantly reduces the risk of progression of CKD in broad ranges of people with CKD, including in people with diabetic kidney disease and kidney disease of non-diabetic aetiology [1–4]. SGLT-2 inhibitors also reduce risk of acute kidney injury and cardiovascular disease [4, 5]. Participants were enrolled down to an estimated glomerular filtration rate (eGFR) of 20 mL/min/1.73 m² , and there is no evidence that the beneficial effects of SGLT-2 inhibition on kidney disease progression or cardiovascular risk are attenuated across the spectrum of eGFR studied [4]. In EMPA-KIDNEY, participants we

[C12] WHY (guideline rationale): [UKKA 2023 rationale, p.12] Data from CKD trials include many hundreds of participants with an eGFR below 20 mL/min/1.73 m² [1–3]. Continued use of SGLT-2 inhibitors until the need for dialysis or kidney transplantation was the practice in these trials, which have confirmed benefits exceed any harms. In subgroup analyses, kidney benefits are unmodified by baseline eGFR. At a population level, people with a low eGFR are at highest absolute risk of kidney failure, and are therefore most likely to benefit (in absolute terms).

[C13] WHY (guideline rationale): [UKKA 2023 rationale, p.16] Multiple small-scale randomised controlled trials provide evidence that SGLT-2 inhibition is safe in a population presenting to hospital with acute decompensated heart failure (ADHF) [55–59]. Furthermore, the moderate-sized EMPULSE trial demonstrates that individuals treated with SGLT-2 inhibition for ADHF are more likely to yield clinical benefit than those treated with placebo [60]. Trials in ADHF enrolled people with eGFR > 15 mL/ min/1.73 m² , with the largest trial (EMPULSE) enrolling those with eGFR ≥ 20 mL/min/1.73 m² . More evidence from large, well-conducted randomised controlled trials (such as the DAPA ACT HF-TIMI 68 trial [61]) will provide more comprehensive evidence to support

[C14] OTHER RETRIEVED GUIDELINE TEXT (not checked against this patient; use only as background): [UKKA 2023 use.people_with_type_2_dm.2, p.3] We suggest initiating SGLT-2 inhibition to modify cardiovascular risk and slow rate of kidney function decline in people with an eGFR > 45–60 mL/min/1.73 m² and a uACR of < 25 mg/mmol, recognising effects on glycaemic control will be limited

[C15] OTHER RETRIEVED GUIDELINE TEXT (not checked against this patient; use only as background): [UKKA 2023 use.people_without_dm.1, p.3] We recommend initiating SGLT-2 inhibition in people with chronic kidney disease, irrespective of primary kidney disease, for any of the following clinical scenarios: (a) eGFR of ≥ 20 mL/min/1.73 m² and a urinary albumin-to-creatinine ratio (uACR) of ≥ 25 mg/mmol (b) Symptomatic heart failure, irrespective of ejection fraction [Footnote a: excludes people with polycystic kidney disease, type 1 diab

REFERENCE:
Type 2 diabetes: Yes, initiate an SGLT2 inhibitor (eGFR 20–45; UKKA, 1A). | Type 1 diabetes: Do not start in primary care; consider referral to the specialist diabetes team, which alone should initiate it (eGFR >= 20 and uACR >= 25 despite max ACEi).

ANSWER:
[UKKA 2023 use.people_with_type_2_dm.1] recommends starting an SGLT2 inhibitor for this patient with diabetes and CKD (eGFR 40, uACR 30 mg/mmol). Since the patient meets the criteria of an eGFR between 20.0–45.0 mL/min/1.73m² and has type 2 diabetes, the guideline suggests initiating SGLT-2 inhibition. If the patient is already taking an SGLT2 inhibitor, [UKKA 2023 implementation.people_with_or_without_dm_excluding_type_1.4] recommends continuing it until the need for dialysis or kidney transplantation arises, provided the patient is not on dialysis or has undergone a kidney transplant.
