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

### R096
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
Encourage physical activity compatible with cardiovascular health, tolerance and frailty, an optimal BMI, and not using tobacco (PP3.2.1).

ANSWER:
[KDIGO 2024 PP3.2.2.2] advises avoiding sedentary behavior for the patient with CKD G3. [KDIGO 2024 R3.2.2.1] recommends engaging in moderate-intensity physical activity for at least 150 minutes per week, or as tolerated. [KDIGO 2024 PP3.2.1] encourages physical activity compatible with cardiovascular health, tolerance, and level of frailty. If the patient has a higher risk of falls, [KDIGO 2024 PP3.2.2.3] suggests providing advice on the intensity and type of exercises, but this does not apply to this patient as fall risk is unknown. The patient should avoid sedentary behavior and engage in moderate-intensity physical activity for at least 150 minutes per week, or as tolerated, and the activity should be compatible with their cardiovascular health, tolerance, and level of frailty.

---

### R097
QUESTION:
An adult with anaemia of CKD who is receiving ESA therapy and is not on haemodialysis is found to be iron deficient; there is no contraindication to intravenous iron. Per NICE NG203, which iron route and regimen should be offered?
Clarifying question: What is the patient's serum ferritin level in micrograms/L? Does the patient have anaemia of CKD?
Clinician's answer: I don't know; no further information is available.

CONTEXT (14 items):
[C1] APPLIES TO THIS CASE: [NICE NG203 1.9.20] grade [2015], p.53: continue: iron therapy (offer maintenance iron to keep hypochromic RBC <6%, reticulocyte Hb >29 pg, or TSAT >20% and ferritin >100 micrograms/litre)
met: on_esa = True ✓; serum_ferritin ≤ 800.0 micrograms/L ✓
text: Offer iron therapy to adults, children and young people receiving ESA maintenance therapy to keep their: • percentage of hypochromic red blood cells less than 6% (unless serum ferritin is greater than 800 micrograms/litre) • reticulocyte Hb count or equivalent tests above 29 pg (unless serum ferritin is greater than 800 micrograms/litre) • transferrin saturation level above 20% and serum ferritin level above 100 micrograms/litre (unless serum ferritin is greater than 800 micrograms/ litre). The

