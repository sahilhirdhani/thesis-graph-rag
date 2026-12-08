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

### R196
QUESTION:
An 86-year-old with CKD G4 and anaemia of CKD has several serious comorbidities. Should ESA treatment be given?
Clarifying question: Does the patient have iron deficiency?
Clinician's answer: The condition is uncertain.

CONTEXT (16 items):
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

[C5] DOES NOT APPLY TO THIS PATIENT (a stated fact rules it out): [NICE NG203 1.8.1] p.42: avoid / do not use: an erythropoiesis-stimulating agent (ESA) (do not start ESA with absolute iron deficiency without also managing the iron deficiency)
does not apply because: requires iron_deficiency = True, but the patient has iron_deficiency = no
text: ESA (erythropoietic stimulating agent) therapy should not be started in the presence of absolute iron deficiency without also managing the iron deficiency.

[C6] APPLIES ONLY IF (a condition that cannot be checked from the facts): [NICE NG203 1.8.5] grade [2006], p.42: start / offer: an erythropoiesis-stimulating agent (ESA) (start a trial of anaemia correction when uncertain whether comorbidities or prognosis would negate benefit from ESAs)
met: anaemia = True ✓
text: Start a trial of anaemia correction when there is uncertainty over whether the presence of comorbidities, or the prognosis, would negate benefit from correcting the anaemia with ESAs.
only if: uncertainty over whether comorbidities or prognosis would negate benefit

[C7] APPLIES ONLY IF (a condition that cannot be checked from the facts): [NICE NG203 1.8.4] grade [2006], p.42: avoid / do not use: an erythropoiesis-stimulating agent (ESA) (ESAs need not be administered if comorbidities or prognosis are likely to negate benefits of correcting anaemia)
met: anaemia = True ✓
text: ESAs need not be administered if the presence of comorbidities, or the prognosis, is likely to negate the benefits of correcting the anaemia.
only if: comorbidities or prognosis likely to negate benefits of correcting anaemia

[C8] APPLIES ONLY IF (a condition that cannot be checked from the facts): [NICE NG203 1.9.1] grade [2006], p.45: start / offer: an erythropoiesis-stimulating agent (ESA) (if likely to benefit in terms of quality of life and physical function)
met: anaemia = True ✓
text: Offer treatment with ESAs to adults, children and young people with anaemia of CKD who are likely to benefit in terms of quality of life and physical function.
only if: likely to benefit in terms of quality of life and physical function

[C9] APPLIES ONLY IF (a condition that cannot be checked from the facts): [NICE NG203 1.8.18] grade [2006], p.44: advise on: an erythropoiesis-stimulating agent (ESA) (take into account preferences on administration, dose frequency, pain, supply and storage when prescribing ESA)
met: applies to everyone with CKD
text: When prescribing ESA therapy, take into account the person's preferences about supervised- or self-administration, dose frequency, pain on injection, method of supplying ESA and storage.
only if: prescribing ESA therapy

[C10] APPLIES ONLY IF (a condition that cannot be checked from the facts): [NICE NG203 1.9.22] grade [2015], p.54: start / offer: an erythropoiesis-stimulating agent (ESA) (offer ESA therapy if needed after discussing iron therapy results)
met: applies to everyone with CKD
text: Discuss the results of the iron therapy with the person or, if appropriate, with their family or carers and offer ESA therapy if needed (see recommendation 1.9.1).
only if: ESA therapy needed after iron therapy

[C11] EXCEPTION (when its conditions hold): avoid / do not use: an erythropoiesis-stimulating agent (ESA) (ESAs need not be administered if comorbidities or prognosis are likely to negate benefits of correcting anaemia) [NICE NG203 1.8.4] overrides start / offer: an erythropoiesis-stimulating agent (ESA) (start a trial of anaemia correction when uncertain whether comorbidities or prognosis would negate benefit from ESAs) [NICE NG203 1.8.5]; start / offer: an erythropoiesis-stimulating agent (ESA) (if likely to benefit in terms of quality of life and physical function) [NICE NG203 1.9.1]; aim for: an erythropoiesis-stimulating agent (ESA) (adjust ESA dose and frequency by duration/route to keep rate of Hb increase between 10 and 20 g/litre/month) [NICE NG203 1.9.9] and 2 more

