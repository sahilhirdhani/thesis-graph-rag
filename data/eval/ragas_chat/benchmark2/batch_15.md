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

### R071
QUESTION:
Should a patient with CKD be advised to limit potassium-rich foods?

CONTEXT (6 items):
[C1] APPLIES TO THIS CASE: [NICE NG203 1.4.7] grade [2008, amended 2014], p.24: advise on: dietary potassium intake (appropriate to severity of CKD)
met: applies to everyone with CKD
text: Offer dietary advice about potassium, phosphate, calorie and salt intake appropriate to the severity of CKD.

[C2] APPLIES ONLY IF (a condition that cannot be checked from the facts): [KDIGO 2024 PP3.11.5.2] grade n/a, p.46: advise on: dietary potassium intake (advise limiting intake of foods rich in bioavailable potassium (e.g., processed foods))
met: ckd_g_category in ['G3a', 'G3b', 'G4', 'G5'] ✓
text: Provide advice to limit the intake of foods rich in bioavailable potassium (e.g., processed foods) for people with CKD G3–G5 who have a history of hyperkalemia or as a prevention strategy during disease periods in which hyperkalemia risk may be a concern.
only if: history of hyperkalemia or during disease periods where hyperkalemia risk is a concern

[C3] APPLIES ONLY IF (a condition that cannot be checked from the facts): [KDIGO 2024 PP3.11.5.1] grade n/a, p.46: advise on: dietary potassium intake (individualized dietary and pharmacologic approach with assessment and education through a renal dietitian or accredited nutrition provider)
met: ckd_g_category in ['G3a', 'G3b', 'G4', 'G5'] ✓
text: Implement an individualized approach in people with CKD G3–G5 and emergent hyperkalemia that includes dietary and pharmacologic interventions and takes into consideration associated comorbidities and quality of life (QoL). Assessment and education through a renal dietitian or an accredited nutrition provider are advised.
only if: emergent hyperkalemia

[C4] WHY (guideline rationale): [NICE NG203 rationale, p.28] Black people were underrepresented in the study and, although there was a sizeable proportion of people of Asian family origin, the location of the study suggests that people of east Asian family origin were likely to be under-represented. Therefore, the committee agreed to make a recommendation for research for validation of the risk equation. The committee agreed that it is important to discuss with a person with CKD what risk means. They added additional recommendations on providing information about risk, using jargon-free language, allowing enough time for discussions and documenting any decisions made. Full details of the evidence and the committee's discussion are in evidence review F

[C5] OTHER RETRIEVED GUIDELINE TEXT (not checked against this patient; use only as background): [KDIGO 2024 PP3.11.5.2, p.46] Provide advice to limit the intake of foods rich in bioavailable potassium (e.g., processed foods) for people with CKD G3–G5 who have a history of hyperkalemia or as a prevention strategy during disease periods in which hyperkalemia risk may be a concern.

[C6] OTHER RETRIEVED GUIDELINE TEXT (not checked against this patient; use only as background): [KDIGO 2024 PP3.3.1, p.42] Advise people with CKD to adopt healthy and diverse diets with a higher consumption of plant-based foods compared to animal-based foods and a lower consumption of ultraprocessed foods.

REFERENCE:
Yes: advise limiting foods rich in bioavailable potassium, such as processed foods (KDIGO PP3.11.5.2).

ANSWER:
[NICE NG203 1.4.7] advises offering dietary advice about potassium intake appropriate to the severity of CKD. If the patient has CKD G3a, G3b, G4, or G5 and a history of hyperkalemia or is during a disease period where hyperkalemia risk is a concern, [KDIGO 2024 PP3.11.5.2] recommends advising on limiting the intake of foods rich in bioavailable potassium, such as processed foods. If the patient has emergent hyperkalemia, [KDIGO 2024 PP3.11.5.1] suggests an individualized approach including dietary and pharmacologic interventions. Otherwise, the general recommendation is to offer dietary advice appropriate to the severity of CKD.

---

### R072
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
[NICE NG203 1.8.10] does not recommend the use of vitamin C, folic acid, or carnitine supplements to help treat anaemia of CKD. The guideline specifically advises against prescribing these supplements as adjuvants for this condition.

---

### R073
QUESTION:
An adult with CKD G2 is starting a new long-term medicine. Does kidney function need closer monitoring because of it?
Clarifying question: Does the patient have diabetes, and if so which type; has the patient had an episode of acute kidney injury; and what is the patient's urine albumin-to-creatinine ratio (ACR)?
Clinician's answer: Closer monitoring of kidney function is needed due to the use of a calcineurin inhibitor.

