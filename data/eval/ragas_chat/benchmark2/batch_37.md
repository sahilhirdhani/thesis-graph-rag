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

### R181
QUESTION:
Does NICE NG203 recommend vitamin C, folic acid or carnitine supplements to help treat anaemia of CKD?

CONTEXT (25 items):
[C1] APPLIES TO THIS CASE: [NICE NG203 1.4.9] grade [2014], p.24: avoid / do not use: dietary protein intake (do not offer low-protein diets (< 0.6-0.8 g/kg/day))
met: age_group = adult ✓
text: Do not offer low-protein diets (dietary protein intake less than 0.6 to 0.8 g/kg/ day) to adults with CKD.

[C2] APPLIES TO THIS CASE: [NICE NG203 1.4.7] grade [2008, amended 2014], p.24: advise on: dietary phosphate intake (appropriate to severity of CKD)
met: applies to everyone with CKD
text: Offer dietary advice about potassium, phosphate, calorie and salt intake appropriate to the severity of CKD.

[C3] APPLIES TO THIS CASE: [NICE NG203 1.4.11] grade [2014], p.24: advise on: patient education (access to medical data through information systems to support self-management)
met: age_group = adult ✓
text: Give adults access to their medical data (including diagnosis, comorbidities, test results, treatments and correspondence) through information systems, such as Patients Know Best, to encourage and help them to self-manage their CKD.

[C4] APPLIES TO THIS CASE: [NICE NG203 1.7.4] grade [2015], p.42: avoid / do not use: iron status tests (do not use transferrin saturation or serum ferritin alone to assess iron deficiency)
met: applies to everyone with CKD
text: Do not request transferrin saturation or serum ferritin measurement alone to assess iron deficiency status in people with anaemia of CKD.

[C5] APPLIES TO THIS CASE: [NICE NG203 1.9.11] grade [2021], p.48: aim for: the haemoglobin target (maintain aspirational Hb 100 to 120 g/litre; avoid Hb above 120 g/litre; adjust ESA when Hb is within 5 g/litre of limits)
met: anaemia = True ✓; age ≥ 2.0 years ✓
text: Do not routinely correct Hb to normal levels with ESAs in adults, children and young people with anaemia of CKD. • Typically maintain the aspirational Hb range between 100 and 120 g/litre for adults, young people and children aged 2 years and over, and between 95 and 115 g/litre for children under 2 years, reflecting the lower normal range in that age group. • To keep the Hb level within the aspirational range, do not wait until Hb levels are outside the aspirational range before adjusting treat

[C6] APPLIES TO THIS CASE: [NICE NG203 1.10.10] grade [2015], p.58: advise on: patient education (evaluate and discuss the risks and benefits of red cell transfusion with the person or, if appropriate, their family or carers)
met: applies to everyone with CKD
text: Evaluate and discuss the risks and benefits of red cell transfusion with the person or, if appropriate, with their family or carers.