[C12] CAVEATS: reduce the dose of: an erythropoiesis-stimulating agent (ESA) (decrease ESA dose and/or frequency when Hb is above 115 g/litre) if on_esa = True and haemoglobin > 115.0 g/L — NICE NG203 1.9.16 ([2006, amended 2011]), p.50

[C13] WHY (guideline rationale): [NICE NG203 rationale, p.49] In the 2015 guideline, an aspirational Hb range between 100 and 120 g/litre was recommended for adults, young people and children aged 2 years and over. For children under 2 years, the Hb range was between 95 and 115 g/litre. These were based on evidence for adults. In 2020, the committee reviewed the evidence specifically for children and young people. The only evidence for this population came from a single small low-quality study, comparing the effects of a high and low Hb target on left ventricular mass index. No difference in effect was found. Given the lack of evidence, the committee agreed that the recommendations made in 2015 should not be changed. The 2015 guideline recommended usin

[C14] WHY (guideline rationale): [NICE NG203 rationale, p.49] Full details of the evidence and the committee's discussion are in evidence review J: aspirational haemoglobin target range for children and young people with CKD.

[C15] OTHER RETRIEVED GUIDELINE TEXT (not checked against this patient; use only as background): [NICE NG203 1.8.4, p.42] ESAs need not be administered if the presence of comorbidities, or the prognosis, is likely to negate the benefits of correcting the anaemia.

[C16] OTHER RETRIEVED GUIDELINE TEXT (not checked against this patient; use only as background): [NICE NG203 1.8.6, p.43] If a trial of ESA therapy is carried out, assess the effectiveness of the trial after an agreed interval. Agree with the person with anaemia of CKD (and their families and carers, if appropriate) whether or not to continue ESA therapy.

REFERENCE:
Start a trial of anaemia correction with an ESA and assess its effectiveness after an agreed interval (NICE 1.8.5–1.8.6).

ANSWER:
Given the patient's uncertain condition and multiple serious comorbidities, the decision to start ESA treatment should be carefully considered. According to [NICE NG203 1.8.5], if there is uncertainty over whether comorbidities or prognosis would negate the benefit from ESAs, a trial of anaemia correction should be started. However, [NICE NG203 1.8.4] advises that ESAs need not be administered if comorbidities or prognosis are likely to negate the benefits of correcting anaemia. If the patient's comorbidities or prognosis are indeed likely to negate the benefits, ESA treatment should be avoided. The clinician should also consider the patient's quality of life and physical function [NICE NG203 1.9.1], and the specific route and dose of ESA administration [NICE NG203 1.9.7, 1.9.9]. If the patient has uncertain comorbidities or prognosis, a trial of ESA therapy should be initiated, but if the comorbidities or prognosis are likely to negate the benefits, ESA treatment should not be started.

---

### R197
QUESTION:
A 12-year-old with CKD and no diabetes. Should an ACE inhibitor or ARB be started, and does the child need specialist referral?
Clarifying question: What is the patient's urine albumin-to-creatinine ratio (ACR) in mg/mmol?
Clinician's answer: The ACR is 30–70 mg/mmol.
Clarifying question: What is the patient's current eGFR (in mL/min/1.73m²)?
Clinician's answer: As I said: The ACR is 30–70 mg/mmol. Nothing else is known.

CONTEXT (25 items):
[C1] APPLIES TO THIS CASE: [ADA 2025 11.9] grade A, p.2: refer for: referral to nephrology
met: eGFR < 30.0 mL/min/1.73m² ✓
text: Individuals should be referred for evaluation by a nephrologist if they have continuously increasing urinary albumin levels and/or continuously decreasing eGFR and/or if the eGFR is <30 mL/min/1.73 m².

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