CONTEXT (13 items):
[C1] APPLIES TO THIS CASE: [ADA 2025 11.1b] grade B, p.1: monitor: monitoring eGFR and ACR (UACR and eGFR 1–4 times per year depending on CKD stage (Fig. 11.1))
met: applies to everyone with CKD
text: In people with established chronic kidney disease (CKD), monitor urinary albumin (e.g., spot UACR) and eGFR 1–4 times per year depending on the stage of the kidney disease (Fig. 11.1).

[C2] APPLIES TO THIS CASE: [KDIGO 2024 PP2.1.1] grade n/a, p.40: monitor: monitoring eGFR and ACR (assess albuminuria and GFR at least annually)
met: age_group = adult ✓
text: Assess albuminuria in adults, or albuminuria/proteinuria in children, and GFR at least annually in people with CKD.

[C3] WOULD APPLY DEPENDING ON UNKNOWN FACTS: [NICE NG203 1.6.8] grade [2021], p.33: monitor: monitoring eGFR and ACR (per 1.3.1/1.3.2; consider discussing with a nephrologist if eGFR declines or ACR increases)
met: age_group = adult ✓; diabetes_type = none ✓
text: For adults with CKD but without diabetes: • refer for nephrology assessment and offer an ARB or an ACE inhibitor (titrated to the highest licensed dose that they can tolerate), if ACR is 70 mg/ mmol or more • monitor in line with recommendations 1.3.1 and 1.3.2 if ACR is above 30 but below 70 mg/mmol; consider discussing with a nephrologist if eGFR declines or ACR increases.
applies only if: uACR > 30.0 mg/mmol AND uACR < 70.0 mg/mmol (not known for this patient)

[C4] DOES NOT APPLY TO THIS PATIENT (a stated fact rules it out): [NICE NG203 1.6.6] p.32: monitor: monitoring eGFR and ACR (per 1.3.1/1.3.2; consider discussing with a nephrologist if eGFR declines or ACR increases)
does not apply because: requires age_group = child, but the patient has age not stated
text: For children and young people with CKD but without diabetes: • offer an ARB or an ACE inhibitor (titrated to the highest licensed dose that they can tolerate) if ACR is 70 mg/mol or more • monitor in line with recommendations 1.3.1 and 1.3.2 if ACR is above 30 mg/ mmol but below 70 mg/mmol; consider discussing with a nephrologist if eGFR declines or ACR increases.

[C5] DOES NOT APPLY TO THIS PATIENT (a stated fact rules it out): [NICE NG203 1.1.25] p.15: monitor: monitoring eGFR and ACR (for at least 3 years after AKI (longer if AKI stage 3), even if eGFR has returned to baseline)
does not apply because: requires aki_history = True, but the patient has aki_history = no
text: Monitor adults, children and young people for the development or progression of CKD for at least 3 years after acute kidney injury (longer for people with acute kidney injury stage 3) even if eGFR has returned to baseline.

[C6] DOES NOT APPLY TO THIS PATIENT (a stated fact rules it out): [ADA 2025 11.1a] p.1: test with: monitoring eGFR and ACR (if diabetes duration ≥5 years (duration is not a modelled variable))
does not apply because: requires diabetes_type = T1, but the patient has diabetes_type = none
text: Assess kidney function (i.e., spot urine albumin-to-creatinine ratio [UACR]) and estimated glomerular filtration rate [eGFR] in people with type 1 diabetes with duration of ≥5 years and in all people with type 2 diabetes regardless of treatment.

[C7] WHY (guideline rationale): [KDIGO 2024 rationale, p.81] Monitoring CKD through the surveillance of albuminuria and GFR serves to update staging for prognosis, identify timing of intervention strategies, and assess the effectiveness of specific treatments. No clear threshold defines a clinically relevant change in GFR or albuminuria, as any worsening could reflect deterioration in kidney health. However, overinterpretation of small changes in these measures may lead to unnecessary changes in clinical management that could be unhelpful or even deleterious. Education for healthcare providers and people with CKD about the variability of specific laboratory measurements in kidney disease is important to facilitate understanding and to mitigate inappro

