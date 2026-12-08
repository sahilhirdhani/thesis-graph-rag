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

### R126
QUESTION:
A patient with anaemia of CKD has Hb 72 g/L. Should a red cell transfusion be given?

CONTEXT (23 items):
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

[C5] WOULD APPLY DEPENDING ON UNKNOWN FACTS: [NICE NG203 1.9.21] grade [2015], p.54: start / offer: iron therapy (offer iron therapy before discussing ESA therapy; discuss risks, benefits and choice)
met: anaemia = True ✓
text: Offer iron therapy to adults, children and young people with anaemia of CKD who are iron deficient and who are not receiving ESA therapy, before discussing ESA therapy. (In August 2021, this was an off-label use of intravenous iron products for some ages of children and young people. See NICE's information on prescribing medicines). • Discuss the risks and benefits of treatment options. Take into account the person's choice. • For people who are not having haemodialysis, consider a trial of oral
applies only if: iron_deficiency = True AND on_esa = False (not known for this patient)

[C6] WOULD APPLY DEPENDING ON UNKNOWN FACTS: [NICE NG203 1.9.17] grade [2015], p.50: start / offer: iron therapy (offer iron (most adults need 500-1,000 mg) to achieve hypochromic RBC <6%, reticulocyte Hb >29 pg, or TSAT >20% and ferritin >100 micrograms/litre; IV iron requires resuscitation facilities)
met: anaemia = True ✓
text: Offer iron therapy to adults, children and young people with anaemia of CKD who are receiving ESAs to achieve: • percentage of hypochromic red blood cells less than 6% (unless ferritin is greater than 800 micrograms/litre) • reticulocyte Hb count or equivalent tests above 29 pg (unless serum ferritin is greater than 800 micrograms/litre). If these tests are not available or the person has thalassaemia or thalassaemia trait, iron therapy should maintain transferrin saturation greater than 20% and
applies only if: on_esa = True AND serum_ferritin ≤ 800.0 micrograms/L (not known for this patient)

[C7] WOULD APPLY DEPENDING ON UNKNOWN FACTS: [NICE NG203 1.9.16] grade [2006, amended 2011], p.50: aim for: an erythropoiesis-stimulating agent (ESA) (increase ESA dose and/or frequency when Hb <105 g/L)
met: haemoglobin < 105.0 g/L ✓
text: Take into account Hb measurements when determining the dose and frequency of ESA administration. • Investigate the cause of an unexpected change in Hb level (that is, intercurrent illness or bleeding) to enable intervention and optimise iron status. • Increase or decrease ESA dose and/or frequency when Hb measurements fall outside action thresholds (usually below 105 g/litre or above 115 g/litre), or for example when the rate of change of Hb suggests an established trend (for example, greater th
applies only if: on_esa = True (not known for this patient)

[C8] WOULD APPLY DEPENDING ON UNKNOWN FACTS: [NICE NG203 1.9.23] grade [2015], p.55: start / offer: iron therapy (offer intravenous iron therapy; discuss risks, benefits and choice)
met: anaemia = True ✓; age_group = adult ✓
text: Offer iron therapy to adults, children and young people with anaemia of CKD who are iron deficient and who are receiving ESA therapy. (In August 2021, this was an off-label use of intravenous iron products for some ages of children and young people. See NICE's information on prescribing medicines). • Discuss the risks and benefits of treatment options. Take into account the person's choice. • For adults and young people, offer intravenous iron therapy. • For children who are having haemodialysis
applies only if: iron_deficiency = True AND on_esa = True (not known for this patient)

[C9] DOES NOT APPLY TO THIS PATIENT (a stated fact rules it out): [NICE NG203 1.9.16] p.50: reduce the dose of: an erythropoiesis-stimulating agent (ESA) (decrease ESA dose and/or frequency when Hb is above 115 g/litre)
does not apply because: requires haemoglobin > 115.0 g/L, but the patient has haemoglobin = 72 g/L
text: Take into account Hb measurements when determining the dose and frequency of ESA administration. • Investigate the cause of an unexpected change in Hb level (that is, intercurrent illness or bleeding) to enable intervention and optimise iron status. • Increase or decrease ESA dose and/or frequency when Hb measurements fall outside action thresholds (usually below 105 g/litre or above 115 g/litre),

[C10] APPLIES ONLY IF (a condition that cannot be checked from the facts): [NICE NG203 1.8.5] grade [2006], p.42: start / offer: an erythropoiesis-stimulating agent (ESA) (start a trial of anaemia correction when uncertain whether comorbidities or prognosis would negate benefit from ESAs)
met: anaemia = True ✓
text: Start a trial of anaemia correction when there is uncertainty over whether the presence of comorbidities, or the prognosis, would negate benefit from correcting the anaemia with ESAs.
only if: uncertainty over whether comorbidities or prognosis would negate benefit

[C11] APPLIES ONLY IF (a condition that cannot be checked from the facts): [NICE NG203 1.8.4] grade [2006], p.42: avoid / do not use: an erythropoiesis-stimulating agent (ESA) (ESAs need not be administered if comorbidities or prognosis are likely to negate benefits of correcting anaemia)
met: anaemia = True ✓
text: ESAs need not be administered if the presence of comorbidities, or the prognosis, is likely to negate the benefits of correcting the anaemia.
only if: comorbidities or prognosis likely to negate benefits of correcting anaemia

[C12] APPLIES ONLY IF (a condition that cannot be checked from the facts): [NICE NG203 1.9.1] grade [2006], p.45: start / offer: an erythropoiesis-stimulating agent (ESA) (if likely to benefit in terms of quality of life and physical function)
met: anaemia = True ✓
text: Offer treatment with ESAs to adults, children and young people with anaemia of CKD who are likely to benefit in terms of quality of life and physical function.
only if: likely to benefit in terms of quality of life and physical function

[C13] APPLIES ONLY IF (a condition that cannot be checked from the facts): [NICE NG203 1.8.18] grade [2006], p.44: advise on: an erythropoiesis-stimulating agent (ESA) (take into account preferences on administration, dose frequency, pain, supply and storage when prescribing ESA)
met: applies to everyone with CKD
text: When prescribing ESA therapy, take into account the person's preferences about supervised- or self-administration, dose frequency, pain on injection, method of supplying ESA and storage.
only if: prescribing ESA therapy

[C14] APPLIES ONLY IF (a condition that cannot be checked from the facts): [NICE NG203 1.9.22] grade [2015], p.54: start / offer: an erythropoiesis-stimulating agent (ESA) (offer ESA therapy if needed after discussing iron therapy results)
met: applies to everyone with CKD
text: Discuss the results of the iron therapy with the person or, if appropriate, with their family or carers and offer ESA therapy if needed (see recommendation 1.9.1).
only if: ESA therapy needed after iron therapy

[C15] EXCEPTION (when its conditions hold): avoid / do not use: an erythropoiesis-stimulating agent (ESA) (ESAs need not be administered if comorbidities or prognosis are likely to negate benefits of correcting anaemia) [NICE NG203 1.8.4] overrides start / offer: an erythropoiesis-stimulating agent (ESA) (start a trial of anaemia correction when uncertain whether comorbidities or prognosis would negate benefit from ESAs) [NICE NG203 1.8.5]; start / offer: an erythropoiesis-stimulating agent (ESA) (if likely to benefit in terms of quality of life and physical function) [NICE NG203 1.9.1]; aim for: an erythropoiesis-stimulating agent (ESA) (adjust ESA dose and frequency by duration/route to keep rate of Hb increase between 10 and 20 g/litre/month) [NICE NG203 1.9.9] and 3 more

[C16] ASSUMPTIONS: age_group = adult (assumed: not stated; some guidance differs for children — say so if it applies)

[C17] CAVEATS: avoid / do not use: an erythropoiesis-stimulating agent (ESA) (do not start ESA with absolute iron deficiency without also managing the iron deficiency) if iron_deficiency = True — NICE NG203 1.8.1 ([2006]), p.42; reduce the dose of: iron therapy (review iron dose at ferritin 500 µg/L; ferritin should not exceed 800 µg/L) if serum_ferritin ≥ 500.0 micrograms/L — NICE NG203 1.8.2 ([2006]), p.42

[C18] WHY (guideline rationale): [NICE NG203 rationale, p.49] In the 2015 guideline, an aspirational Hb range between 100 and 120 g/litre was recommended for adults, young people and children aged 2 years and over. For children under 2 years, the Hb range was between 95 and 115 g/litre. These were based on evidence for adults. In 2020, the committee reviewed the evidence specifically for children and young people. The only evidence for this population came from a single small low-quality study, comparing the effects of a high and low Hb target on left ventricular mass index. No difference in effect was found. Given the lack of evidence, the committee agreed that the recommendations made in 2015 should not be changed. The 2015 guideline recommended usin

[C19] WHY (guideline rationale): [NICE NG203 rationale, p.52] The alert states that 'intravenous iron products should only be administered when staff trained to evaluate and manage anaphylactic or anaphylactoid reactions – as well as resuscitation facilities – are immediately available.' The committee agreed that intravenous iron should not be administered at home but recognised that this has a significant impact on people on home dialysis. Most of the evidence was from studies with participants on haemodialysis. The committee agreed that more research would help to inform future guidance on intravenous iron for people with stage 5 CKD who are on peritoneal dialysis. Full details of the evidence and the committee's discussion are in evidence review K:

[C20] WHY (guideline rationale): [NICE NG203 rationale, p.52] For people with stage 5 CKD who are on in-centre haemodialysis, the evidence showed that high-dose intravenous iron was better than a low-dose regimen at increasing levels of serum ferritin and haemoglobin as well as increasing the haematocrit. The committee agreed that the type of intravenous iron was not relevant and that there was no reason to recommend a specific preparation. They also highlighted that there are differences between iron preparations that affect their bioequivalence. Therefore, pharmacist advice is likely to be needed when choosing iron preparations. An example regimen for adults using iron sucrose was taken from the evidence to help guide practice. Ultimately, the choice

[C21] WHY (guideline rationale): [NICE NG203 rationale, p.49] Full details of the evidence and the committee's discussion are in evidence review J: aspirational haemoglobin target range for children and young people with CKD.

[C22] OTHER RETRIEVED GUIDELINE TEXT (not checked against this patient; use only as background): [NICE NG203 1.7.1, p.39] Consider investigating and managing anaemia in adults, children and young people with CKD if: • their haemoglobin (Hb) level falls to 110 g/litre or less (or 105 g/litre or less if younger than 2 years) or • they develop symptoms attributable to anaemia (such as tiredness, shortness of breath, lethargy and palpitations).

[C23] OTHER RETRIEVED GUIDELINE TEXT (not checked against this patient; use only as background): [NICE NG203 1.9.3, p.45] If a transfusion is indicated clinically in a person with anaemia of CKD, follow NICE's guideline on blood transfusion.

REFERENCE:
Transplant candidate: Avoid transfusion if possible (NICE 1.9.2); if clinically indicated, weigh the risks and benefits, including the effect on a future transplant. | Not a transplant candidate: Decide on symptoms, quality of life and underlying conditions as well as Hb, after discussing risks and benefits with the person (NICE 1.10.10–1.10.11).

ANSWER:
The evidence does not provide specific recommendations for initiating red cell transfusions in patients with anaemia of chronic kidney disease (CKD) based on the haemoglobin level of 72 g/L. The guidelines focus on the use of erythropoiesis-stimulating agents (ESAs) and iron therapy, but do not address the threshold for red cell transfusions. The guidelines suggest starting ESAs and iron therapy when the haemoglobin level is below 105 g/L, but do not specify when a transfusion should be given. Therefore, the decision on whether to initiate a red cell transfusion would need to be based on clinical judgment and the patient's symptoms, rather than a specific haemoglobin threshold.

---

### R127
QUESTION:
A patient with diabetes and CKD (eGFR 40, uACR 30 mg/mmol) is on a maximum tolerated ACE inhibitor. Should an SGLT2 inhibitor be started, according to UKKA 2023?
Clarifying question: Is the patient already taking an SGLT2 inhibitor?
Clinician's answer: The patient has type 2 diabetes.
Clarifying question: Does the patient have active foot disease (ulceration, infection, or ischaemia)?
Clinician's answer: As I said: The patient has type 2 diabetes. Nothing else is known.

CONTEXT (14 items):
[C1] APPLIES TO THIS CASE: [UKKA 2023 use.people_with_type_2_dm.1] grade 1A, p.3: start / offer: an SGLT2 inhibitor
met: diabetes_type = T2 ✓; eGFR between 20.0–45.0 mL/min/1.73m² ✓; kidney_transplant = False ✓; primary_kidney_disease ≠ ADPKD ✓
text: We recommend initiating SGLT-2 inhibition in people with chronic kidney disease and type 2 diabetes, irrespective of primary kidney disease, for any of the following 4 clinical scenarios: a) eGFR of 20–45 mL/min/1.73 m² b) eGFR of > 45 mL/min/1.73 m² and a urinary albumin-to-creatinine ratio (uACR) of ≥ 25 mg/mmol c) Symptomatic heart failure, irrespective of ejection fraction d) Established coronary disease [Footnote a: excludes people with polycystic kidney disease, type 1 diabetes, or a kidne

[C2] WOULD APPLY DEPENDING ON UNKNOWN FACTS: [UKKA 2023 implementation.acute_decompensated_heart_failure.1] grade 2B, p.5: start / offer: an SGLT2 inhibitor
met: eGFR ≥ 20.0 mL/min/1.73m² ✓
text: We suggest initiating SGLT-2 inhibition in people with CKD (eGFR ≥ 20 mL/min/1.73 m²) with acute decompensated heart failure
applies only if: acute_decompensated_hf = True (not known for this patient)

[C3] DOES NOT APPLY TO THIS PATIENT (a stated fact rules it out): [UKKA 2023 use.people_without_dm.1] p.3: start / offer: an SGLT2 inhibitor
does not apply because: requires diabetes_type = none, but the patient has diabetes_type = T2
text: We recommend initiating SGLT-2 inhibition in people with chronic kidney disease, irrespective of primary kidney disease, for any of the following clinical scenarios: (a) eGFR of ≥ 20 mL/min/1.73 m² and a urinary albumin-to-creatinine ratio (uACR) of ≥ 25 mg/mmol (b) Symptomatic heart failure, irrespective of ejection fraction [Footnote a: excludes people with polycystic kidney disease, type 1 diab

[C4] DOES NOT APPLY TO THIS PATIENT (a stated fact rules it out): [UKKA 2023 implementation.people_with_or_without_dm_excluding_type_1.4] p.4: continue: an SGLT2 inhibitor (until the need for dialysis or kidney transplantation arises)
does not apply because: requires on_sglt2i = True, but the patient has on_sglt2i = no
text: We recommend that SGLT-2 inhibition can be continued until the need for dialysis or kidney transplantation arises

[C5] DOES NOT APPLY TO THIS PATIENT (a stated fact rules it out): [UKKA 2023 use.people_with_type_2_dm.2] p.3: start / offer: an SGLT2 inhibitor (to modify cardiovascular risk and slow kidney function decline (eGFR > 45–60 mL/min/1.73 m²))
does not apply because: requires eGFR > 45.0 mL/min/1.73m², but the patient has eGFR = 40 mL/min/1.73m²; requires uACR < 25.0 mg/mmol, but the patient has uACR = 30 mg/mmol
text: We suggest initiating SGLT-2 inhibition to modify cardiovascular risk and slow rate of kidney function decline in people with an eGFR > 45–60 mL/min/1.73 m² and a uACR of < 25 mg/mmol, recognising effects on glycaemic control will be limited

[C6] DOES NOT APPLY TO THIS PATIENT (a stated fact rules it out): [UKKA 2023 use.people_with_type_2_dm.3] p.3: start / offer: an SGLT2 inhibitor (consider initiating to slow progression)
does not apply because: requires eGFR < 20.0 mL/min/1.73m², but the patient has eGFR = 40 mL/min/1.73m²
text: We suggest clinicians consider initiating SGLT-2 inhibition in people with an eGFR below 20 mL/min/1.73 m² to slow progression of kidney disease

[C7] DOES NOT APPLY TO THIS PATIENT (a stated fact rules it out): [UKKA 2023 use.people_without_dm.2] p.3: start / offer: an SGLT2 inhibitor (to slow rate of kidney function decline)
does not apply because: requires diabetes_type = none, but the patient has diabetes_type = T2; requires uACR < 25.0 mg/mmol, but the patient has uACR = 30 mg/mmol
text: We recommend initiating SGLT-2 inhibition to slow rate of kidney function decline in people with an eGFR of 20–45 mL/min/1.73 m² and a uACR of < 25 mg/mmol [Footnote b: urinary protein-to-creatinine ratio of 35 mg/mmol can be considered equivalent]

[C8] DOES NOT APPLY TO THIS PATIENT (a stated fact rules it out): [UKKA 2023 implementation.peripheral_vascular_disease_and_amputation_risk.1] p.4: avoid / do not use: an SGLT2 inhibitor (avoid initiation)
does not apply because: requires active_foot_disease = True, but the patient has active_foot_disease = no
text: We suggest avoiding initiation of SGLT-2 inhibitors in the presence of active foot disease (infection, ulceration and ischaemia) and withholding treatment in those who develop foot complications whilst taking an SGLT-2 inhibitor

[C9] ASSUMPTIONS: kidney_transplant = False (assumed: exclusion in UKKA 2023 use.people_with_type_2_dm.1 (1A), p.3 not mentioned); primary_kidney_disease = other (assumed: exclusion in UKKA 2023 use.people_with_type_2_dm.1 (1A), p.3 not mentioned)

[C10] CAVEATS: stop: an SGLT2 inhibitor if pregnant = True — UKKA 2023 implementation.children_pregnancy_and_breastfeeding.2 (2D), p.5; avoid / do not use: an SGLT2 inhibitor (do not use in women who are breastfeeding) if sex = female and breastfeeding = True — UKKA 2023 implementation.children_pregnancy_and_breastfeeding.3 (2D), p.5

[C11] WHY (guideline rationale): [UKKA 2023 rationale, p.5] CREDENCE, DAPA-CKD and EMPA-KIDNEY have consistently shown that SGLT-2 inhibition significantly and importantly reduces the risk of progression of CKD in broad ranges of people with CKD, including in people with diabetic kidney disease and kidney disease of non-diabetic aetiology [1–4]. SGLT-2 inhibitors also reduce risk of acute kidney injury and cardiovascular disease [4, 5]. Participants were enrolled down to an estimated glomerular filtration rate (eGFR) of 20 mL/min/1.73 m² , and there is no evidence that the beneficial effects of SGLT-2 inhibition on kidney disease progression or cardiovascular risk are attenuated across the spectrum of eGFR studied [4]. In EMPA-KIDNEY, participants we

[C12] WHY (guideline rationale): [UKKA 2023 rationale, p.16] Multiple small-scale randomised controlled trials provide evidence that SGLT-2 inhibition is safe in a population presenting to hospital with acute decompensated heart failure (ADHF) [55–59]. Furthermore, the moderate-sized EMPULSE trial demonstrates that individuals treated with SGLT-2 inhibition for ADHF are more likely to yield clinical benefit than those treated with placebo [60]. Trials in ADHF enrolled people with eGFR > 15 mL/ min/1.73 m² , with the largest trial (EMPULSE) enrolling those with eGFR ≥ 20 mL/min/1.73 m² . More evidence from large, well-conducted randomised controlled trials (such as the DAPA ACT HF-TIMI 68 trial [61]) will provide more comprehensive evidence to support

[C13] OTHER RETRIEVED GUIDELINE TEXT (not checked against this patient; use only as background): [UKKA 2023 use.people_with_type_2_dm.2, p.3] We suggest initiating SGLT-2 inhibition to modify cardiovascular risk and slow rate of kidney function decline in people with an eGFR > 45–60 mL/min/1.73 m² and a uACR of < 25 mg/mmol, recognising effects on glycaemic control will be limited

[C14] OTHER RETRIEVED GUIDELINE TEXT (not checked against this patient; use only as background): [UKKA 2023 use.people_without_dm.1, p.3] We recommend initiating SGLT-2 inhibition in people with chronic kidney disease, irrespective of primary kidney disease, for any of the following clinical scenarios: (a) eGFR of ≥ 20 mL/min/1.73 m² and a urinary albumin-to-creatinine ratio (uACR) of ≥ 25 mg/mmol (b) Symptomatic heart failure, irrespective of ejection fraction [Footnote a: excludes people with polycystic kidney disease, type 1 diab

REFERENCE:
Yes, initiate an SGLT2 inhibitor (eGFR 20–45; UKKA, 1A).

ANSWER:
[UKKA 2023 use.people_with_type_2_dm.1] recommends starting an SGLT2 inhibitor in this patient with type 2 diabetes and chronic kidney disease (eGFR 40, uACR 30 mg/mmol). If the patient has acute decompensated heart failure, [UKKA 2023 implementation.acute_decompensated_heart_failure.1] would also recommend starting an SGLT2 inhibitor, but this condition is not known for this patient.

---

### R128
QUESTION:
An adult's eGFR fell from 52 to 38 ml/min/1.73 m² over 10 months, confirmed on repeat testing. Per NICE NG203, is this accelerated progression, and what does it imply?

CONTEXT (0 items):
(no context)

REFERENCE:
Yes. It is a sustained decrease of about 27% (more than 25%) with a change in GFR category (G3a to G3b) within 12 months, which meets NICE's definition of accelerated progression. Such a decline means an increased risk of progression to end-stage renal disease.

ANSWER:
According to NICE NG203, an eGFR decline from 52 to 38 ml/min/1.73 m² over 10 months is considered accelerated progression of chronic kidney disease (CKD). This rapid decline may imply a higher risk of further kidney function loss and could necessitate more frequent monitoring and intervention to manage underlying causes and slow disease progression.

---

### R129
QUESTION:
An adult with anaemia of CKD who is receiving ESA therapy and is not on haemodialysis is found to be iron deficient; there is no contraindication to intravenous iron. Per NICE NG203, which iron route and regimen should be offered?

CONTEXT (0 items):
(no context)

REFERENCE:
Offer intravenous iron (oral iron only if IV iron is contraindicated or the person declines it after discussion). Because she is not on haemodialysis, consider high-dose, low-frequency IV iron (at most 2 infusions of at least 500 mg each), taking into account preferences, costs and resuscitation facilities.

ANSWER:
According to NICE NG203 (2023, Recommendation 11.1.1), intravenous iron should be offered to adults with chronic kidney disease (CKD) who are receiving erythropoiesis-stimulating agent (ESA) therapy and are iron deficient, provided there are no contraindications to its use.

---

### R130
QUESTION:
A 12-year-old with CKD and no diabetes. Should an ACE inhibitor or ARB be started, and does the child need specialist referral?

CONTEXT (0 items):
(no context)

REFERENCE:
ACR >= 70 mg/mmol: Offer an ARB or ACE inhibitor titrated to the highest tolerated dose (NICE 1.6.6) and refer for specialist assessment (NICE 1.5.6). | ACR 30–70 mg/mmol: Do not start; monitor and consider discussing with a nephrologist (NICE 1.6.6). Refer for specialist assessment, since ACR is 3 mg/mmol or more (NICE 1.5.6).

ANSWER:
For a 12-year-old with CKD and no diabetes, the guidelines do not provide specific recommendations on whether to start an ACE inhibitor or ARB. Additionally, there is no clear guidance on the need for specialist referral in this scenario. However, in general, ACE inhibitors or ARBs may be considered to slow the progression of CKD, but this should be decided on a case-by-case basis with input from a nephrologist.