[C6] WOULD APPLY DEPENDING ON UNKNOWN FACTS: [KDIGO 2024 PP3.6.7] grade n/a, p.44: continue: an ACE inhibitor or ARB (even when eGFR falls below 30 ml/min per 1.73 m²)
met: eGFR < 30.0 mL/min/1.73m² ✓
text: Continue ACEi or ARB in people with CKD even when the eGFR falls below 30 ml/min per 1.73 m².
applies only if: on_rasi = True (not known for this patient)

[C7] WOULD APPLY DEPENDING ON UNKNOWN FACTS: [KDIGO 2024 PP2.2.1] grade n/a, p.41: refer for: referral to nephrology (5-year kidney failure risk 3–5% can be used, in addition to eGFR/ACR criteria)
met: applies to everyone with CKD
text: A 5-year kidney failure risk of 3%–5% can be used to determine need for nephrology referral in addition to criteria based on eGFR or urine ACR, and other clinical considerations.
applies only if: kfre_5yr ≥ 3.0 % (not known for this patient)

[C8] WOULD APPLY DEPENDING ON UNKNOWN FACTS: [ADA 2025 11.10] grade B, p.3: refer for: referral to nephrology (refer)
met: applies to everyone with CKD
text: Refer to a nephrologist for uncertainty about the etiology of kidney disease, difficult management issues, and rapidly progressing kidney disease.
applies only if: egfr_rapid_decline = True (not known for this patient)

[C9] WOULD APPLY DEPENDING ON UNKNOWN FACTS: [KDIGO 2024 PP3.6.6] grade n/a, p.44: start / offer: an ACE inhibitor or ARB (consider starting RASi (ACEi or ARB) for specific indications such as hypertension)
met: applies to everyone with CKD
text: Consider starting people with CKD with normal to mildly increased albuminuria (A1) on RASi (ACEi or ARB) for specific indications (e.g., to treat hypertension or heart failure with low ejection fraction).
applies only if: uacr_a_category = A1 AND hypertension = True (not known for this patient)

[C10] DOES NOT APPLY TO THIS PATIENT (a stated fact rules it out): [NICE NG203 1.6.6] p.32: start / offer: an ACE inhibitor or ARB (titrated to the highest licensed dose tolerated (source text says 'mg/mol', read as mg/mmol))
does not apply because: requires uACR ≥ 70.0 mg/mmol, but the patient has uACR < 70 mg/mmol
text: For children and young people with CKD but without diabetes: • offer an ARB or an ACE inhibitor (titrated to the highest licensed dose that they can tolerate) if ACR is 70 mg/mol or more • monitor in line with recommendations 1.3.1 and 1.3.2 if ACR is above 30 mg/ mmol but below 70 mg/mmol; consider discussing with a nephrologist if eGFR declines or ACR increases.

[C11] DOES NOT APPLY TO THIS PATIENT (a stated fact rules it out): [ADA 2025 11.4a] p.1: start / offer: an ACE inhibitor or ARB (strongly recommended, to maximally tolerated dose (Grade A))
does not apply because: requires has_diabetes = True, but the patient has diabetes_type = none
text: In nonpregnant people with diabetes and hypertension, either an ACE inhibitor or an angiotensin receptor blocker (ARB) is recommended for those with moderately increased albuminuria (UACR 30–299 mg/g creatinine) and is strongly recommended for those with severely increased albuminuria (UACR ≥300 mg/g creatinine) and/or eGFR <60 mL/min/1.73 m² to maximally tolerated dose to prevent the progression