[C2] DOES NOT APPLY TO THIS PATIENT (a stated fact rules it out): [NICE NG203 1.9.23] p.55: start / offer: iron therapy (consider oral iron; offer IV iron if intolerant or target Hb not reached within 3 months)
does not apply because: requires anaemia = True, but the patient has anaemia = no; requires age_group = child, but the patient has age not stated
text: Offer iron therapy to adults, children and young people with anaemia of CKD who are iron deficient and who are receiving ESA therapy. (In August 2021, this was an off-label use of intravenous iron products for some ages of children and young people. See NICE's information on prescribing medicines). • Discuss the risks and benefits of treatment options. Take into account the person's choice. • For

[C3] DOES NOT APPLY TO THIS PATIENT (a stated fact rules it out): [NICE NG203 1.9.17] p.50: start / offer: iron therapy (offer iron (most adults need 500-1,000 mg) to achieve hypochromic RBC <6%, reticulocyte Hb >29 pg, or TSAT >20% and ferritin >100 micrograms/litre; IV iron requires resuscitation facilities)
does not apply because: requires anaemia = True, but the patient has anaemia = no
text: Offer iron therapy to adults, children and young people with anaemia of CKD who are receiving ESAs to achieve: • percentage of hypochromic red blood cells less than 6% (unless ferritin is greater than 800 micrograms/litre) • reticulocyte Hb count or equivalent tests above 29 pg (unless serum ferritin is greater than 800 micrograms/litre). If these tests are not available or the person has thalassa

[C4] DOES NOT APPLY TO THIS PATIENT (a stated fact rules it out): [NICE NG203 1.9.19] p.53: start / offer: iron therapy (offer maintenance iron once iron replete (e.g. 50-60 mg IV iron/week in haemodialysis; 1 mg/kg/week in children))
does not apply because: requires anaemia = True, but the patient has anaemia = no
text: Once the percentage of hypochromic red blood cells is less than 6%, reticulocyte Hb count or equivalent tests are above 29 pg, or transferrin saturation is greater than 20% and serum ferritin level is greater than 100 micrograms/litre, offer maintenance iron to people with anaemia of CKD who are receiving ESAs. The dosing regimen will depend on modality, for example people having haemodialysis wil

[C5] DOES NOT APPLY TO THIS PATIENT (a stated fact rules it out): [NICE NG203 1.9.18] p.51: start / offer: iron therapy (offer high-dose IV iron regimen for in-centre haemodialysis (maximum BNFc regimen for children/young people))
does not apply because: requires dialysis_modality = haemodialysis, but the patient has dialysis_modality = none
text: Offer a high-dose intravenous iron regimen to adults, children and young people with stage 5 CKD on in-centre (hospital or satellite unit) haemodialysis, if they have iron deficiency (see recommendation 1.7.3). See table 3 for an example of a high-dose intravenous iron regimen for adults or use a bioequivalent dose of iron. For children and young people, use the maximum dosing regimen in the Briti

[C6] DOES NOT APPLY TO THIS PATIENT (a stated fact rules it out): [NICE NG203 1.9.21] p.54: start / offer: iron therapy (offer IV iron therapy; offer oral iron only if IV iron is contraindicated or declined after discussion)
does not apply because: requires anaemia = True, but the patient has anaemia = no; requires on_esa = False, but the patient has on_esa = yes; requires dialysis_modality = haemodialysis, but the patient has dialysis_modality = none
text: Offer iron therapy to adults, children and young people with anaemia of CKD who are iron deficient and who are not receiving ESA therapy, before discussing ESA therapy. (In August 2021, this was an off-label use of intravenous iron products for some ages of children and young people. See NICE's information on prescribing medicines). • Discuss the risks and benefits of treatment options. Take into

[C7] DOES NOT APPLY TO THIS PATIENT (a stated fact rules it out): [NICE NG203 1.9.18] p.51: temporarily withhold: iron therapy (withhold IV iron dose in children and young people when serum ferritin >800 micrograms/litre)
does not apply because: requires dialysis_modality = haemodialysis, but the patient has dialysis_modality = none; requires serum_ferritin > 800.0 micrograms/L, but the patient has serum_ferritin = 0 micrograms/L
text: Offer a high-dose intravenous iron regimen to adults, children and young people with stage 5 CKD on in-centre (hospital or satellite unit) haemodialysis, if they have iron deficiency (see recommendation 1.7.3). See table 3 for an example of a high-dose intravenous iron regimen for adults or use a bioequivalent dose of iron. For children and young people, use the maximum dosing regimen in the Briti

[C8] APPLIES ONLY IF (a condition that cannot be checked from the facts): [NICE NG203 1.9.25] grade [2015], p.55: start / offer: iron therapy (consider high-dose low-frequency IV iron (max 2 infusions, min 500 mg each for adults) for iron repletion, considering preferences, costs and resuscitation facilities)
met: age_group = adult ✓; dialysis_modality ≠ haemodialysis ✓
text: When offering intravenous iron therapy to people not having haemodialysis, consider high-dose low-frequency intravenous iron as the treatment of choice for adults and young people when trying to achieve iron repletion. Take into account all of the following: • preferences of the person with anaemia of CKD or, if appropriate, their family or carers • nursing and administration costs • cost of local medicine supply • provision of resuscitation facilities. High-dose and low-frequency iron is a maxi
only if: offering intravenous iron therapy for iron repletion

[C9] APPLIES ONLY IF (a condition that cannot be checked from the facts): [NICE NG203 1.9.24] grade [2015], p.55: start / offer: iron therapy (offer oral iron therapy only if IV iron is contraindicated or person chooses not to have IV iron after discussion)
met: age_group = adult ✓; on_esa = True ✓
text: Offer oral iron therapy to adults and young people who are receiving ESA therapy only if: • intravenous iron therapy is contraindicated or • the person chooses not to have intravenous iron therapy after discussing the relative efficacy and side effects of oral and intravenous iron therapy.
only if: IV iron contraindicated or patient declines IV iron

[C10] APPLIES ONLY IF (a condition that cannot be checked from the facts): [NICE NG203 1.9.22] grade [2015], p.54: advise on: iron therapy (discuss results of iron therapy with the person or family/carers)
met: applies to everyone with CKD
text: Discuss the results of the iron therapy with the person or, if appropriate, with their family or carers and offer ESA therapy if needed (see recommendation 1.9.1).
only if: completed iron therapy

[C11] APPLIES ONLY IF (a condition that cannot be checked from the facts): [NICE NG203 1.9.14] grade [2006, amended 2011], p.50: start / offer: iron therapy (optimise iron status before or at the same time as starting ESAs and during maintenance ESA treatment)
met: applies to everyone with CKD
text: Optimise iron status before or at the same time as starting ESAs and during maintenance treatment with ESAs.
only if: starting or maintaining ESA treatment

[C12] WHY (guideline rationale): [NICE NG203 rationale, p.63] Therefore, before offering phosphate binders it is important to provide dietary advice and ensure people are on the dialysis regime that works best for them. The committee made a recommendation for research to address the lack of evidence in adults not on dialysis. Full details of the evidence and the committee's discussion are in evidence review L: use of phosphate binders.

[C13] OTHER RETRIEVED GUIDELINE TEXT (not checked against this patient; use only as background): [NICE NG203 1.9.21, p.54] Offer iron therapy to adults, children and young people with anaemia of CKD who are iron deficient and who are not receiving ESA therapy, before discussing ESA therapy. (In August 2021, this was an off-label use of intravenous iron products for some ages of children and young people. See NICE's information on prescribing medicines). • Discuss the risks and benefits of treatment options. Take into

[C14] OTHER RETRIEVED GUIDELINE TEXT (not checked against this patient; use only as background): [NICE NG203 1.9.24, p.55] Offer oral iron therapy to adults and young people who are receiving ESA therapy only if: • intravenous iron therapy is contraindicated or • the person chooses not to have intravenous iron therapy after discussing the relative efficacy and side effects of oral and intravenous iron therapy.

REFERENCE:
Offer intravenous iron (oral iron only if IV iron is contraindicated or the person declines it after discussion). Because she is not on haemodialysis, consider high-dose, low-frequency IV iron (at most 2 infusions of at least 500 mg each), taking into account preferences, costs and resuscitation facilities.

ANSWER:
Based on the NICE NG203 guidelines, for an adult with anaemia of CKD who is receiving ESA therapy and is iron deficient, IV iron therapy should be offered. [NICE NG203 1.9.20] If IV iron is contraindicated or the patient declines IV iron after discussion, oral iron therapy can be considered. [NICE NG203 1.9.24]

---

### R098
QUESTION:
Should serum calcium, phosphate and parathyroid hormone be measured in an adult with CKD?
Clarifying question: What is the patient's current eGFR (in mL/min/1.73m²), does the patient have vitamin D deficiency, and does the patient have hyperphosphataemia (raised serum phosphate)?
Clinician's answer: The patient's eGFR is 30 or above.

CONTEXT (19 items):
[C1] APPLIES TO THIS CASE: [NICE NG203 1.12.1] grade [2008], p.65: avoid / do not use: bone-mineral tests (calcium, phosphate, PTH, vitamin D) (do not routinely measure calcium, phosphate, parathyroid hormone and vitamin D levels)
met: age_group = adult ✓; eGFR ≥ 30.0 mL/min/1.73m² ✓; ckd_g_category in ['G1', 'G2', 'G3a', 'G3b'] ✓
text: Do not routinely measure calcium, phosphate, parathyroid hormone and vitamin D levels in adults with a GFR of 30 ml/min/1.73 m² or more (GFR category G1, G2 or G3).

[C2] APPLIES TO THIS CASE: [NICE NG203 1.12.4] grade [2014], p.66: avoid / do not use: vitamin D supplements (do not routinely offer vitamin D supplementation to manage or prevent CKD-mineral and bone disorders)
met: applies to everyone with CKD
text: Do not routinely offer vitamin D supplementation to manage or prevent CKD–mineral and bone disorders.

[C3] APPLIES TO THIS CASE: [NICE NG203 1.11.7] grade [2021], p.59: advise on: a phosphate binder (take into account person's preferences on phosphate binders)
met: applies to everyone with CKD
text: Take into account the person's preferences on phosphate binders.

[C4] APPLIES TO THIS CASE: [NICE NG203 1.11.18] grade [2021], p.62: monitor: bone-mineral tests (calcium, phosphate, PTH, vitamin D) (assess serum phosphate control at every routine clinical review taking into account diet, adherence, vitamin D, PTH, ALP, serum calcium, medications, or dialysis)
met: applies to everyone with CKD
text: At every routine clinical review, assess the person's serum phosphate control, taking into account: • diet • whether they are taking the phosphate binders as prescribed • other relevant factors, such as vitamin D levels, serum parathyroid hormone levels, alkaline phosphatase, serum calcium, medications that might affect serum phosphate, or dialysis.

[C5] DOES NOT APPLY TO THIS PATIENT (a stated fact rules it out): [NICE NG203 1.12.2] p.65: test with: bone-mineral tests (calcium, phosphate, PTH, vitamin D) (Measure serum calcium, phosphate and parathyroid hormone concentrations; determine subsequent frequency by measured values and clinical circumstances)
does not apply because: requires eGFR < 30.0 mL/min/1.73m², but the patient has eGFR ≥ 30 mL/min/1.73m²; requires ckd_g_category in ['G4', 'G5'], but the patient has eGFR ≥ 30 mL/min/1.73m²
text: Measure serum calcium, phosphate and parathyroid hormone concentrations in adults with a GFR of less than 30 ml/min/1.73 m² (GFR category G4 or G5). Determine the subsequent frequency of testing by the measured values and the clinical circumstances. If doubt exists, seek specialist opinion.

[C6] DOES NOT APPLY TO THIS PATIENT (a stated fact rules it out): [NICE NG203 1.11.15] p.61: start / offer: a phosphate binder (Only consider lanthanum carbonate if other phosphate binders cannot be used)
does not apply because: requires ckd_g_category in ['G4', 'G5'], but the patient has eGFR ≥ 30 mL/min/1.73m²
text: Only consider lanthanum carbonate for adults with CKD stage 4 or 5 if other phosphate binders cannot be used. In August 2021, this was an off-label use of lanthanum carbonate phosphate binders in people not on dialysis and with serum phosphate levels less than 1.78 mmol/l. See NICE's information on prescribing medicines.

[C7] DOES NOT APPLY TO THIS PATIENT (a stated fact rules it out): [NICE NG203 1.12.6] p.66: start / offer: vitamin D supplements (alfacalcidol or calcitriol)
does not apply because: requires eGFR < 30.0 mL/min/1.73m², but the patient has eGFR ≥ 30 mL/min/1.73m²; requires ckd_g_category in ['G4', 'G5'], but the patient has eGFR ≥ 30 mL/min/1.73m²
text: If vitamin D deficiency has been corrected and symptoms of CKD–mineral and bone disorders persist, offer alfacalcidol (1-alpha-hydroxycholecalciferol) or calcitriol (1-25-dihydroxycholecalciferol) to people with a GFR of less than 30 ml/ min/1.73 m² (GFR category G4 or G5).

[C8] DOES NOT APPLY TO THIS PATIENT (a stated fact rules it out): [NICE NG203 1.11.16] p.61: start / offer: a phosphate binder (Consider combining a calcium-based phosphate binder with a non-calcium-based phosphate binder)
does not apply because: requires ckd_g_category in ['G4', 'G5'], but the patient has eGFR ≥ 30 mL/min/1.73m²; requires hyperphosphataemia = True, but the patient has hyperphosphataemia = no
text: If adults with CKD stage 4 or 5 remain hyperphosphataemic after taking the maximum dose recommended in the BNF (or the maximum dose they can tolerate if that is lower), of a calcium-based phosphate binder: • check they are taking it as prescribed • consider combining a calcium-based phosphate binder with a non-calciumbased phosphate binder.

[C9] DOES NOT APPLY TO THIS PATIENT (a stated fact rules it out): [NICE NG203 1.11.12] p.60: start / offer: a phosphate binder (Calcium acetate to control serum phosphate levels)
does not apply because: requires ckd_g_category in ['G4', 'G5'], but the patient has eGFR ≥ 30 mL/min/1.73m²; requires hyperphosphataemia = True, but the patient has hyperphosphataemia = no
text: Offer adults with CKD stage 4 or 5 and hyperphosphataemia calcium acetate to control serum phosphate levels.

[C10] DOES NOT APPLY TO THIS PATIENT (a stated fact rules it out): [NICE NG203 1.12.5] p.66: start / offer: vitamin D supplements (colecalciferol or ergocalciferol)
does not apply because: requires vitamin_d_deficiency = True, but the patient has vitamin_d_deficiency = no
text: Offer colecalciferol or ergocalciferol to treat vitamin D deficiency in people with CKD and vitamin D deficiency.

[C11] APPLIES ONLY IF (a condition that cannot be checked from the facts): [NICE NG203 1.11.8] grade [2021], p.60: start / offer: a phosphate binder (Consider switching to the next recommended phosphate binder if having problems taking the first one)
met: applies to everyone with CKD
text: If the person has problems taking the first phosphate binder offered, consider switching to the next recommended one (see recommendations 1.11.9 to 1.11.15).
only if: problems taking the first phosphate binder offered

[C12] APPLIES ONLY IF (a condition that cannot be checked from the facts): [NICE NG203 1.11.10] grade [2021], p.60: reduce the dose of: a phosphate binder (Consider reducing dose of calcium-based phosphate binder and adding sevelamer carbonate, or switching to sevelamer carbonate alone)
met: applies to everyone with CKD
text: If serum calcium increases towards, or above, the age-adjusted upper normal limit: • investigate possible causes other than the phosphate binder • consider reducing the dose of the calcium-based phosphate binder and adding sevelamer carbonate or switching to sevelamer carbonate alone.
only if: serum calcium increasing towards or above age-adjusted upper normal limit; on calcium-based phosphate binder

[C13] APPLIES ONLY IF (a condition that cannot be checked from the facts): [NICE NG203 1.11.14] grade [2021], p.61: start / offer: a phosphate binder (Consider calcium carbonate if calcium acetate and sevelamer carbonate cannot be used and a calcium-based binder is needed)
met: applies to everyone with CKD
text: If calcium acetate and sevelamer carbonate cannot be used, consider: • sucroferric oxyhydroxide, for adults on dialysis if a calcium-based phosphate binder is not needed or • calcium carbonate, if a calcium-based phosphate binder is needed. In August 2021, this was an off-label use of these phosphate binders in people not on dialysis. See NICE's information on prescribing medicines.
only if: calcium acetate and sevelamer carbonate cannot be used; calcium-based phosphate binder needed

[C14] APPLIES ONLY IF (a condition that cannot be checked from the facts): [NICE NG203 1.12.7] grade [2014], p.66: monitor: bone-mineral tests (calcium, phosphate, PTH, vitamin D) (serum calcium and phosphate concentrations)
met: age_group = adult ✓
text: Monitor serum calcium and phosphate concentrations in people receiving alfacalcidol or calcitriol supplements.
only if: receiving alfacalcidol or calcitriol supplements

[C15] APPLIES ONLY IF (a condition that cannot be checked from the facts): [NICE NG203 1.11.13] grade [2021], p.61: start / offer: a phosphate binder (Sevelamer carbonate if calcium acetate is not indicated (e.g. hypercalcaemia or low PTH) or not tolerated)
met: applies to everyone with CKD
text: Offer sevelamer carbonate if calcium acetate is not indicated (for example, because of hypercalcaemia or low serum parathyroid hormone levels) or not tolerated.
only if: calcium acetate not indicated or not tolerated

[C16] WHY (guideline rationale): [NICE NG203 rationale, p.63] There was a significant amount of evidence (of varying quality) for adults with stage 5 CKD who are having dialysis. However, evidence was limited for adults not on dialysis, and for children and young people. The committee agreed to extrapolate from the evidence for adults with stage 5 CKD on dialysis, so they could make recommendations for the other groups. People's preferences need to be taken into account when offering phosphate binders, because this could have an impact on adherence. The differences in phosphate binder formulations (for example, chewable and non-chewable) and the effect this has on how they are taken (before, with or after food) mean that people will often prefer one ph

[C17] WHY (guideline rationale): [NICE NG203 rationale, p.63] For children and young people with high serum calcium, they agreed to recommend sevelamer carbonate instead of sevelamer hydrochloride. This is because sevelamer carbonate offers a better balance of benefits and costs. The committee highlighted that in growing children and young people, calcium is often maintained close to, but not above the upper limit of the age-related reference range. Calcium is essential for bone development in children. Which phosphate binders to use for adults The committee reviewed the evidence for phosphate binders both in adults on dialysis and adults not having dialysis. Although the evidence for those not on dialysis was limited, it did reflect the evidence for a

[C18] OTHER RETRIEVED GUIDELINE TEXT (not checked against this patient; use only as background): [NICE NG203 1.12.2, p.65] Measure serum calcium, phosphate and parathyroid hormone concentrations in adults with a GFR of less than 30 ml/min/1.73 m² (GFR category G4 or G5). Determine the subsequent frequency of testing by the measured values and the clinical circumstances. If doubt exists, seek specialist opinion.

[C19] OTHER RETRIEVED GUIDELINE TEXT (not checked against this patient; use only as background): [NICE NG203 1.11.10, p.60] If serum calcium increases towards, or above, the age-adjusted upper normal limit: • investigate possible causes other than the phosphate binder • consider reducing the dose of the calcium-based phosphate binder and adding sevelamer carbonate or switching to sevelamer carbonate alone.

REFERENCE:
Do not routinely measure calcium, phosphate, PTH or vitamin D (NICE 1.12.1).

ANSWER:
[NICE NG203 2021 1.12.1] does not recommend routinely measuring serum calcium, phosphate, and parathyroid hormone levels in adults with an eGFR of 30 mL/min/1.73m² or more. [NICE NG203 2021 1.12.7] recommends monitoring serum calcium and phosphate concentrations in people receiving alfacalcidol or calcitriol supplements, but the patient is not on these supplements. Therefore, there is no need to measure these levels in this patient.

---

### R099
QUESTION:
A 10-year-old with CKD has hypertension. What blood pressure target should be used?
Clarifying question: Is the patient managed under UK (NICE/UKKA), US (ADA), or international (KDIGO) practice? Is the patient frail? Does the patient have very limited life expectancy?
Clinician's answer: The patient has an ACR of >= 70 mg/mmol.
Clarifying question: Does the patient have symptomatic hypotension?
Clinician's answer: As I said: The patient has an ACR of >= 70 mg/mmol. Nothing else is known.

CONTEXT (22 items):
[C1] APPLIES TO THIS CASE: [KDIGO 2024 PP3.4.2] grade n/a, p.43: monitor: the blood pressure target (once a year with ABPM and every 3-6 months with standardized auscultatory office BP)
met: age_group = child ✓
text: Monitor BP once a year with ABPM and every 3–6 months with standardized auscultatory office BP in children with CKD.

[C2] APPLIES TO THIS CASE: [ADA 2025 11.3] grade A, p.1: aim for: the blood pressure target (<130/80 mmHg; reduce BP variability)
met: applies to everyone with CKD
text: Optimize blood pressure management (aim for <130/80 mmHg [Fig. 10.2]) and reduce blood pressure variability to reduce the risk or slow the progression of CKD and reduce cardiovascular risk.

[C3] APPLIES TO THIS CASE: [KDIGO 2024 R3.4.2] grade 2C, p.43: aim for: the blood pressure target (24-hour MAP by ABPM <=50th percentile for age, sex, and height)
met: age_group = child ✓
text: We suggest that in children with CKD, 24-hour mean arterial pressure (MAP) by ambulatory blood pressure monitoring (ABPM) should be lowered to £50th percentile for age, sex, and height (2C).

[C4] APPLIES TO THIS CASE: [NICE NG203 1.6.3] grade [2021], p.30: aim for: the blood pressure target (clinic systolic BP below the 50th percentile for height (source text says 'mg/mol', read as mg/mmol))
met: age_group = child ✓; uACR ≥ 70.0 mg/mmol ✓
text: In children and young people with CKD and an ACR of 70 mg/mol or more, aim for a clinic systolic blood pressure below the 50th percentile for height.

[C5] DOES NOT APPLY TO THIS PATIENT (a stated fact rules it out): [NICE NG203 1.6.2] p.30: aim for: the blood pressure target (clinic SBP < 130 (120-129), DBP < 80 mmHg)
does not apply because: requires age_group = adult, but the patient has age not stated
text: In adults with CKD and an ACR of 70 mg/mmol or more, aim for a clinic systolic blood pressure below 130 mmHg (target range 120 to 129 mmHg) and a clinic diastolic blood pressure below 80 mmHg.

[C6] DOES NOT APPLY TO THIS PATIENT (a stated fact rules it out): [KDIGO 2024 R3.4.1] p.43: aim for: the blood pressure target (SBP < 120 mmHg when tolerated, standardized office measurement)
does not apply because: requires age_group = adult, but the patient has age not stated
text: We suggest that adults with high BP and CKD be treated with a target systolic blood pressure (SBP) of <120 mm Hg, when tolerated, using standardized office BP measurement (2B).

[C7] DOES NOT APPLY TO THIS PATIENT (a stated fact rules it out): [NICE NG203 1.6.1] p.30: aim for: the blood pressure target (clinic SBP < 140 (120-139), DBP < 90 mmHg)
does not apply because: requires age_group = adult, but the patient has age not stated; requires uACR < 70.0 mg/mmol, but the patient has uACR = 70 mg/mmol
text: In adults with CKD and an ACR under 70 mg/mmol, aim for a clinic systolic blood pressure below 140 mmHg (target range 120 to 139 mmHg) and a clinic diastolic blood pressure below 90 mmHg.

[C8] APPLIES ONLY IF (a condition that cannot be checked from the facts): [KDIGO 2024 PP3.4.3] grade n/a, p.43: aim for: the blood pressure target (manual auscultatory office SBP of 50th-75th percentile for age, sex, and height when ABPM is not available)
met: age_group = child ✓; symptomatic_hypotension = False ✓
text: In children with CKD, when ABPM is not available, it is reasonable to target manual auscultatory office SBP, obtained in a protocol-driven standardized setting, of 50th–75th percentile for age, sex, and height unless achieving this target is limited by signs or symptoms of hypotension.
only if: ABPM not available

[C9] DISAGREEMENT between guidelines (threshold, applies now): aim for: the blood pressure target (24-hour MAP by ABPM <=50th percentile for age, sex, and height) [KDIGO 2024 R3.4.2] vs aim for: the blood pressure target (<130/80 mmHg; reduce BP variability) [ADA 2025 11.3]

[C10] DISAGREEMENT between guidelines (threshold, applies now): aim for: the blood pressure target (24-hour MAP by ABPM <=50th percentile for age, sex, and height) [KDIGO 2024 R3.4.2] vs aim for: the blood pressure target (clinic systolic BP below the 50th percentile for height (source text says 'mg/mol', read as mg/mmol)) [NICE NG203 1.6.3]

[C11] DISAGREEMENT between guidelines (threshold, applies now): aim for: the blood pressure target (<130/80 mmHg; reduce BP variability) [ADA 2025 11.3] vs aim for: the blood pressure target (clinic systolic BP below the 50th percentile for height (source text says 'mg/mol', read as mg/mmol)) [NICE NG203 1.6.3]

[C12] EXCEPTION (when its conditions hold): aim for: the blood pressure target (<130/80 mmHg; reduce BP variability) [ADA 2025 11.3] overrides aim for: the blood pressure target (consider less intensive BP-lowering therapy) [KDIGO 2024 PP3.4.1]; aim for: the blood pressure target (manual auscultatory office SBP of 50th-75th percentile for age, sex, and height when ABPM is not available) [KDIGO 2024 PP3.4.3]

[C13] EXCEPTION (when its conditions hold): aim for: the blood pressure target (clinic systolic BP below the 50th percentile for height (source text says 'mg/mol', read as mg/mmol)) [NICE NG203 1.6.3] overrides aim for: the blood pressure target (consider less intensive BP-lowering therapy) [KDIGO 2024 PP3.4.1]; aim for: the blood pressure target (manual auscultatory office SBP of 50th-75th percentile for age, sex, and height when ABPM is not available) [KDIGO 2024 PP3.4.3]

[C14] WHY (guideline rationale): [NICE NG203 rationale, p.31] Results from a meta-analysis (including the SPRINT trial) showed no meaningful difference between standard and more intensive blood pressure targets for adults with CKD. The 2014 guideline recommended maintaining systolic blood pressure below 140 mmHg and diastolic blood pressure below 90 mmHg. This is consistent with clinical practice and with the NICE guideline on managing hypertension for people aged under 80. The committee noted that although there is limited evidence on blood pressure targets in people with CKD and proteinuria, it is important to maintain a systolic blood pressure below 130 mmHg and a diastolic pressure below 80 mmHg. The committee agreed that none of the evidence they

[C15] WHY (guideline rationale): [ADA 2025 rationale, p.6] ACE inhibitors and ARBs remain a mainstay of management for people with CKD with albuminuria and for the treatment of hypertension in people with diabetes (with or without CKD in people with diabetes). Indeed, all the trials that evaluated the benefits of SGLT2 inhibition or nonsteroidal MRA effects were done in individuals who were being treated with an ACE inhibitor or ARB, in some trials up to maximum tolerated doses. Hypertension is a strong risk factor for the development and progression of CKD (66). Antihypertensive therapy reduces the risk of albuminuria (67–70), and among people with type 1 or 2 diabetes with established CKD (eGFR mg/g creatinine), ACE inhibitor or ARB therapy reduce

[C16] WHY (guideline rationale): [KDIGO 2024 rationale, p.97] These statements with respect to children are generally worded to maintain consistency with the KDIGO 2021 Clinical Practice Guideline for the Management of Blood Pressure in Chronic Kidney Disease,21 where the full rationale and evidence behind the statements are available. However, the suggestion to target auscultatory office SBP at the 50th– 75th percentile when ABPM is not available departs from the BP guideline (the previous guideline suggested a target <90th percentile). Although office BP may be higher than BP measured by ABPM, this is not universally the case. Given the evidence that intensive BP control may slow CKD progression together with the very low risk of adverse effects of i

[C17] WHY (guideline rationale): [KDIGO 2024 rationale, p.97] The Work Group concurs with the KDIGO 2021 Clinical Practice Guideline for the Management of Blood Pressure in Chronic Kidney Disease, which encourages individualized BP targets and use of agents according to age, coexistent CVD, and other comorbidities; risk of progression of CKD; and tolerance to treatments.21 We highlight the following guidance:

[C18] OTHER RETRIEVED GUIDELINE TEXT (not checked against this patient; use only as background): [NICE NG203 1.6.2, p.30] In adults with CKD and an ACR of 70 mg/mmol or more, aim for a clinic systolic blood pressure below 130 mmHg (target range 120 to 129 mmHg) and a clinic diastolic blood pressure below 80 mmHg.

[C19] OTHER RETRIEVED GUIDELINE TEXT (not checked against this patient; use only as background): [NICE NG203 1.6.1, p.30] In adults with CKD and an ACR under 70 mg/mmol, aim for a clinic systolic blood pressure below 140 mmHg (target range 120 to 139 mmHg) and a clinic diastolic blood pressure below 90 mmHg.

[C20] OUTCOME FOR EACH POSSIBLE ANSWER (the clinician could not say): - If jurisdiction = UK: aim for: the blood pressure target (clinic systolic BP below the 50th percentile for height (source text says 'mg/mol', read as mg/mmol)) [NICE NG203 1.6.3]

[C21] OUTCOME FOR EACH POSSIBLE ANSWER (the clinician could not say): - If jurisdiction = US: aim for: the blood pressure target (<130/80 mmHg; reduce BP variability) [ADA 2025 11.3]

[C22] OUTCOME FOR EACH POSSIBLE ANSWER (the clinician could not say): - If jurisdiction = international: aim for: the blood pressure target (24-hour MAP by ABPM <=50th percentile for age, sex, and height) [KDIGO 2024 R3.4.2]; monitor: the blood pressure target (once a year with ABPM and every 3-6 months with standardized auscultatory office BP) [KDIGO 2024 PP3.4.2]

REFERENCE:
Aim for clinic systolic BP below the 50th percentile for height (NICE 1.6.3).

ANSWER:
Given the patient's age and ACR of >= 70 mg/mmol, the NICE guideline [NG203 1.6.3] recommends aiming for a clinic systolic blood pressure below the 50th percentile for height. The ADA guideline [2025 11.3] suggests a target of <130/80 mmHg, but this applies to everyone with CKD, not specifically to children. The KDIGO guideline [2024 R3.4.2] recommends a 24-hour MAP by ABPM <=50th percentile for age, sex, and height, but this is only applicable if ABPM is available. Since the patient's age and ACR are known, the NICE guideline is the most specific recommendation for this patient.

---

### R100
QUESTION:
A 12-year-old with CKD and no diabetes. Should an ACE inhibitor or ARB be started, and does the child need specialist referral?

CONTEXT (6 items):
[C1] NICE NG203 1.6.5 | 1.6 Pharmacotherapy
For children and young people with CKD and diabetes (type 1 or type 2), offer an ARB or an ACE inhibitor (titrated to the highest licensed dose that they can tolerate) if ACR is 3 mg/mmol or more.

[C2] ADA 2024 11.4c | Treatment
An ACE inhibitor or an ARB is not recommended for the primary prevention of CKD in people with diabetes who have normal blood pressure, normal UACR (<30 mg/g creatinine), and normal eGFR.

[C3] ADA 2025 11.4c | Treatment
An ACE inhibitor or an ARB is not recommended for the primary prevention of CKD in people with diabetes who have normal blood pressure, normal UACR (<30 mg/g creatinine), and normal eGFR.

[C4] NICE NG203 1.6.6 | 1.6 Pharmacotherapy
For children and young people with CKD but without diabetes: • offer an ARB or an ACE inhibitor (titrated to the highest licensed dose that they can tolerate) if ACR is 70 mg/mol or more • monitor in line with recommendations 1.3.1 and 1.3.2 if ACR is above 30 mg/ mmol but below 70 mg/mmol; consider discussing with a nephrologist if eGFR declines or ACR increases.

[C5] ADA 2025 | Interventions > Blood pressure, ACE inhibitors and ARBs
ACE inhibitors and ARBs remain a mainstay of management for people with CKD with albuminuria and for the treatment of hypertension in people with diabetes (with or without CKD in people with diabetes). Indeed, all the trials that evaluated the benefits of SGLT2 inhibition or nonsteroidal MRA effects were done in individuals who were being treated with an ACE inhibitor or ARB, in some trials up to maximum tolerated doses. Hypertension is a strong risk factor for the development and progression of CKD (66). Antihypertensive therapy reduces the risk of albuminuria (67–70), and among people with type 1 or 2 diabetes with established CKD (eGFR mg/g creatinine), ACE inhibitor or ARB therapy reduces the risk of progression to ESKD (71–80). Moreover, anti-hypertensive therapy reduces the risk of cardiovascular events (67). A blood pressure level <130/80 mmHg is recommended to reduce CVD mortality and slow CKD progression among all people with diabetes. Lower blood pressure goals (e.g., <130/80 mmHg) should be considered based on individual anticipated benefits and risks. People with CKD are at increased risk of CKD progression (particularly those with albuminuria) and CVD; therefore, lower blood pressure goals may be suitable in some cases, especially in in-dividuals with severely elevated albuminuria (≥300 mg/g creatinine).

[C6] NICE NG203 | 1.6 Pharmacotherapy > Why the committee made the 2021 recommendations
The interventions recommended are intended to improve a range of outcomes, including rates of progression to end-stage renal disease. There was evidence for adults, but not for children and young people. Paediatric experts on the committee agreed that the evidence for adults was also applicable to children and young people. Therefore, the committee did not make separate recommendations for different age groups. The evidence for adults covered people with proteinuria or albuminuria, and included people with diabetes. This allowed the committee to make separate recommendations for people with and without diabetes. In the committee's experience, many people with diabetes and CKD are frail, or are taking a lot of medicines, so they made a recommendation to address this. The evidence showed that, compared with placebo, ACE inhibitors reduced the risk of end-stage renal disease in people without diabetes. ARBs did not show the same effect. However, the committee did not believe the evidence was sufficiently robust to show that ACE inhibitors were better than ARBs. In addition, for people with type 2 diabetes, ARBs did reduce the risk of end-stage renal disease and heart failure. Based on the limitations of the evidence and the evidence available for people with type 2 diabetes, the committee recommended both ACE inhibitors and ARBs.

REFERENCE:
ACR >= 70 mg/mmol: Offer an ARB or ACE inhibitor titrated to the highest tolerated dose (NICE 1.6.6) and refer for specialist assessment (NICE 1.5.6). | ACR 30–70 mg/mmol: Do not start; monitor and consider discussing with a nephrologist (NICE 1.6.6). Refer for specialist assessment, since ACR is 3 mg/mmol or more (NICE 1.5.6).

ANSWER:
Insufficient evidence is provided to definitively recommend the use of ACE inhibitors or ARBs for a 12-year-old with CKD and no diabetes based on the given passages. The guidelines suggest offering these medications if the ACR is 70 mg/mol or more, but the ACR level for this patient is not specified. Additionally, there is no clear guidance on the need for specialist referral in this scenario.
