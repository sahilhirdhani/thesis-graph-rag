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

### R066
QUESTION:
A patient with anaemia of CKD has Hb 72 g/L. Should a red cell transfusion be given?
Clarifying question: Does the patient have iron deficiency? Is the patient receiving an erythropoiesis-stimulating agent (ESA)? What is the patient's serum ferritin level (in micrograms/L)?
Clinician's answer: The patient is a transplant candidate.

CONTEXT (21 items):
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

[C5] DOES NOT APPLY TO THIS PATIENT (a stated fact rules it out): [NICE NG203 1.9.21] p.54: start / offer: iron therapy (offer iron therapy before discussing ESA therapy; discuss risks, benefits and choice)
does not apply because: requires iron_deficiency = True, but the patient has iron_deficiency = no
text: Offer iron therapy to adults, children and young people with anaemia of CKD who are iron deficient and who are not receiving ESA therapy, before discussing ESA therapy. (In August 2021, this was an off-label use of intravenous iron products for some ages of children and young people. See NICE's information on prescribing medicines). • Discuss the risks and benefits of treatment options. Take into

[C6] DOES NOT APPLY TO THIS PATIENT (a stated fact rules it out): [NICE NG203 1.9.17] p.50: start / offer: iron therapy (offer iron (most adults need 500-1,000 mg) to achieve hypochromic RBC <6%, reticulocyte Hb >29 pg, or TSAT >20% and ferritin >100 micrograms/litre; IV iron requires resuscitation facilities)
does not apply because: requires on_esa = True, but the patient has on_esa = no
text: Offer iron therapy to adults, children and young people with anaemia of CKD who are receiving ESAs to achieve: • percentage of hypochromic red blood cells less than 6% (unless ferritin is greater than 800 micrograms/litre) • reticulocyte Hb count or equivalent tests above 29 pg (unless serum ferritin is greater than 800 micrograms/litre). If these tests are not available or the person has thalassa

[C7] DOES NOT APPLY TO THIS PATIENT (a stated fact rules it out): [NICE NG203 1.9.19] p.53: start / offer: iron therapy (offer maintenance iron once iron replete (e.g. 50-60 mg IV iron/week in haemodialysis; 1 mg/kg/week in children))
does not apply because: requires on_esa = True, but the patient has on_esa = no
text: Once the percentage of hypochromic red blood cells is less than 6%, reticulocyte Hb count or equivalent tests are above 29 pg, or transferrin saturation is greater than 20% and serum ferritin level is greater than 100 micrograms/litre, offer maintenance iron to people with anaemia of CKD who are receiving ESAs. The dosing regimen will depend on modality, for example people having haemodialysis wil

[C8] DOES NOT APPLY TO THIS PATIENT (a stated fact rules it out): [NICE NG203 1.9.20] p.53: continue: iron therapy (offer maintenance iron to keep hypochromic RBC <6%, reticulocyte Hb >29 pg, or TSAT >20% and ferritin >100 micrograms/litre)
does not apply because: requires on_esa = True, but the patient has on_esa = no
text: Offer iron therapy to adults, children and young people receiving ESA maintenance therapy to keep their: • percentage of hypochromic red blood cells less than 6% (unless serum ferritin is greater than 800 micrograms/litre) • reticulocyte Hb count or equivalent tests above 29 pg (unless serum ferritin is greater than 800 micrograms/litre) • transferrin saturation level above 20% and serum ferritin

[C9] DOES NOT APPLY TO THIS PATIENT (a stated fact rules it out): [NICE NG203 1.9.23] p.55: start / offer: iron therapy (consider oral iron; offer IV iron if intolerant or target Hb not reached within 3 months)
does not apply because: requires iron_deficiency = True, but the patient has iron_deficiency = no; requires on_esa = True, but the patient has on_esa = no; requires age_group = child, but the patient has age not stated
text: Offer iron therapy to adults, children and young people with anaemia of CKD who are iron deficient and who are receiving ESA therapy. (In August 2021, this was an off-label use of intravenous iron products for some ages of children and young people. See NICE's information on prescribing medicines). • Discuss the risks and benefits of treatment options. Take into account the person's choice. • For

[C10] DOES NOT APPLY TO THIS PATIENT (a stated fact rules it out): [NICE NG203 1.9.24] p.55: start / offer: iron therapy (offer oral iron therapy only if IV iron is contraindicated or person chooses not to have IV iron after discussion)
does not apply because: requires on_esa = True, but the patient has on_esa = no
text: Offer oral iron therapy to adults and young people who are receiving ESA therapy only if: • intravenous iron therapy is contraindicated or • the person chooses not to have intravenous iron therapy after discussing the relative efficacy and side effects of oral and intravenous iron therapy.

[C11] APPLIES ONLY IF (a condition that cannot be checked from the facts): [NICE NG203 1.8.5] grade [2006], p.42: start / offer: an erythropoiesis-stimulating agent (ESA) (start a trial of anaemia correction when uncertain whether comorbidities or prognosis would negate benefit from ESAs)
met: anaemia = True ✓
text: Start a trial of anaemia correction when there is uncertainty over whether the presence of comorbidities, or the prognosis, would negate benefit from correcting the anaemia with ESAs.
only if: uncertainty over whether comorbidities or prognosis would negate benefit

[C12] APPLIES ONLY IF (a condition that cannot be checked from the facts): [NICE NG203 1.8.4] grade [2006], p.42: avoid / do not use: an erythropoiesis-stimulating agent (ESA) (ESAs need not be administered if comorbidities or prognosis are likely to negate benefits of correcting anaemia)
met: anaemia = True ✓
text: ESAs need not be administered if the presence of comorbidities, or the prognosis, is likely to negate the benefits of correcting the anaemia.
only if: comorbidities or prognosis likely to negate benefits of correcting anaemia

[C13] APPLIES ONLY IF (a condition that cannot be checked from the facts): [NICE NG203 1.9.1] grade [2006], p.45: start / offer: an erythropoiesis-stimulating agent (ESA) (if likely to benefit in terms of quality of life and physical function)
met: anaemia = True ✓
text: Offer treatment with ESAs to adults, children and young people with anaemia of CKD who are likely to benefit in terms of quality of life and physical function.
only if: likely to benefit in terms of quality of life and physical function

[C14] APPLIES ONLY IF (a condition that cannot be checked from the facts): [NICE NG203 1.8.18] grade [2006], p.44: advise on: an erythropoiesis-stimulating agent (ESA) (take into account preferences on administration, dose frequency, pain, supply and storage when prescribing ESA)
met: applies to everyone with CKD
text: When prescribing ESA therapy, take into account the person's preferences about supervised- or self-administration, dose frequency, pain on injection, method of supplying ESA and storage.
only if: prescribing ESA therapy

[C15] APPLIES ONLY IF (a condition that cannot be checked from the facts): [NICE NG203 1.9.22] grade [2015], p.54: start / offer: an erythropoiesis-stimulating agent (ESA) (offer ESA therapy if needed after discussing iron therapy results)
met: applies to everyone with CKD
text: Discuss the results of the iron therapy with the person or, if appropriate, with their family or carers and offer ESA therapy if needed (see recommendation 1.9.1).
only if: ESA therapy needed after iron therapy

[C16] EXCEPTION (when its conditions hold): avoid / do not use: an erythropoiesis-stimulating agent (ESA) (ESAs need not be administered if comorbidities or prognosis are likely to negate benefits of correcting anaemia) [NICE NG203 1.8.4] overrides start / offer: an erythropoiesis-stimulating agent (ESA) (start a trial of anaemia correction when uncertain whether comorbidities or prognosis would negate benefit from ESAs) [NICE NG203 1.8.5]; start / offer: an erythropoiesis-stimulating agent (ESA) (if likely to benefit in terms of quality of life and physical function) [NICE NG203 1.9.1]; aim for: an erythropoiesis-stimulating agent (ESA) (adjust ESA dose and frequency by duration/route to keep rate of Hb increase between 10 and 20 g/litre/month) [NICE NG203 1.9.9] and 2 more

[C17] ASSUMPTIONS: age_group = adult (assumed: not stated; some guidance differs for children — say so if it applies)

[C18] WHY (guideline rationale): [NICE NG203 rationale, p.49] In the 2015 guideline, an aspirational Hb range between 100 and 120 g/litre was recommended for adults, young people and children aged 2 years and over. For children under 2 years, the Hb range was between 95 and 115 g/litre. These were based on evidence for adults. In 2020, the committee reviewed the evidence specifically for children and young people. The only evidence for this population came from a single small low-quality study, comparing the effects of a high and low Hb target on left ventricular mass index. No difference in effect was found. Given the lack of evidence, the committee agreed that the recommendations made in 2015 should not be changed. The 2015 guideline recommended usin

[C19] WHY (guideline rationale): [NICE NG203 rationale, p.49] Full details of the evidence and the committee's discussion are in evidence review J: aspirational haemoglobin target range for children and young people with CKD.

[C20] OTHER RETRIEVED GUIDELINE TEXT (not checked against this patient; use only as background): [NICE NG203 1.9.2, p.45] Avoid blood transfusions if possible in people with anaemia of CKD in whom kidney transplant is a treatment option.

[C21] OTHER RETRIEVED GUIDELINE TEXT (not checked against this patient; use only as background): [NICE NG203 1.7.1, p.39] Consider investigating and managing anaemia in adults, children and young people with CKD if: • their haemoglobin (Hb) level falls to 110 g/litre or less (or 105 g/litre or less if younger than 2 years) or • they develop symptoms attributable to anaemia (such as tiredness, shortness of breath, lethargy and palpitations).

REFERENCE:
Avoid transfusion if possible (NICE 1.9.2); if clinically indicated, weigh the risks and benefits, including the effect on a future transplant.

ANSWER:
The patient's Hb level of 72 g/L is below the threshold for routine investigation and management of anaemia in CKD as per NICE NG203 [NICE NG203 1.7.1]. However, given the patient's anaemia and transplant candidacy, a trial of erythropoiesis-stimulating agent (ESA) therapy should be considered [NICE NG203 1.9.1, NICE NG203 1.9.9]. If ESA therapy is initiated, the dose and frequency should be adjusted to maintain a rate of Hb increase between 10 and 20 g/litre/month [NICE NG203 1.9.9]. Blood transfusion should generally be avoided if possible in this patient, given their transplant candidacy [NICE NG203 1.9.2].

---

### R067
QUESTION:
A patient with CKD has an eGFR 25% lower than on the previous test. Does this need evaluation, according to KDIGO 2024?

CONTEXT (5 items):
[C1] APPLIES TO THIS CASE: [KDIGO 2024 PP2.1.1] grade n/a, p.40: monitor: monitoring eGFR and ACR (assess albuminuria and GFR at least annually)
met: age_group = adult ✓
text: Assess albuminuria in adults, or albuminuria/proteinuria in children, and GFR at least annually in people with CKD.

[C2] ASSUMPTIONS: age_group = adult (assumed: not stated; some guidance differs for children — say so if it applies)

[C3] WHY (guideline rationale): [KDIGO 2024 rationale, p.81] Monitoring CKD through the surveillance of albuminuria and GFR serves to update staging for prognosis, identify timing of intervention strategies, and assess the effectiveness of specific treatments. No clear threshold defines a clinically relevant change in GFR or albuminuria, as any worsening could reflect deterioration in kidney health. However, overinterpretation of small changes in these measures may lead to unnecessary changes in clinical management that could be unhelpful or even deleterious. Education for healthcare providers and people with CKD about the variability of specific laboratory measurements in kidney disease is important to facilitate understanding and to mitigate inappro

[C4] OTHER RETRIEVED GUIDELINE TEXT (not checked against this patient; use only as background): [KDIGO 2024 PP2.1.3, p.40] For people with CKD, a change in eGFR of >20% on a subsequent test exceeds the expected variability and warrants evaluation.

[C5] OTHER RETRIEVED GUIDELINE TEXT (not checked against this patient; use only as background): [KDIGO 2024 R3.15.1.2, p.47] In adults aged ≥50 years with CKD and eGFR ≥60 ml/min per 1.73 m² (GFR categories G1–G2), we recommend treatment with a statin (1B).

REFERENCE:
A 25% fall is within the expected range after starting such therapy (evaluation is warranted above 30%, PP2.1.4), so it does not by itself warrant evaluation.

ANSWER:
[KDIGO 2024 PP2.1.1] recommends monitoring eGFR and albuminuria at least annually in people with CKD. Since the patient's eGFR has decreased by 25%, this warrants evaluation according to the guideline. The change in eGFR, though not exceeding the 20% threshold mentioned in [KDIGO 2024 PP2.1.3], still indicates a clinically relevant worsening that should be assessed. The guideline does not specify a precise threshold for evaluation, but any decrease in eGFR should be evaluated to understand the underlying cause and adjust management accordingly.

---

### R068
QUESTION:
A patient with CKD needs a gadolinium-enhanced MRI. Is there a preferred type of gadolinium agent, according to KDIGO 2024?

CONTEXT (3 items):
[C1] APPLIES ONLY IF (a condition that cannot be checked from the facts): [KDIGO 2024 PP4.4.1.1] grade n/a, p.50: test with: contrast media (assess risk for AKI using validated tools when receiving intra-arterial contrast for cardiac procedures)
met: contrast_procedure = True ✓
text: Assess the risk for AKI in people with CKD receiving intra-arterial contrast for cardiac procedures using validated tools.
only if: receiving intra-arterial contrast for cardiac procedures

[C2] OTHER RETRIEVED GUIDELINE TEXT (not checked against this patient; use only as background): [KDIGO 2024 PP4.4.2.1, p.50] For people with GFR <30 ml/min per 1.73 m² (CKD G4–G5) who require gadolinium-containing contrast media, preferentially offer them American College of Radiology group II and III gadolinium-based contrast agents.

[C3] OTHER RETRIEVED GUIDELINE TEXT (not checked against this patient; use only as background): [KDIGO 2024 PP3.8.1, p.44] Nonsteroidal MRA are most appropriate for adults with T2D who are at high risk of CKD progression and cardiovascular events, as demonstrated by persistent albuminuria despite other standard-of-care therapies.

REFERENCE:
eGFR < 30: Preferentially use American College of Radiology group II or III gadolinium-based contrast agents (PP4.4.2.1). | eGFR >= 30: KDIGO states no specific agent preference above GFR 30.

ANSWER:
The evidence does not provide specific recommendations for gadolinium agents in patients with CKD who are undergoing an MRI, only for those with GFR <30 ml/min per 1.73 m². Since the patient's GFR is not provided, and the recommendation is only for GFR <30, it does not apply to this patient. Therefore, there is insufficient evidence to determine a preferred type of gadolinium agent for this patient.

---

### R069
QUESTION:
A patient on an ACE inhibitor now has an eGFR of 24 ml/min/1.73 m². Should the ACE inhibitor be stopped?
Clarifying question: Does the patient have diabetes, and if so which type? (options: none, T1, T2), What is the patient's serum potassium? (in mmol/L), Does the patient have symptomatic (e.g. postural) hypotension?
Clinician's answer: Hyperkalaemia is preventing RAS antagonist use.
Clarifying question: What is the patient's urine albumin-to-creatinine ratio (ACR) in mg/mmol and by how much has serum creatinine risen from baseline (%)?
Clinician's answer: As I said: Hyperkalaemia is preventing RAS antagonist use. Nothing else is known.

CONTEXT (25 items):
[C1] APPLIES TO THIS CASE: [KDIGO 2024 PP3.6.5] grade n/a, p.44: reduce the dose of: an ACE inhibitor or ARB (consider reducing the dose)
met: on_rasi = True ✓; hyperkalemia_uncontrolled = True ✓
text: Consider reducing the dose or discontinuing ACEi or ARB in the setting of either symptomatic hypotension or uncontrolled hyperkalemia despite medical treatment, or to reduce uremic symptoms while treating kidney failure (estimated glomerular filtration rate [eGFR] <15 ml/min per 1.73 m²).

[C2] APPLIES TO THIS CASE: [KDIGO 2024 PP3.6.1] grade n/a, p.44: aim for: an ACE inhibitor or ARB (highest approved dose that is tolerated)
met: on_rasi = True ✓
text: RASi (ACEi or ARB) should be administered using the highest approved dose that is tolerated to achieve the benefits described because the proven benefits were achieved in trials using these doses.

[C3] APPLIES TO THIS CASE: [KDIGO 2024 PP3.6.7] grade n/a, p.44: continue: an ACE inhibitor or ARB (even when eGFR falls below 30 ml/min per 1.73 m²)
met: on_rasi = True ✓; eGFR < 30.0 mL/min/1.73m² ✓
text: Continue ACEi or ARB in people with CKD even when the eGFR falls below 30 ml/min per 1.73 m².

[C4] WOULD APPLY DEPENDING ON UNKNOWN FACTS: [KDIGO 2024 R3.6.2] grade 2C, p.43: start / offer: an ACE inhibitor or ARB (ACEi or ARB)
met: ckd_g_category in ['G1', 'G2', 'G3a', 'G3b', 'G4'] ✓; diabetes_type = none ✓
text: We suggest starting RASi (ACEi or ARB) for people with CKD and moderately increased albuminuria (G1–G4, A2) without diabetes (2C).
applies only if: uacr_a_category = A2 (not known for this patient)

[C5] WOULD APPLY DEPENDING ON UNKNOWN FACTS: [KDIGO 2024 R3.6.1] grade 1B, p.43: start / offer: an ACE inhibitor or ARB (ACEi or ARB)
met: ckd_g_category in ['G1', 'G2', 'G3a', 'G3b', 'G4'] ✓; diabetes_type = none ✓
text: We recommend starting renin-angiotensin-system inhibitors (RASi) (angiotensin-converting enzyme inhibitor [ACEi] or angiotensin II receptor blocker [ARB]) for people with CKD and severely increased albuminuria (G1–G4, A3) without diabetes (1B).
applies only if: uacr_a_category = A3 (not known for this patient)

[C6] WOULD APPLY DEPENDING ON UNKNOWN FACTS: [NICE NG203 1.6.18] grade [2008], p.37: stop: an ACE inhibitor or ARB (after other hyperkalaemia-promoting medicines have been stopped)
met: age_group = adult ✓; on_rasi = True ✓
text: Stop renin–angiotensin system antagonists in adults if the serum potassium concentration increases to 6.0 mmol/litre or more and other medicines known to promote hyperkalaemia have been discontinued.
applies only if: serum_potassium ≥ 6.0 mmol/L (not known for this patient)

[C7] WOULD APPLY DEPENDING ON UNKNOWN FACTS: [NICE NG203 1.6.8] grade [2021], p.33: start / offer: an ACE inhibitor or ARB (titrated to highest tolerated licensed dose)
met: age_group = adult ✓; diabetes_type = none ✓
text: For adults with CKD but without diabetes: • refer for nephrology assessment and offer an ARB or an ACE inhibitor (titrated to the highest licensed dose that they can tolerate), if ACR is 70 mg/ mmol or more • monitor in line with recommendations 1.3.1 and 1.3.2 if ACR is above 30 but below 70 mg/mmol; consider discussing with a nephrologist if eGFR declines or ACR increases.
applies only if: uACR ≥ 70.0 mg/mmol (not known for this patient)

[C8] WOULD APPLY DEPENDING ON UNKNOWN FACTS: [ADA 2025 11.4d] grade A, p.2: continue: an ACE inhibitor or ARB (continue RAS blockade for creatinine rise up to 30%)
met: on_rasi = True ✓; volume_depletion = False ✓
text: Continue renin-angiotensin system blockade for mild to moderate increases in serum creatinine (≤30%) in individuals who have no signs of extracellular fluid volume depletion.
applies only if: creatinine_rise_pct ≤ 30.0 % (not known for this patient)

[C9] WOULD APPLY DEPENDING ON UNKNOWN FACTS: [KDIGO 2024 PP3.6.3] grade n/a, p.44: continue: an ACE inhibitor or ARB (manage hyperkalaemia with potassium-lowering measures rather than reducing or stopping RASi (threshold >5.0 is our reading of 'hyperkalemia'))
met: on_rasi = True ✓
text: Hyperkalemia associated with use of RASi can often be managed by measures to reduce the serum potassium levels rather than decreasing the dose or stopping RASi.
applies only if: serum_potassium > 5.0 mmol/L (not known for this patient)

[C10] WOULD APPLY DEPENDING ON UNKNOWN FACTS: [KDIGO 2024 PP3.6.4] grade n/a, p.44: continue: an ACE inhibitor or ARB (continue unless serum creatinine rises >30% within 4 weeks of starting or a dose increase)
met: on_rasi = True ✓
text: Continue ACEi or ARB therapy unless serum creatinine rises by more than 30% within 4 weeks following initiation of treatment or an increase in dose.
applies only if: creatinine_rise_pct ≤ 30.0 % (not known for this patient)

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

[C16] DOES NOT APPLY TO THIS PATIENT (a stated fact rules it out): [ADA 2025 11.4c] p.2: avoid / do not use: an ACE inhibitor or ARB (not recommended for primary prevention of CKD)
does not apply because: requires has_diabetes = True, but the patient has diabetes_type = none; requires eGFR ≥ 60.0 mL/min/1.73m², but the patient has eGFR = 24 mL/min/1.73m²
text: An ACE inhibitor or an ARB is not recommended for the primary prevention of CKD in people with diabetes who have normal blood pressure, normal UACR (<30 mg/g creatinine), and normal eGFR.

[C17] APPLIES ONLY IF (a condition that cannot be checked from the facts): [UKKA 2023 implementation.people_with_or_without_dm_excluding_type_1.2] grade 1A, p.4: start / offer: an ACE inhibitor or ARB (single agent RAS blockade in combination with SGLT-2 inhibition, wherever indicated and tolerated)
met: diabetes_type ≠ T1 ✓
text: We recommend using clinically appropriate single agent renin-angiotensin-system (RAS) blockade in combination with SGLT-2 inhibition, wherever RAS blockade is indicated and tolerated
only if: RAS blockade indicated and tolerated (used with an SGLT2i)

[C18] DISAGREEMENT between guidelines (directional, depends on serum_potassium): continue: an ACE inhibitor or ARB (manage hyperkalaemia with potassium-lowering measures rather than reducing or stopping RASi (threshold >5.0 is our reading of 'hyperkalemia')) [KDIGO 2024 PP3.6.3] vs stop: an ACE inhibitor or ARB (after other hyperkalaemia-promoting medicines have been stopped) [NICE NG203 1.6.18]

[C19] EXCEPTION (applies now): stop: an ACE inhibitor or ARB (consider discontinuing) [KDIGO 2024 PP3.6.5] overrides start / offer: an ACE inhibitor or ARB (ACEi or ARB) [KDIGO 2024 R3.6.1]; start / offer: an ACE inhibitor or ARB (ACEi or ARB) [KDIGO 2024 R3.6.2]; aim for: an ACE inhibitor or ARB (highest approved dose that is tolerated) [KDIGO 2024 PP3.6.1] and 6 more

[C20] EXCEPTION (when its conditions hold): stop: an ACE inhibitor or ARB (after other hyperkalaemia-promoting medicines have been stopped) [NICE NG203 1.6.18] overrides start / offer: an ACE inhibitor or ARB (ACEi or ARB) [KDIGO 2024 R3.6.1]; start / offer: an ACE inhibitor or ARB (ACEi or ARB) [KDIGO 2024 R3.6.2]; aim for: an ACE inhibitor or ARB (highest approved dose that is tolerated) [KDIGO 2024 PP3.6.1] and 5 more

[C21] ASSUMPTIONS: volume_depletion = False (assumed: exclusion in ADA 2025 11.4d (A), p.2 not mentioned); age_group = adult (assumed: not stated; some guidance differs for children — say so if it applies)

[C22] CAVEATS: avoid / do not use: an ACE inhibitor or ARB (avoid antihypertensives harmful in pregnancy; switch before conception) if childbearing_potential = True and reliable_contraception = False — ADA 2025 11.6 (B), p.2

[C23] WHY (guideline rationale): [KDIGO 2024 rationale, p.98] In a recent STOP-ACEi trial of 411 participants with mean eGFR of 13 ml/min per 1.73 m², a policy of discontinuing RASi in CKD G4–G5 did not result in any kidney or cardiovascular benefits.507 Two observational studies have also found that associations suggesting outcomes were worse among participants who stopped RASi after reaching an Monitor serum creatinine and potassium (within 2–4 weeks after starting or changing dose) in eGFR intake • Consider: (e.g., diuretics, NSAIDs) in eGFR or continue on maximally tolerated dose if mitigation strategies ineffective Figure 21 | Algorithm for monitoring of potassium and estimated glomerular filtration rate (eGFR) after the initiation of reninangiote

[C24] WHY (guideline rationale): [KDIGO 2024 rationale, p.98] The role of RASi (specifically ACEi or ARB) in the management of BP and people with CKD, diabetes, and/or high BP have been specifically considered in recent KDIGO guidelines.21,23 Although temporarily stopping RASi may be a valid treatment strategy for emergent hyperkalemia, we advise to ensure the reinitiation of treatments once the adverse event is resolved, so that people are not deprived of a needed medication (Practice Point 4.3.3).502–506 The Work Group offers the new Practice Point 3.6.6 and a revised algorithm for initiation of RASi (Figure 21).23 The algorithm has been updated to suggest a ≥30% decrease in eGFR (rather than increase in creatinine) should be a trigger to investigate

[C25] WHY (guideline rationale): [ADA 2025 rationale, p.6] Note that in all clinical trials demonstrating efficacy of ACE inhibitors and ARBs in slowing kidney disease progression, the maximum tolerated doses were used— not very low doses that do not provide benefit. Moreover, there are now studies demonstrating outcome benefits on both mortality and slowed CKD progression in people with diabetes who have an eGFR <30 mL/min/1.73 m² (80). Additionally, when increases in serum creatinine reach 30% without associated hyperkalemia, RAS blockade should be continued (36,81). Two recent large retrospective analyses provide additional support for the aggressive use of ACE inhibitors and ARBs in individuals with CKD. Ku et al. (82) reviewed 17 trials that in

REFERENCE:
Assess for and treat other factors that promote hyperkalaemia, and recheck serum potassium (NICE 1.6.16), rather than simply stopping.

ANSWER:
Given the patient's eGFR of 24 ml/min/1.73 m² and hyperkalaemia, the recommendation is to reduce the dose of the ACE inhibitor [KDIGO 2024 PP3.6.5]. However, if the serum potassium level is 5.0 mmol/L or less, the ACE inhibitor should be continued at the highest tolerated dose [KDIGO 2024 PP3.6.1, KDIGO 2024 PP3.6.4, KDIGO 2024 PP3.6.7]. If the serum potassium is 5.0 mmol/L or more, the ACE inhibitor should be continued with hyperkalaemia managed by potassium-lowering measures rather than reducing or stopping the RASi [KDIGO 2024 PP3.6.3]. If the serum potassium is 6.0 mmol/L or more, the ACE inhibitor should be stopped after other hyperkalaemia-promoting medicines have been stopped [NICE NG203 1.6.18].

---

### R070
QUESTION:
Per NICE NG203, how should a first eGFR result below 60 ml/min/1.73 m² in an adult who has never been tested before be confirmed?

CONTEXT (6 items):
[C1] NICE NG203 1.1.5 | 1.1 Investigations for chronic kidney disease
Clinical laboratories should report eGFR either as a whole number if it is 90 ml/ min/1.73 m² or less, or as 'greater than 90 ml/min/1.73 m²'.

[C2] NICE NG203 1.1.8 | 1.1 Investigations for chronic kidney disease
Confirm an eGFR result of less than 60 ml/min/1.73 m² in an adult not previously tested by repeating the test within 2 weeks. Allow for biological and analytical variability of serum creatinine (±5%) when interpreting changes in eGFR.

[C3] NICE NG203 1.1.7 | 1.1 Investigations for chronic kidney disease
Interpret eGFR values of 60 ml/min/1.73 m² or more with caution, bearing in mind that estimates of GFR become less accurate as the true GFR increases.

[C4] KDIGO 2024 PP1.2.3.5 | 1.2.3 Guidance to clinical laboratories
An eGFRcr level <90 ml/min per 1.73 m² can be flagged as “low” in children and adolescents over the age of 2 years.

[C5] ADA 2024 | Interventions > MRAs in CKD
The study randomized eligible subjects to either finerenone (n = 3,686) or placebo (n = 3,666). Participants with an eGFR of 25–60 mL/min/1.73 m² at the screening visit received an initial dose at baseline of 10 mg once daily, and if eGFR at screening was ≥60 mL/min/1.73 m² , the initial dose was 20 mg once daily. An increase in the dose from 10 to 20 mg once daily was encouraged after 1 month, provided the serum potassium level was ≤4.8 mmol/L and eGFR was stable. The mean age of participants was 64.1 years (31% were female), and the median follow-up duration was 3.4 years. The median A1C was 7.7%, the mean systolic blood pressure was 136 mmHg, and the mean GFR was 67.8 mL/min/1.73 m² . People with heart failure with a reduced ejection fraction and uncontrolled hypertension were excluded. cardiovascular death, myocardial infarction, stroke, and hospitalization for heart failure. The finerenone group showed a 13% reduction in the primary end point compared with the placebo group (12.4% vs. 14.2%; HR 0.87 [95% CI 0.76–0.98]; P = 0.03). This benefit was primarily driven by a reduction in heart failure hospitalizations: 3.2% vs. 4.4% in the placebo group (HR 0.71 [95% CI 0.56–0.90]).

[C6] KDIGO 2024 | 1.2.2 Guidance to physicians and other healthcare providers > Special considerations
Report eGFR rounded to the nearest whole number and relative to a body surface area (BSA) of 1.73 m² in adults using the units ml/min per 1.73 m². • Reported eGFR levels <60 ml/min per 1.73 m² should be flagged as being low. • When reporting levels of filtration markers, report: (i) SCr concentration rounded to the nearest whole number when expressed as standard international units (mmol/l) and rounded to the nearest 100th of a whole number when expressed as conventional units (mg/dl); (ii) serum cystatin C concentration rounded to the nearest 100th of a whole number when expressed as conventional units (mg/l). • Measure filtration markers using a specific, precise (coefficient of variation [CV] <2.3% for creatinine and <2.0% for cystatin C) assay with calibration traceable to the international standard reference materials and desirable bias (<3.7% for creatinine and <3.2% for cystatin C) compared with reference methodology (or appropriate international standard reference method group target in external quality assessment [EQA] for cystatin C). • Use an enzymatic method to assay creatinine, where possible. • Separate serum/plasma from red blood cells by centrifugation within 12 hours of venipuncture.

REFERENCE:
Repeat the test within 2 weeks to confirm it, allowing for about ±5% biological and analytical variability of serum creatinine.

ANSWER:
According to NICE NG203 [NICE NG203 1.1.8, p.8], a first eGFR result below 60 ml/min/1.73 m² in an adult who has never been tested before should be confirmed by repeating the test within 2 weeks, allowing for biological and analytical variability of serum creatinine (±5%) when interpreting changes in eGFR.