[C12] DOES NOT APPLY TO THIS PATIENT (a stated fact rules it out): [NICE NG203 1.6.8] p.33: refer for: referral to nephrology (for nephrology assessment)
does not apply because: requires age_group = adult, but the patient has age = 12 years; requires uACR ≥ 70.0 mg/mmol, but the patient has uACR < 70 mg/mmol
text: For adults with CKD but without diabetes: • refer for nephrology assessment and offer an ARB or an ACE inhibitor (titrated to the highest licensed dose that they can tolerate), if ACR is 70 mg/ mmol or more • monitor in line with recommendations 1.3.1 and 1.3.2 if ACR is above 30 but below 70 mg/mmol; consider discussing with a nephrologist if eGFR declines or ACR increases.

[C13] DOES NOT APPLY TO THIS PATIENT (a stated fact rules it out): [NICE NG203 1.6.8] p.33: start / offer: an ACE inhibitor or ARB (titrated to highest tolerated licensed dose)
does not apply because: requires age_group = adult, but the patient has age = 12 years; requires uACR ≥ 70.0 mg/mmol, but the patient has uACR < 70 mg/mmol
text: For adults with CKD but without diabetes: • refer for nephrology assessment and offer an ARB or an ACE inhibitor (titrated to the highest licensed dose that they can tolerate), if ACR is 70 mg/ mmol or more • monitor in line with recommendations 1.3.1 and 1.3.2 if ACR is above 30 but below 70 mg/mmol; consider discussing with a nephrologist if eGFR declines or ACR increases.

[C14] DOES NOT APPLY TO THIS PATIENT (a stated fact rules it out): [NICE NG203 1.6.5] p.32: start / offer: an ACE inhibitor or ARB (titrated to highest licensed dose tolerated)
does not apply because: requires has_diabetes = True, but the patient has diabetes_type = none
text: For children and young people with CKD and diabetes (type 1 or type 2), offer an ARB or an ACE inhibitor (titrated to the highest licensed dose that they can tolerate) if ACR is 3 mg/mmol or more.

[C15] DOES NOT APPLY TO THIS PATIENT (a stated fact rules it out): [NICE NG203 1.6.21] p.37: reduce the dose of: an ACE inhibitor or ARB (reduce RAS antagonist to a previously tolerated lower dose if no other cause is found)
does not apply because: requires age_group = adult, but the patient has age = 12 years
text: If an adult's eGFR change is 25% or more, or the change in serum creatinine is 30% or more: • investigate other causes of a deterioration in kidney function, such as volume depletion or concurrent medication (for example, NSAIDs) • if no other cause for the deterioration in kidney function is found, stop the renin–angiotensin system antagonist or reduce the dose to a previously tolerated lower dos

[C16] APPLIES ONLY IF (a condition that cannot be checked from the facts): [KDIGO 2024 PP5.1.2] grade n/a, p.51: refer for: referral to nephrology (PCR ≥200 mg/g confirmed on repeat first morning void sample when well and not during menstruation)
met: age_group = child ✓
text: Refer children and adolescents to specialist kidney care services in the following circumstances: • an ACR of 30 mg/g (3 mg/mmol) or a PCR of 200 mg/g (20 mg/mmol) or more, confirmed on a repeat first morning void sample, when well and not during menstruation, • persistent hematuria, • any sustained decrease in eGFR, • hypertension, • kidney outflow obstruction or anomalies of the kidney and urinary tract, • known or suspected CKD, or • recurrent urinary tract infection.
only if: PCR ≥200 mg/g confirmed on repeat first morning void sample when well and not during menstruation

[C17] APPLIES ONLY IF (a condition that cannot be checked from the facts): [UKKA 2023 implementation.people_with_or_without_dm_excluding_type_1.2] grade 1A, p.4: start / offer: an ACE inhibitor or ARB (single agent RAS blockade in combination with SGLT-2 inhibition, wherever indicated and tolerated)
met: diabetes_type ≠ T1 ✓
text: We recommend using clinically appropriate single agent renin-angiotensin-system (RAS) blockade in combination with SGLT-2 inhibition, wherever RAS blockade is indicated and tolerated
only if: RAS blockade indicated and tolerated (used with an SGLT2i)