[C8] WHY (guideline rationale): [ADA 2025 rationale, p.4] Both albuminuria and eGFR should be monitored annually to enable timely diagnosis of CKD, monitor progression of CKD, detect superimposed kidney diseases including AKI, assess risk of CKD complications, dose medications appropriately, and determine whether nephrology referral is needed. Among people with existing kidney disease, albuminuria and eGFR may change due to progression of CKD, development of a separate superimposed cause of kidney disease, AKI, or other effects of medications, as noted above. Serum potassium should also be monitored in individuals treated with diuretics because these medications can cause hypokalemia, which is associated with cardiovascular risk and mortality (38–4

[C9] WHY (guideline rationale): [NICE NG203 rationale, p.35] The interventions recommended are intended to improve a range of outcomes, including rates of progression to end-stage renal disease. There was evidence for adults, but not for children and young people. Paediatric experts on the committee agreed that the evidence for adults was also applicable to children and young people. Therefore, the committee did not make separate recommendations for different age groups. The evidence for adults covered people with proteinuria or albuminuria, and included people with diabetes. This allowed the committee to make separate recommendations for people with and without diabetes. In the committee's experience, many people with diabetes and CKD are frail, or a

[C10] OTHER RETRIEVED GUIDELINE TEXT (not checked against this patient; use only as background): [NICE NG203 1.1.20, p.13] Monitor GFR at least annually in adults, children and young people who are taking medicines that can adversely affect kidney function, such as calcineurin inhibitors (for example, ciclosporin or tacrolimus), lithium or non-steroidal anti-inflammatory drugs (long-term chronic use of NSAIDs).

[C11] OTHER RETRIEVED GUIDELINE TEXT (not checked against this patient; use only as background): [NICE NG203 1.3.5, p.21] Be aware that adults with CKD are at increased risk of progression to end-stage renal disease if they have either of the following: • a sustained decrease in GFR of 25% or more over 12 months or • a sustained decrease in GFR of 15 ml/min/1.73 m² or more over 12 months.

[C12] OUTCOME FOR EACH POSSIBLE ANSWER (the clinician could not say): - If uACR < 30 mg/mmol: monitor: monitoring eGFR and ACR (UACR and eGFR 1–4 times per year depending on CKD stage (Fig. 11.1)) [ADA 2025 11.1b]; monitor: monitoring eGFR and ACR (assess albuminuria and GFR at least annually) [KDIGO 2024 PP2.1.1]

[C13] OUTCOME FOR EACH POSSIBLE ANSWER (the clinician could not say): - If uACR 30–70 mg/mmol: monitor: monitoring eGFR and ACR (UACR and eGFR 1–4 times per year depending on CKD stage (Fig. 11.1)) [ADA 2025 11.1b]; monitor: monitoring eGFR and ACR (assess albuminuria and GFR at least annually) [KDIGO 2024 PP2.1.1]; monitor: monitoring eGFR and ACR (per 1.3.1/1.3.2; consider discussing with a nephrologist if eGFR declines or ACR increases) [NICE NG203 1.6.8]

REFERENCE:
Yes: monitor GFR at least annually (NICE 1.1.20), with electrolytes and drug levels where indicated (KDIGO PP4.1.2).

ANSWER:
Closer monitoring of kidney function is needed due to the use of a calcineurin inhibitor, as per the NICE NG203 guideline [NICE NG203 1.1.20, p.13]. This guideline recommends monitoring GFR at least annually in adults taking medicines that can adversely affect kidney function, such as calcineurin inhibitors. According to the ADA 2025 [ADA 2025 11.1b, p.1] and KDIGO 2024 [KDIGO 2024 PP2.1.1, p.40] guidelines, monitoring eGFR and ACR should be done 1–4 times per year depending on CKD stage, but the use of a calcineurin inhibitor necessitates more frequent monitoring as per the NICE guideline.

---

### R074
QUESTION:
According to KDIGO 2024, can CKD be diagnosed from a single abnormal eGFR or ACR result?

CONTEXT (6 items):
[C1] ADA 2024 | Surveillance
Both albuminuria and eGFR should be monitored annually to enable timely diagnosis of CKD, monitor progression of CKD, detect superimposed kidney diseases including AKI, assess risk of CKD complications, dose medications appropriately, and determine whether nephrology referral is needed. Among people with existing kidney disease, albuminuria and eGFR may change due to progression of CKD, development of a separate superimposed cause of kidney disease, AKI, or other effects of medications, as noted above. Serum potassium should also be monitored in individuals treated with diuretics because these medications can cause hypokalemia, which is associated with cardiovascular risk and mortality (38–40). Individuals with eGFR <60 mL/min/1.73 m² receiving ACE inhibitors, ARBs, or MRAs should have serum potassium measured periodically. Additionally, people with this lower range of eGFR should have their medication dosing verified, their exposure to nephrotoxins (e.g., nonsteroidal anti-inflammatory drugs and iodinated contrast) should be minimized, and they should be evaluated for potential CKD complications (Table There is a clear need for annual quantitative assessment of urinary albumin excretion. This is especially true after a diagnosis of albuminuria, institution of ACE inhibitors or ARB therapy to maximum tolerated doses, and achievement of blood pressure targets. Early changes in kidney function may be detected by increases in albuminuria before changes in eGFR (41), and this also significantly affects cardiovascular risk.

[C2] ADA 2025 | Surveillance
Both albuminuria and eGFR should be monitored annually to enable timely diagnosis of CKD, monitor progression of CKD, detect superimposed kidney diseases including AKI, assess risk of CKD complications, dose medications appropriately, and determine whether nephrology referral is needed. Among people with existing kidney disease, albuminuria and eGFR may change due to progression of CKD, development of a separate superimposed cause of kidney disease, AKI, or other effects of medications, as noted above. Serum potassium should also be monitored in individuals treated with diuretics because these medications can cause hypokalemia, which is associated with cardiovascular risk and mortality (38–40). Individuals with eGFR <60 mL/min/1.73 m² receiving ACE inhibitors, ARBs, or MRAs should have serum potassium measured periodically. Additionally, people with this lower range of eGFR should have their medication dosing verified, their exposure to nephrotoxins (e.g., nonsteroidal anti-inflammatory drugs and iodinated contrast) should be minimized, and they should be evaluated for potential CKD complications (Table 11.2). There is a clear need for annual quantitative assessment of UACR. This is especially true after a diagnosis of albuminuria, institution of ACE inhibitors or ARB therapy to maximum tolerated doses, and achievement of blood pressure goals. Early changes in kidney function may be detected by increases in albuminuria before changes in eGFR (41), and this also significantly affects cardiovascular risk.

[C3] KDIGO 2024 PP2.1.3 | 2.1 Overview on monitoring for progression of CKD based upon GFR and ACR categories
For people with CKD, a change in eGFR of >20% on a subsequent test exceeds the expected variability and warrants evaluation.

[C4] KDIGO 2024 PP1.1.3.2 | 1.1.3 Evaluation of chronicity
Do not assume chronicity based upon a single abnormal level for eGFR and ACR, as the finding could be the result of a recent acute kidney injury (AKI) event or acute kidney disease (AKD).

[C5] KDIGO 2024 | 5.1 Referral to specialist kidney care services
• Recurrent extensive nephrolithiasis specialist management based on diagnosis eGFR/risk of KRT • A >3%–5% 5-year risk of requiring KRT measured using a validated risk equation • A sustained fall in GFR of >20% or >30% in those people initiating hemodynamically active therapies for kidney replacement therapy and microscopic hematuria • Consistent finding of significant albuminuria (ACR ≥300 mg/g [≥30 mg/mmol] or AER ≥300 mg/24 hours, approximately equivalent to PCR ≥500 mg/g [≥50 mg/mmol] or PER ≥500 mg/24 h) in combination with hematuria • ≥2-fold increase in albuminuria in people with significant albuminuria undergoing monitoring • A consistent finding of ACR >700 mg/g [>70 mg/mmol] • Urinary red cell casts, RBC >20 per high power field sustained and not readily explained and management • CKD and hypertension refractory to treatment • Persistent abnormalities of serum potassium complications Figure 48 | Circumstances for referral to specialist kidney care services and goals of the referral. ACR, albumin-to-creatinine ratio; AER, albumin excretion rate; CKD, chronic kidney disease; eGFR, estimated glomerular filtration rate; KRT, kidney replacement therapy; PCR, proteincreatinine ratio; PER, protein excretion rate; RBC, red blood cells.

[C6] KDIGO 2024 | 
Primary care physicians or other medical specialists who care for people with risk factors for CKD, such as endocrinology, cardiology, or rheumatology, are ideal settings for an intervention that targets people with undetected CKD. Implementing an early detection intervention would be facilitated by integrated healthcare systems and the use of electronic health records. These structures would facilitate the linkage between risk stratification and treatment to have the desired effect of slowing the progression of CKD. The highest priority conditions for CKD detection are hypertension, diabetes, and CVD, including heart failure. For diabetes, the ADA and KDIGO recommend annual screening of people with diabetes for CKD.29 CKD screening should start at diagnosis of T2D because evidence of CKD is often already apparent at this time. For T1D, screening is recommended commencing 5 years after diagnosis. A second important group includes people with recent AKI or acute kidney disease (AKD), particularly multiple episodes of AKI, and those who have been “partially diagnosed” with CKD by either eGFR or albuminuria but cannot be fully staged. Other groups who might be considered for CKD testing are shown in Table 5. This list is not exhaustive and may be modified by local epidemiological considerations.

REFERENCE:
No. Chronicity should not be assumed from a single abnormal eGFR or ACR, because it may reflect a recent AKI or acute kidney disease; chronicity requires at least 3 months.

ANSWER:
Insufficient evidence is provided to determine whether CKD can be diagnosed from a single abnormal eGFR or ACR result according to KDIGO 2024. The passages discuss the need for monitoring and changes in eGFR, but do not provide a clear stance on diagnosing CKD from a single abnormal result.

---

### R075
QUESTION:
An adult with CKD G4 (eGFR 22) had vitamin D deficiency, which has now been corrected, but symptoms of CKD–mineral and bone disorder persist. According to NICE NG203, what should be offered and what monitoring is needed?

CONTEXT (6 items):
[C1] NICE NG203 1.12.6 | 1.12 Other complications in adults
If vitamin D deficiency has been corrected and symptoms of CKD–mineral and bone disorders persist, offer alfacalcidol (1-alpha-hydroxycholecalciferol) or calcitriol (1-25-dihydroxycholecalciferol) to people with a GFR of less than 30 ml/ min/1.73 m² (GFR category G4 or G5).

[C2] KDIGO 2024 | 3.11.5 Dietary considerations > Special considerations
Reproduced from American Journal of Kidney Diseases, volume 73, issue 2, Inker LA, Grams ME, Levey AS, et al. Relationship of estimated GFR and albuminuria to concurrent laboratory abnormalities: an individual participant data meta-analysis in a Global Consortium, 3.13 CKD-Mineral Bone Disorder (CKD-MBD) The Work Group highlights the KDIGO 2017 Clinical Practice Guideline Update for the Diagnosis, Evaluation, Prevention, and Treatment of Chronic Kidney Disease–Mineral and Bone Disorder (CKD-MBD).20 Please refer to this publication for specific recommendations, selection, dosing of specific therapeutic agents, and research recommendations. Changes in bone mineral metabolism and alterations in calcium and phosphate homeostasis occur early in the course of CKD and progress as eGFR declines (Figure 35541). These are detectable as abnormalities of serum calcium, phosphate, vitamin D metabolites, and circulating hormones (i.e., parathyroid hormone [PTH] and fibroblast growth factor23). These changes are grouped under the umbrella term CKD-MBD, which also includes renal osteodystrophy and Table 29 | Variation of laboratory values in a large population databasea by age group, sex, and eGFR; hemoglobin, g/dl, mean GFR category (ml/min per 1.73 m²) Measure, mean (SD) Age (yr) eGFR, estimated glomerular filtration rate; GFR, glomerular filtration rate. Data from the Optum Labs Data Warehouse, a longitudinal, real-world data asset with deidentified administrative claims and electronic health record data.

[C3] NICE NG203 1.12.4 | 1.12 Other complications in adults
Do not routinely offer vitamin D supplementation to manage or prevent CKD–mineral and bone disorders.

[C4] NICE NG203 1.12.5 | 1.12 Other complications in adults
Offer colecalciferol or ergocalciferol to treat vitamin D deficiency in people with CKD and vitamin D deficiency.

[C5] NICE NG203 1.3.5 | 1.3 Frequency of monitoring
Be aware that adults with CKD are at increased risk of progression to end-stage renal disease if they have either of the following: • a sustained decrease in GFR of 25% or more over 12 months or • a sustained decrease in GFR of 15 ml/min/1.73 m² or more over 12 months.

[C6] NICE NG203 1.12.1 | 1.12 Other complications in adults
Do not routinely measure calcium, phosphate, parathyroid hormone and vitamin D levels in adults with a GFR of 30 ml/min/1.73 m² or more (GFR category G1, G2 or G3).

REFERENCE:
Offer alfacalcidol or calcitriol (GFR below 30, deficiency corrected, symptoms persisting), and monitor serum calcium and phosphate while the person takes it.

ANSWER:
According to NICE NG203, alfacalcidol or calcitriol should be offered to manage symptoms of CKD–mineral and bone disorders in patients with a GFR of less than 30 ml/min/1.73 m² (GFR category G4 or G5) after vitamin D deficiency has been corrected. However, the specific monitoring requirements are not provided in the given passages. The KDIGO 2024 rationale suggests referring to the 2017 KDIGO guideline for detailed recommendations on therapeutic agents and dosing, but this information is not included in the provided guidelines.