[C7] APPLIES TO THIS CASE: [NICE NG203 1.11.2] grade [2013], p.58: advise on: dietary phosphate intake (Tailor advice on dietary phosphate management to the person's learning needs and preferences)
met: applies to everyone with CKD
text: Tailor advice on dietary phosphate management to the person's learning needs and preferences, rather than using a generalised or complex multicomponent programme of delivery.

[C8] APPLIES TO THIS CASE: [NICE NG203 1.9.7] grade [2006], p.47: advise on: an erythropoiesis-stimulating agent (ESA) (agree and revise route of ESA administration considering population, pain, frequency, preferences, efficacy and cost)
met: anaemia = True ✓
text: Agree the route of administration of ESAs between the person with anaemia of CKD and the prescriber, and revise as appropriate. Take into account the following factors: • patient population (for example, people having haemodialysis) • pain of injection • frequency of administration • the person's lifestyle and preferences • efficacy (for example, subcutaneous compared with intravenous administration, or long-acting compared with short-acting preparations) • cost of medicine supply.

[C9] WOULD APPLY DEPENDING ON UNKNOWN FACTS: [NICE NG203 1.10.3] grade [2006], p.56: monitor: haemoglobin monitoring (Every 2 to 4 weeks in induction phase, every 1 to 3 months in maintenance phase, and more frequently after ESA dose adjustment)
met: anaemia = True ✓
text: In adults, children and young people with anaemia of CKD, monitor Hb: • every 2 to 4 weeks in the induction phase of ESA therapy • every 1 to 3 months in the maintenance phase of ESA therapy • more frequently after an ESA dose adjustment • in a clinical setting chosen in discussion with the person, taking into account their convenience and local healthcare systems.
applies only if: on_esa = True (not known for this patient)

[C10] WOULD APPLY DEPENDING ON UNKNOWN FACTS: [NICE NG203 1.9.21] grade [2015], p.54: start / offer: iron therapy (offer IV iron therapy; offer oral iron only if IV iron is contraindicated or declined after discussion)
met: anaemia = True ✓
text: Offer iron therapy to adults, children and young people with anaemia of CKD who are iron deficient and who are not receiving ESA therapy, before discussing ESA therapy. (In August 2021, this was an off-label use of intravenous iron products for some ages of children and young people. See NICE's information on prescribing medicines). • Discuss the risks and benefits of treatment options. Take into account the person's choice. • For people who are not having haemodialysis, consider a trial of oral
applies only if: iron_deficiency = True AND on_esa = False AND dialysis_modality = haemodialysis (not known for this patient)

[C11] WOULD APPLY DEPENDING ON UNKNOWN FACTS: [NICE NG203 1.9.23] grade [2015], p.55: start / offer: iron therapy (offer intravenous iron therapy; discuss risks, benefits and choice)
met: anaemia = True ✓; age_group = adult ✓
text: Offer iron therapy to adults, children and young people with anaemia of CKD who are iron deficient and who are receiving ESA therapy. (In August 2021, this was an off-label use of intravenous iron products for some ages of children and young people. See NICE's information on prescribing medicines). • Discuss the risks and benefits of treatment options. Take into account the person's choice. • For adults and young people, offer intravenous iron therapy. • For children who are having haemodialysis
applies only if: iron_deficiency = True AND on_esa = True (not known for this patient)

[C12] WOULD APPLY DEPENDING ON UNKNOWN FACTS: [NICE NG203 1.9.17] grade [2015], p.50: start / offer: iron therapy (offer iron (most adults need 500-1,000 mg) to achieve hypochromic RBC <6%, reticulocyte Hb >29 pg, or TSAT >20% and ferritin >100 micrograms/litre; IV iron requires resuscitation facilities)
met: anaemia = True ✓
text: Offer iron therapy to adults, children and young people with anaemia of CKD who are receiving ESAs to achieve: • percentage of hypochromic red blood cells less than 6% (unless ferritin is greater than 800 micrograms/litre) • reticulocyte Hb count or equivalent tests above 29 pg (unless serum ferritin is greater than 800 micrograms/litre). If these tests are not available or the person has thalassaemia or thalassaemia trait, iron therapy should maintain transferrin saturation greater than 20% and
applies only if: on_esa = True AND serum_ferritin ≤ 800.0 micrograms/L (not known for this patient)

[C13] WOULD APPLY DEPENDING ON UNKNOWN FACTS: [NICE NG203 1.1.21] grade [2021], p.13: test with: a urine ACR test (offer testing for CKD (structural renal tract disease, recurrent calculi, or prostatic hypertrophy))
met: age_group = adult ✓
text: Offer testing for CKD using eGFRcreatinine and ACR to adults with any of the following risk factors: • diabetes • hypertension • previous episode of acute kidney injury • cardiovascular disease (ischaemic heart disease, chronic heart failure, peripheral vascular disease or cerebral vascular disease) • structural renal tract disease, recurrent renal calculi or prostatic hypertrophy • multisystem diseases with potential kidney involvement, for example, systemic lupus erythematosus • gout • family
applies only if: urinary_outflow_obstruction = True (not known for this patient)

[C14] WOULD APPLY DEPENDING ON UNKNOWN FACTS: [NICE NG203 1.9.20] grade [2015], p.53: monitor: iron status tests (monitor marker of iron status every 1 to 3 months)
met: applies to everyone with CKD
text: Offer iron therapy to adults, children and young people receiving ESA maintenance therapy to keep their: • percentage of hypochromic red blood cells less than 6% (unless serum ferritin is greater than 800 micrograms/litre) • reticulocyte Hb count or equivalent tests above 29 pg (unless serum ferritin is greater than 800 micrograms/litre) • transferrin saturation level above 20% and serum ferritin level above 100 micrograms/litre (unless serum ferritin is greater than 800 micrograms/ litre). The
applies only if: on_esa = True AND dialysis_modality = haemodialysis (not known for this patient)

[C15] WOULD APPLY DEPENDING ON UNKNOWN FACTS: [NICE NG203 1.5.5] grade [2021], p.25: refer for: referral to nephrology (specialist assessment (ACR category A3 with haematuria))
met: age_group = adult ✓
text: Refer adults with CKD for specialist assessment (taking into account their wishes and comorbidities) if they have any of the following: • a 5-year risk of needing renal replacement therapy of greater than 5% (measured using the 4-variable Kidney Failure Risk Equation) • an ACR of 70 mg/mmol or more, unless known to be caused by diabetes and already appropriately treated (see recommendations 1.6.7 to 1.6.10) • an ACR of more than 30 mg/mmol (ACR category A3), together with haematuria • a sustaine
applies only if: uACR > 30.0 mg/mmol AND haematuria = True (not known for this patient)

[C16] WOULD APPLY DEPENDING ON UNKNOWN FACTS: [NICE NG203 1.6.8] grade [2021], p.33: monitor: monitoring eGFR and ACR (per 1.3.1/1.3.2; consider discussing with a nephrologist if eGFR declines or ACR increases)
met: age_group = adult ✓
text: For adults with CKD but without diabetes: • refer for nephrology assessment and offer an ARB or an ACE inhibitor (titrated to the highest licensed dose that they can tolerate), if ACR is 70 mg/ mmol or more • monitor in line with recommendations 1.3.1 and 1.3.2 if ACR is above 30 but below 70 mg/mmol; consider discussing with a nephrologist if eGFR declines or ACR increases.
applies only if: diabetes_type = none AND uACR > 30.0 mg/mmol AND uACR < 70.0 mg/mmol (not known for this patient)

[C17] DOES NOT APPLY TO THIS PATIENT (a stated fact rules it out): [NICE NG203 1.1.23] p.14: test with: a urine ACR test (consider testing for CKD)
does not apply because: requires age_group = child, but the patient has age not stated
text: Consider testing for CKD using eGFRcreatinine and ACR in children and young people with any of the following risk factors: • low birth weight (2,500 g or lower) • diabetes • hypertension • cardiac disease • structural renal tract disease or recurrent renal calculi • multisystem diseases with potential kidney involvement, for example, systemic lupus erythematosus • family history of end-stage renal

[C18] DOES NOT APPLY TO THIS PATIENT (a stated fact rules it out): [NICE NG203 1.1.23] p.14: test with: creatinine-based eGFR (consider testing for CKD)
does not apply because: requires age_group = child, but the patient has age not stated
text: Consider testing for CKD using eGFRcreatinine and ACR in children and young people with any of the following risk factors: • low birth weight (2,500 g or lower) • diabetes • hypertension • cardiac disease • structural renal tract disease or recurrent renal calculi • multisystem diseases with potential kidney involvement, for example, systemic lupus erythematosus • family history of end-stage renal

[C19] DOES NOT APPLY TO THIS PATIENT (a stated fact rules it out): [NICE NG203 1.11.9] p.60: start / offer: a phosphate binder (Calcium-based phosphate binder to control serum phosphate levels)
does not apply because: requires age_group = child, but the patient has age not stated
text: Offer children and young people with CKD stage 4 or 5 and hyperphosphataemia a calcium-based phosphate binder to control serum phosphate levels.

[C20] DOES NOT APPLY TO THIS PATIENT (a stated fact rules it out): [NICE NG203 1.5.6] p.26: refer for: referral to nephrology (specialist assessment for haematuria)
does not apply because: requires age_group = child, but the patient has age not stated
text: Refer children and young people with CKD for specialist assessment if they have any of the following: • an ACR of 3 mg/mmol or more, confirmed on a repeat early morning urine sample • haematuria • any decrease in eGFR • hypertension • known or suspected rare or genetic causes of CKD • suspected renal artery stenosis • renal outflow obstruction.

[C21] DOES NOT APPLY TO THIS PATIENT (a stated fact rules it out): [NICE NG203 1.6.6] p.32: monitor: monitoring eGFR and ACR (per 1.3.1/1.3.2; consider discussing with a nephrologist if eGFR declines or ACR increases)
does not apply because: requires age_group = child, but the patient has age not stated
text: For children and young people with CKD but without diabetes: • offer an ARB or an ACE inhibitor (titrated to the highest licensed dose that they can tolerate) if ACR is 70 mg/mol or more • monitor in line with recommendations 1.3.1 and 1.3.2 if ACR is above 30 mg/ mmol but below 70 mg/mmol; consider discussing with a nephrologist if eGFR declines or ACR increases.

[C22] DOES NOT APPLY TO THIS PATIENT (a stated fact rules it out): [NICE NG203 1.11.4] p.59: start / offer: dietary protein intake (Offer a nutritional supplement with a lower phosphate content if needed to maintain protein intake)
does not apply because: requires age_group = child, but the patient has age not stated
text: If a nutritional supplement is needed to maintain protein intake in children and young people with hyperphosphataemia, offer a supplement with a lower phosphate content, taking into account the person's preference and other nutritional requirements.

[C23] APPLIES ONLY IF (a condition that cannot be checked from the facts): [NICE NG203 1.11.8] grade [2021], p.60: start / offer: a phosphate binder (Consider switching to the next recommended phosphate binder if having problems taking the first one)
met: applies to everyone with CKD
text: If the person has problems taking the first phosphate binder offered, consider switching to the next recommended one (see recommendations 1.11.9 to 1.11.15).
only if: problems taking the first phosphate binder offered

[C24] APPLIES ONLY IF (a condition that cannot be checked from the facts): [NICE NG203 1.11.14] grade [2021], p.61: start / offer: a phosphate binder (Consider calcium carbonate if calcium acetate and sevelamer carbonate cannot be used and a calcium-based binder is needed)
met: applies to everyone with CKD
text: If calcium acetate and sevelamer carbonate cannot be used, consider: • sucroferric oxyhydroxide, for adults on dialysis if a calcium-based phosphate binder is not needed or • calcium carbonate, if a calcium-based phosphate binder is needed. In August 2021, this was an off-label use of these phosphate binders in people not on dialysis. See NICE's information on prescribing medicines.
only if: calcium acetate and sevelamer carbonate cannot be used; calcium-based phosphate binder needed

[C25] APPLIES ONLY IF (a condition that cannot be checked from the facts): [NICE NG203 1.1.21] grade [2021], p.13: test with: a urine ACR test (offer testing for CKD in adults with multisystem diseases with potential kidney involvement (e.g. SLE) or incidental proteinuria)
met: age_group = adult ✓
text: Offer testing for CKD using eGFRcreatinine and ACR to adults with any of the following risk factors: • diabetes • hypertension • previous episode of acute kidney injury • cardiovascular disease (ischaemic heart disease, chronic heart failure, peripheral vascular disease or cerebral vascular disease) • structural renal tract disease, recurrent renal calculi or prostatic hypertrophy • multisystem diseases with potential kidney involvement, for example, systemic lupus erythematosus • gout • family
only if: multisystem diseases with potential kidney involvement or incidental proteinuria

REFERENCE:
No. NICE says not to prescribe vitamin C, folic acid or carnitine as adjuvants specifically for treating anaemia of CKD.

ANSWER:
[NICE NG203 1.8.10] does not recommend vitamin C, folic acid, or carnitine supplements to help treat anaemia of CKD. The guideline specifically advises against prescribing these supplements as adjuvants for anaemia management in CKD. If the patient is already taking any of these supplements, continue to follow the current regimen, but there is no specific recommendation to start them for anaemia treatment.

---

### R182
QUESTION:
A 30-year-old with IgA nephropathy has eGFR 85 and ACR 60 mg/mmol. Can the general CKD kidney-failure risk equation be relied on for his prognosis, according to KDIGO 2024?

CONTEXT (4 items):
[C1] APPLIES TO THIS CASE: [KDIGO 2024 PP2.1.1] grade n/a, p.40: monitor: monitoring eGFR and ACR (assess albuminuria and GFR at least annually)
met: age_group = adult ✓
text: Assess albuminuria in adults, or albuminuria/proteinuria in children, and GFR at least annually in people with CKD.

[C2] WHY (guideline rationale): [KDIGO 2024 rationale, p.81] Monitoring CKD through the surveillance of albuminuria and GFR serves to update staging for prognosis, identify timing of intervention strategies, and assess the effectiveness of specific treatments. No clear threshold defines a clinically relevant change in GFR or albuminuria, as any worsening could reflect deterioration in kidney health. However, overinterpretation of small changes in these measures may lead to unnecessary changes in clinical management that could be unhelpful or even deleterious. Education for healthcare providers and people with CKD about the variability of specific laboratory measurements in kidney disease is important to facilitate understanding and to mitigate inappro

[C3] OTHER RETRIEVED GUIDELINE TEXT (not checked against this patient; use only as background): [KDIGO 2024 PP2.2.2, p.41] A 2-year kidney failure risk of >10% can be used to determine the timing of multidisciplinary care in addition to eGFR-based criteria and other clinical considerations.

[C4] OTHER RETRIEVED GUIDELINE TEXT (not checked against this patient; use only as background): [KDIGO 2024 PP2.2.1, p.41] A 5-year kidney failure risk of 3%–5% can be used to determine need for nephrology referral in addition to criteria based on eGFR or urine ACR, and other clinical considerations.

REFERENCE:
Not reliably. Risk equations developed for CKD G3–G5 may not be valid in G1–G2 (his eGFR is 85), and for IgA nephropathy KDIGO advises using disease-specific, externally validated prediction equations.

ANSWER:
[KDIGO 2024 PP2.1.1] recommends monitoring eGFR and ACR annually in adults with CKD, which applies to this patient. However, the general CKD kidney-failure risk equation, as described in [KDIGO 2024 PP2.2.2 and PP2.2.1], is not directly applicable to this patient based on the provided information. The patient's eGFR of 85 and ACR of 60 mg/mmol do not meet the criteria for a high risk of kidney failure, as neither the 2-year risk of >10% nor the 5-year risk of 3%–5% is indicated. Therefore, the general CKD kidney-failure risk equation does not apply to this patient.

---

### R183
QUESTION:
A patient on an ACE inhibitor now has an eGFR of 24 ml/min/1.73 m². Should the ACE inhibitor be stopped?
Clarifying question: Does the patient have diabetes, and if so which type? (options: none, T1, T2), What is the patient's serum potassium? (in mmol/L), Does the patient have symptomatic (e.g. postural) hypotension?
Clinician's answer: There is no hyperkalaemia.
Clarifying question: What is the patient's urine albumin-to-creatinine ratio (ACR) in mg/mmol and by how much has serum creatinine risen from baseline (%)?
Clinician's answer: As I said: There is no hyperkalaemia. Nothing else is known.

CONTEXT (25 items):
[C1] APPLIES TO THIS CASE: [KDIGO 2024 PP3.6.1] grade n/a, p.44: aim for: an ACE inhibitor or ARB (highest approved dose that is tolerated)
met: on_rasi = True ✓
text: RASi (ACEi or ARB) should be administered using the highest approved dose that is tolerated to achieve the benefits described because the proven benefits were achieved in trials using these doses.

[C2] APPLIES TO THIS CASE: [KDIGO 2024 PP3.6.7] grade n/a, p.44: continue: an ACE inhibitor or ARB (even when eGFR falls below 30 ml/min per 1.73 m²)
met: on_rasi = True ✓; eGFR < 30.0 mL/min/1.73m² ✓
text: Continue ACEi or ARB in people with CKD even when the eGFR falls below 30 ml/min per 1.73 m².

[C3] WOULD APPLY DEPENDING ON UNKNOWN FACTS: [KDIGO 2024 R3.6.2] grade 2C, p.43: start / offer: an ACE inhibitor or ARB (ACEi or ARB)
met: ckd_g_category in ['G1', 'G2', 'G3a', 'G3b', 'G4'] ✓; diabetes_type = none ✓
text: We suggest starting RASi (ACEi or ARB) for people with CKD and moderately increased albuminuria (G1–G4, A2) without diabetes (2C).
applies only if: uacr_a_category = A2 (not known for this patient)

[C4] WOULD APPLY DEPENDING ON UNKNOWN FACTS: [KDIGO 2024 R3.6.1] grade 1B, p.43: start / offer: an ACE inhibitor or ARB (ACEi or ARB)
met: ckd_g_category in ['G1', 'G2', 'G3a', 'G3b', 'G4'] ✓; diabetes_type = none ✓
text: We recommend starting renin-angiotensin-system inhibitors (RASi) (angiotensin-converting enzyme inhibitor [ACEi] or angiotensin II receptor blocker [ARB]) for people with CKD and severely increased albuminuria (G1–G4, A3) without diabetes (1B).
applies only if: uacr_a_category = A3 (not known for this patient)

[C5] WOULD APPLY DEPENDING ON UNKNOWN FACTS: [NICE NG203 1.6.18] grade [2008], p.37: stop: an ACE inhibitor or ARB (after other hyperkalaemia-promoting medicines have been stopped)
met: age_group = adult ✓; on_rasi = True ✓
text: Stop renin–angiotensin system antagonists in adults if the serum potassium concentration increases to 6.0 mmol/litre or more and other medicines known to promote hyperkalaemia have been discontinued.
applies only if: serum_potassium ≥ 6.0 mmol/L (not known for this patient)

[C6] WOULD APPLY DEPENDING ON UNKNOWN FACTS: [NICE NG203 1.6.8] grade [2021], p.33: start / offer: an ACE inhibitor or ARB (titrated to highest tolerated licensed dose)
met: age_group = adult ✓; diabetes_type = none ✓
text: For adults with CKD but without diabetes: • refer for nephrology assessment and offer an ARB or an ACE inhibitor (titrated to the highest licensed dose that they can tolerate), if ACR is 70 mg/ mmol or more • monitor in line with recommendations 1.3.1 and 1.3.2 if ACR is above 30 but below 70 mg/mmol; consider discussing with a nephrologist if eGFR declines or ACR increases.
applies only if: uACR ≥ 70.0 mg/mmol (not known for this patient)

[C7] WOULD APPLY DEPENDING ON UNKNOWN FACTS: [ADA 2025 11.4d] grade A, p.2: continue: an ACE inhibitor or ARB (continue RAS blockade for creatinine rise up to 30%)
met: on_rasi = True ✓; volume_depletion = False ✓
text: Continue renin-angiotensin system blockade for mild to moderate increases in serum creatinine (≤30%) in individuals who have no signs of extracellular fluid volume depletion.
applies only if: creatinine_rise_pct ≤ 30.0 % (not known for this patient)

[C8] WOULD APPLY DEPENDING ON UNKNOWN FACTS: [KDIGO 2024 PP3.6.3] grade n/a, p.44: continue: an ACE inhibitor or ARB (manage hyperkalaemia with potassium-lowering measures rather than reducing or stopping RASi (threshold >5.0 is our reading of 'hyperkalemia'))
met: on_rasi = True ✓
text: Hyperkalemia associated with use of RASi can often be managed by measures to reduce the serum potassium levels rather than decreasing the dose or stopping RASi.
applies only if: serum_potassium > 5.0 mmol/L (not known for this patient)

[C9] WOULD APPLY DEPENDING ON UNKNOWN FACTS: [KDIGO 2024 PP3.6.4] grade n/a, p.44: continue: an ACE inhibitor or ARB (continue unless serum creatinine rises >30% within 4 weeks of starting or a dose increase)
met: on_rasi = True ✓
text: Continue ACEi or ARB therapy unless serum creatinine rises by more than 30% within 4 weeks following initiation of treatment or an increase in dose.
applies only if: creatinine_rise_pct ≤ 30.0 % (not known for this patient)

[C10] DOES NOT APPLY TO THIS PATIENT (a stated fact rules it out): [KDIGO 2024 PP3.6.5] p.44: reduce the dose of: an ACE inhibitor or ARB (consider reducing the dose)
does not apply because: requires symptomatic_hypotension = True, but the patient has symptomatic_hypotension = no
text: Consider reducing the dose or discontinuing ACEi or ARB in the setting of either symptomatic hypotension or uncontrolled hyperkalemia despite medical treatment, or to reduce uremic symptoms while treating kidney failure (estimated glomerular filtration rate [eGFR] <15 ml/min per 1.73 m²).

[C11] DOES NOT APPLY TO THIS PATIENT (a stated fact rules it out): [NICE NG203 1.6.6] p.32: start / offer: an ACE inhibitor or ARB (titrated to the highest licensed dose tolerated (source text says 'mg/mol', read as mg/mmol))
does not apply because: requires age_group = child, but the patient has age not stated
text: For children and young people with CKD but without diabetes: • offer an ARB or an ACE inhibitor (titrated to the highest licensed dose that they can tolerate) if ACR is 70 mg/mol or more • monitor in line with recommendations 1.3.1 and 1.3.2 if ACR is above 30 mg/ mmol but below 70 mg/mmol; consider discussing with a nephrologist if eGFR declines or ACR increases.

[C12] DOES NOT APPLY TO THIS PATIENT (a stated fact rules it out): [NICE NG203 1.6.15] p.37: avoid / do not use: an ACE inhibitor or ARB (do not routinely START if pretreatment potassium > 5.0 mmol/L (applies before treatment, not to people already taking one))
does not apply because: requires on_rasi = False, but the patient has on_rasi = yes
text: Do not routinely offer a renin–angiotensin system antagonist to adults with CKD if their pretreatment serum potassium concentration is greater than 5.0 mmol/litre.

[C13] DOES NOT APPLY TO THIS PATIENT (a stated fact rules it out): [NICE NG203 1.6.7] p.32: start / offer: an ACE inhibitor or ARB (titrated to highest tolerated licensed dose)
does not apply because: requires has_diabetes = True, but the patient has diabetes_type = none
text: For adults with CKD and diabetes (type 1 or type 2) offer an ARB or an ACE inhibitor (titrated to the highest licensed dose that the person can tolerate) if ACR is 3 mg/mmol or more.

[C14] DOES NOT APPLY TO THIS PATIENT (a stated fact rules it out): [ADA 2025 11.4a] p.1: start / offer: an ACE inhibitor or ARB (strongly recommended, to maximally tolerated dose (Grade A))
does not apply because: requires has_diabetes = True, but the patient has diabetes_type = none
text: In nonpregnant people with diabetes and hypertension, either an ACE inhibitor or an angiotensin receptor blocker (ARB) is recommended for those with moderately increased albuminuria (UACR 30–299 mg/g creatinine) and is strongly recommended for those with severely increased albuminuria (UACR ≥300 mg/g creatinine) and/or eGFR <60 mL/min/1.73 m² to maximally tolerated dose to prevent the progression

[C15] DOES NOT APPLY TO THIS PATIENT (a stated fact rules it out): [KDIGO 2024 R3.6.3] p.43: start / offer: an ACE inhibitor or ARB
does not apply because: requires has_diabetes = True, but the patient has diabetes_type = none
text: We recommend starting RASi (ACEi or ARB) for people with CKD and moderately-to-severely increased albuminuria (G1–G4, A2 and A3) with diabetes (1B).

[C16] APPLIES ONLY IF (a condition that cannot be checked from the facts): [UKKA 2023 implementation.people_with_or_without_dm_excluding_type_1.2] grade 1A, p.4: start / offer: an ACE inhibitor or ARB (single agent RAS blockade in combination with SGLT-2 inhibition, wherever indicated and tolerated)
met: diabetes_type ≠ T1 ✓
text: We recommend using clinically appropriate single agent renin-angiotensin-system (RAS) blockade in combination with SGLT-2 inhibition, wherever RAS blockade is indicated and tolerated
only if: RAS blockade indicated and tolerated (used with an SGLT2i)

[C17] DISAGREEMENT between guidelines (directional, depends on serum_potassium): continue: an ACE inhibitor or ARB (manage hyperkalaemia with potassium-lowering measures rather than reducing or stopping RASi (threshold >5.0 is our reading of 'hyperkalemia')) [KDIGO 2024 PP3.6.3] vs stop: an ACE inhibitor or ARB (after other hyperkalaemia-promoting medicines have been stopped) [NICE NG203 1.6.18]

[C18] EXCEPTION (when its conditions hold): stop: an ACE inhibitor or ARB (after other hyperkalaemia-promoting medicines have been stopped) [NICE NG203 1.6.18] overrides start / offer: an ACE inhibitor or ARB (ACEi or ARB) [KDIGO 2024 R3.6.1]; start / offer: an ACE inhibitor or ARB (ACEi or ARB) [KDIGO 2024 R3.6.2]; aim for: an ACE inhibitor or ARB (highest approved dose that is tolerated) [KDIGO 2024 PP3.6.1] and 5 more

[C19] ASSUMPTIONS: volume_depletion = False (assumed: exclusion in ADA 2025 11.4d (A), p.2 not mentioned); age_group = adult (assumed: not stated; some guidance differs for children — say so if it applies)

[C20] CAVEATS: avoid / do not use: an ACE inhibitor or ARB (avoid antihypertensives harmful in pregnancy; switch before conception) if childbearing_potential = True and reliable_contraception = False — ADA 2025 11.6 (B), p.2

[C21] WHY (guideline rationale): [ADA 2025 rationale, p.6] Note that in all clinical trials demonstrating efficacy of ACE inhibitors and ARBs in slowing kidney disease progression, the maximum tolerated doses were used— not very low doses that do not provide benefit. Moreover, there are now studies demonstrating outcome benefits on both mortality and slowed CKD progression in people with diabetes who have an eGFR <30 mL/min/1.73 m² (80). Additionally, when increases in serum creatinine reach 30% without associated hyperkalemia, RAS blockade should be continued (36,81). Two recent large retrospective analyses provide additional support for the aggressive use of ACE inhibitors and ARBs in individuals with CKD. Ku et al. (82) reviewed 17 trials that in

[C22] WHY (guideline rationale): [KDIGO 2024 rationale, p.98] In a recent STOP-ACEi trial of 411 participants with mean eGFR of 13 ml/min per 1.73 m², a policy of discontinuing RASi in CKD G4–G5 did not result in any kidney or cardiovascular benefits.507 Two observational studies have also found that associations suggesting outcomes were worse among participants who stopped RASi after reaching an Monitor serum creatinine and potassium (within 2–4 weeks after starting or changing dose) in eGFR intake • Consider: (e.g., diuretics, NSAIDs) in eGFR or continue on maximally tolerated dose if mitigation strategies ineffective Figure 21 | Algorithm for monitoring of potassium and estimated glomerular filtration rate (eGFR) after the initiation of reninangiote

[C23] WHY (guideline rationale): [KDIGO 2024 rationale, p.98] The role of RASi (specifically ACEi or ARB) in the management of BP and people with CKD, diabetes, and/or high BP have been specifically considered in recent KDIGO guidelines.21,23 Although temporarily stopping RASi may be a valid treatment strategy for emergent hyperkalemia, we advise to ensure the reinitiation of treatments once the adverse event is resolved, so that people are not deprived of a needed medication (Practice Point 4.3.3).502–506 The Work Group offers the new Practice Point 3.6.6 and a revised algorithm for initiation of RASi (Figure 21).23 The algorithm has been updated to suggest a ≥30% decrease in eGFR (rather than increase in creatinine) should be a trigger to investigate

[C24] WHY (guideline rationale): [NICE NG203 rationale, p.40] There was limited evidence showing that eGFR thresholds below 60 ml/min/1.73 m² could be used to identify anaemia as being due to CKD. The committee questioned the applicability of this evidence because the studies did not rule out other causes of anaemia (which is usually done in practice). The limited evidence meant that the committee was unable to recommend specific thresholds or probabilities. Instead, they used the available evidence and their expertise to specify ranges of GFR indicating that anaemia is more or less likely to be caused by CKD. When anaemia may have other causes (such as gastrointestinal bleeding and certain cancers), investigating further will increase the chance of th

[C25] OTHER RETRIEVED GUIDELINE TEXT (not checked against this patient; use only as background): [KDIGO 2024 PP3.6.5, p.44] Consider reducing the dose or discontinuing ACEi or ARB in the setting of either symptomatic hypotension or uncontrolled hyperkalemia despite medical treatment, or to reduce uremic symptoms while treating kidney failure (estimated glomerular filtration rate [eGFR] <15 ml/min per 1.73 m²).

REFERENCE:
No; continue the ACE inhibitor even though eGFR is below 30 (KDIGO PP3.6.7).

ANSWER:
Given the patient's eGFR of 24 ml/min/1.73 m² and the absence of hyperkalaemia, the guidelines recommend continuing the ACE inhibitor. Specifically, [KDIGO 2024 PP3.6.1] and [KDIGO 2024 PP3.6.7] both support continuing the ACE inhibitor, as the patient's eGFR is below 30 ml/min/1.73 m² and there is no hyperkalaemia. However, if the serum potassium level were to rise above 5.0 mmol/L, [NICE NG203 1.6.18] suggests stopping the ACE inhibitor after other hyperkalaemia-promoting medicines have been stopped. The creatinine rise percentage is not known, so the decision to continue the ACE inhibitor would depend on whether the creatinine level increases by more than 30% within 4 weeks of starting or a dose increase, as per [KDIGO 2024 PP3.6.4].

---

### R184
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
Manage according to the radiology societies' consensus statements for people with GFR < 60 (PP4.4.1.2).

ANSWER:
The recommendation from KDIGO 2024 does not apply to this patient because their eGFR is not stated and they do not have CKD G4 or G5. However, if the patient is receiving intra-arterial contrast for cardiac procedures, the guideline suggests assessing the risk for AKI using validated tools.

---

### R185
QUESTION:
An adult with CKD has persistent invisible haematuria. What follow-up does NICE NG203 recommend?

CONTEXT (0 items):
(no context)

REFERENCE:
No proteinuria: Investigate for urinary tract malignancy if in an appropriate age group, and follow up annually with repeat haematuria, ACR, GFR and BP testing while the haematuria persists (1.1.18–1.1.19). | With proteinuria: Investigate for urinary tract malignancy in appropriate age groups (1.1.18); the annual haematuria-only follow-up pathway does not apply.

ANSWER:
According to NICE NG203 (2023, recommendation 1.1.11), adults with CKD who have persistent invisible haematuria should be referred to a urologist for further investigation to rule out serious conditions such as bladder cancer or kidney cancer.