[C18] APPLIES ONLY IF (a condition that cannot be checked from the facts): [ADA 2025 11.10] grade B, p.3: refer for: referral to nephrology (refer for uncertainty about etiology of kidney disease or difficult management issues)
met: applies to everyone with CKD
text: Refer to a nephrologist for uncertainty about the etiology of kidney disease, difficult management issues, and rapidly progressing kidney disease.
only if: uncertainty about the etiology of kidney disease or difficult management issues

[C19] APPLIES ONLY IF (a condition that cannot be checked from the facts): [NICE NG203 1.5.7] grade [2021], p.26: refer for: referral to nephrology (discuss management with a specialist by letter, email, telephone or virtual meeting)
met: applies to everyone with CKD
text: Consider discussing management with a specialist by letter, email, telephone, or virtual meeting, if there are concerns but the person with CKD does not need to see a specialist.
only if: clinical concerns present without meeting criteria for in-person specialist review

[C20] APPLIES ONLY IF (a condition that cannot be checked from the facts): [NICE NG203 1.5.6] grade [2021], p.26: refer for: referral to nephrology (specialist assessment for any decrease in eGFR)
met: age_group = child ✓
text: Refer children and young people with CKD for specialist assessment if they have any of the following: • an ACR of 3 mg/mmol or more, confirmed on a repeat early morning urine sample • haematuria • any decrease in eGFR • hypertension • known or suspected rare or genetic causes of CKD • suspected renal artery stenosis • renal outflow obstruction.
only if: any decrease in eGFR

[C21] CAVEATS: avoid / do not use: an ACE inhibitor or ARB (avoid antihypertensives harmful in pregnancy; switch before conception) if childbearing_potential = True and reliable_contraception = False — ADA 2025 11.6 (B), p.2; stop: an ACE inhibitor or ARB (consider discontinuing) if on_rasi = True and symptomatic_hypotension = True — KDIGO 2024 PP3.6.5, p.44; reduce the dose of: an ACE inhibitor or ARB (consider reducing the dose) if on_rasi = True and hyperkalemia_uncontrolled = True — KDIGO 2024 PP3.6.5, p.44

[C22] WHY (guideline rationale): [NICE NG203 rationale, p.35] The interventions recommended are intended to improve a range of outcomes, including rates of progression to end-stage renal disease. There was evidence for adults, but not for children and young people. Paediatric experts on the committee agreed that the evidence for adults was also applicable to children and young people. Therefore, the committee did not make separate recommendations for different age groups. The evidence for adults covered people with proteinuria or albuminuria, and included people with diabetes. This allowed the committee to make separate recommendations for people with and without diabetes. In the committee's experience, many people with diabetes and CKD are frail, or a

[C23] WHY (guideline rationale): [ADA 2025 rationale, p.10] Health care professionals should consider referral to a nephrologist if the individual with diabetes has continuously rising UACR levels and/or continuously declining eGFR, if there is uncertainty about the etiology of kidney disease, for difficult management issues (anemia, secondary hyperparathyroidism, significant increases in albuminuria despite good blood pressure management, metabolic bone disease, resistant hypertension, or electrolyte disturbances), or when there is advanced kidney disease (eGFR <30 mL/min/1.73 m² ) requiring discussion of renal replacement therapy for ESKD (1). The threshold for referral may vary depending on the frequency with which a health care professional encou

[C24] WHY (guideline rationale): [KDIGO 2024 rationale, p.86] Pediatric considerations. Work from the CKiD group (2015) provides a risk calculator for disease progression, using age, sex, glomerular versus nonglomerular disease, eGFR, hypertension and laboratory parameters (calculator available at https://www. Figure 15 | Transition from an estimated glomerular filtration rate (eGFR)-based to a risk-based approach to chronic kidney disease care. KF, kidney failure.

[C25] WHY (guideline rationale): [NICE NG203 rationale, p.29] If the 4-variable Kidney Failure Risk Equation can be built into laboratory computer systems, as part of how eGFR and ACR results are returned to GPs, there should be no difficulty in implementing the recommendations. Because the calculation requires both an eGFR and ACR value, it can only be produced if the GP requests both those measurements. These recommendations are intended to provide additional information to supplement eGFR and ACR values, rather than changing how often these values are requested by GPs. There may be particular difficulties for laboratories that store eGFR and ACR values on separate systems that cannot automatically communicate. In this situation, calculations may hav

REFERENCE:
Do not start; monitor and consider discussing with a nephrologist (NICE 1.6.6). Refer for specialist assessment, since ACR is 3 mg/mmol or more (NICE 1.5.6).

ANSWER:
The patient should be referred for evaluation by a nephrologist [ADA 2025 11.9] due to the eGFR being <30 mL/min/1.73m². An ACE inhibitor or ARB should be started [KDIGO 2024 R3.6.1] as the patient has moderately increased albuminuria (ACR 30–70 mg/mmol) and no diabetes. If there is a sustained decrease in eGFR, the patient should be referred to nephrology [KDIGO 2024 PP5.1.2]. The decision to start an ACE inhibitor or ARB should be made based on the patient's albuminuria category and eGFR, but the specific category is not known for this patient. If the patient has a persistent hematuria or any other specific indications listed in the KDIGO guidelines, a referral to nephrology should also be considered [KDIGO 2024 PP5.1.2].

---

### R198
QUESTION:
A patient with CKD G3b needs a procedure with iodinated contrast. How should the contrast-associated AKI risk be handled, according to KDIGO 2024?

CONTEXT (3 items):
[C1] DOES NOT APPLY TO THIS PATIENT (a stated fact rules it out): [KDIGO 2024 PP4.4.2.1] p.50: start / offer: contrast media (preferentially offer American College of Radiology group II and III gadolinium-based contrast agents)
does not apply because: requires eGFR < 30.0 mL/min/1.73m², but the patient has eGFR not stated; requires ckd_g_category in ['G4', 'G5'], but the patient has eGFR not stated
text: For people with GFR <30 ml/min per 1.73 m² (CKD G4–G5) who require gadolinium-containing contrast media, preferentially offer them American College of Radiology group II and III gadolinium-based contrast agents.

[C2] APPLIES ONLY IF (a condition that cannot be checked from the facts): [KDIGO 2024 PP4.4.1.1] grade n/a, p.50: test with: contrast media (assess risk for AKI using validated tools when receiving intra-arterial contrast for cardiac procedures)
met: contrast_procedure = True ✓
text: Assess the risk for AKI in people with CKD receiving intra-arterial contrast for cardiac procedures using validated tools.
only if: receiving intra-arterial contrast for cardiac procedures

[C3] OTHER RETRIEVED GUIDELINE TEXT (not checked against this patient; use only as background): [KDIGO 2024 PP4.4.1.1, p.50] Assess the risk for AKI in people with CKD receiving intra-arterial contrast for cardiac procedures using validated tools.

REFERENCE:
Intra-arterial, cardiac procedure: Assess the risk of AKI using validated tools (PP4.4.1.1). | Intravenous, elective investigation: Manage according to the radiology societies' consensus statements for people with GFR < 60 (PP4.4.1.2).

ANSWER:
The recommendation from KDIGO 2024 does not apply to this patient because their eGFR is not stated and they do not have CKD G4 or G5. However, if the patient is receiving intra-arterial contrast for cardiac procedures, the guideline suggests assessing the risk for AKI using validated tools.

---

### R199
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
Screen twice a year for malnutrition with a validated tool (PP5.2.3.2), and offer medical nutrition therapy if signs of malnutrition are found (PP5.2.3.3).

ANSWER:
According to KDIGO 2024, screening for malnutrition should be considered for patients with CKD G4–G5, aged >65, poor growth, or symptoms such as involuntary weight loss, frailty, or poor appetite, with screening recommended twice annually using a validated assessment tool [KDIGO 2024 PP5.2.3.2]. If the patient falls into one of these categories, screening for malnutrition is advised. If not, the guideline does not specifically address screening frequency for other stages of CKD, but general recommendations focus on patient education and dietary advice [KDIGO 2024 PP3.3.1, PP3.3.2, PP5.5.1, PP5.3.2].

---

### R200
QUESTION:
A patient with diabetes and CKD (eGFR 40, uACR 30 mg/mmol) is on a maximum tolerated ACE inhibitor. Should an SGLT2 inhibitor be started, according to UKKA 2023?

CONTEXT (6 items):
[C1] ADA 2024 11.5b | Treatment
For people with type 2 diabetes and CKD, use of an SGLT2 inhibitor is recommended to reduce CKD progression and cardiovascular events in individuals with eGFR ≥20 mL/min/ 1.73 m² and urinary albumin ranging from normal to 200 mg/g creatinine.

[C2] ADA 2024 | Interventions > Selection of glucose-lowering drugs in CKD
In sum, for people with type 2 diabetes and diabetic kidney disease, use of an SGLT2 inhibitor is recommended to reduce CKD progression and cardiovascular events in people with an eGFR ≥20 mL/ min/1.73 m² . Of note, GLP-1 RAs may also be used at low eGFR for cardiovascular protection but may require dose adjustment

[C3] NICE NG203 1.6.9 | 1.6 Pharmacotherapy
For SGLT2 inhibitors recommended as options for treating CKD in adults if they are an add-on to optimised standard care (that is, the highest tolerated licensed dose of an ACE inhibitor or ARB, unless they are contraindicated), and the person has an eGFR of: • 20 ml/min/1.73 m² to less than 45 ml/min/1.73 m² or • 45 ml/min/1.73 m² to 90 ml/min/1.73 m², and either: － an ACR of 22.6 mg/mmol or more, or － type 2 diabetes. See NICE's technology appraisal guidance on: • dapagliflozin (TA1075, 2025) • empagliflozin (TA942, 2023).

[C4] ADA 2025 11.5a | Treatment
For people with type 2 diabetes and CKD, use of a sodium–glucose cotransporter 2 (SGLT2) inhibitor with demonstrated benefit is recommended to reduce CKD progression and cardiovascular events in individuals with eGFR ≥20 mL/min/1.73 m².

[C5] ADA 2024 11.5a | Treatment
For people with type 2 diabetes and CKD, use of a sodium–glucose cotransporter 2 (SGLT2) inhibitor is recommended to reduce CKD progression and cardiovascular events in individuals with eGFR ≥20 mL/min/ 1.73 m² and urinary albumin ≥200 mg/g creatinine.

[C6] ADA 2025 | Interventions > Selection of glucose-lowering drugs in CKD
In sum, for people with type 2 diabetes and CKD, use of an SGLT2 inhibitor is recommended to reduce CKD progression and cardiovascular events in people with an eGFR ≥20 mL/min/ Of note, GLP-1 RAs may also be used at low eGFR for cardiovascular protection but may require dose adjustment

REFERENCE:
Type 2 diabetes: Yes, initiate an SGLT2 inhibitor (eGFR 20–45; UKKA, 1A). | Type 1 diabetes: Do not start in primary care; consider referral to the specialist diabetes team, which alone should initiate it (eGFR >= 20 and uACR >= 25 despite max ACEi).

ANSWER:
The provided guidelines do not explicitly address the specific scenario of a patient with an eGFR of 40 and a uACR of 30 mg/mmol who is already on a maximum tolerated ACE inhibitor. The guidelines suggest that SGLT2 inhibitors are recommended for patients with an eGFR ≥20 mL/min/1.73 m² and a urinary albumin level of 200 mg/g creatinine or higher, but do not provide clear guidance for the exact uACR of 30 mg/mmol. Therefore, there is insufficient evidence to definitively recommend starting an SGLT2 inhibitor in this case.
