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

### R206
QUESTION:
An adult with anaemia of CKD who is receiving ESA therapy and is not on haemodialysis is found to be iron deficient; there is no contraindication to intravenous iron. Per NICE NG203, which iron route and regimen should be offered?

CONTEXT (16 items):
[C1] APPLIES TO THIS CASE: [NICE NG203 1.9.20] grade [2015], p.53: monitor: iron status tests (typically monitor iron status every 3 months (little benefit if full blood count is normal))
met: on_esa = True ✓; dialysis_modality in ['none', 'peritoneal'] ✓
text: Offer iron therapy to adults, children and young people receiving ESA maintenance therapy to keep their: • percentage of hypochromic red blood cells less than 6% (unless serum ferritin is greater than 800 micrograms/litre) • reticulocyte Hb count or equivalent tests above 29 pg (unless serum ferritin is greater than 800 micrograms/litre) • transferrin saturation level above 20% and serum ferritin level above 100 micrograms/litre (unless serum ferritin is greater than 800 micrograms/ litre). The

[C2] WOULD APPLY DEPENDING ON UNKNOWN FACTS: [NICE NG203 1.9.23] grade [2015], p.55: start / offer: iron therapy (offer intravenous iron therapy; discuss risks, benefits and choice)
met: iron_deficiency = True ✓; on_esa = True ✓; age_group = adult ✓
text: Offer iron therapy to adults, children and young people with anaemia of CKD who are iron deficient and who are receiving ESA therapy. (In August 2021, this was an off-label use of intravenous iron products for some ages of children and young people. See NICE's information on prescribing medicines). • Discuss the risks and benefits of treatment options. Take into account the person's choice. • For adults and young people, offer intravenous iron therapy. • For children who are having haemodialysis
applies only if: anaemia = True (not known for this patient)

[C3] WOULD APPLY DEPENDING ON UNKNOWN FACTS: [NICE NG203 1.9.17] grade [2015], p.50: start / offer: iron therapy (offer iron (most adults need 500-1,000 mg) to achieve hypochromic RBC <6%, reticulocyte Hb >29 pg, or TSAT >20% and ferritin >100 micrograms/litre; IV iron requires resuscitation facilities)
met: on_esa = True ✓
text: Offer iron therapy to adults, children and young people with anaemia of CKD who are receiving ESAs to achieve: • percentage of hypochromic red blood cells less than 6% (unless ferritin is greater than 800 micrograms/litre) • reticulocyte Hb count or equivalent tests above 29 pg (unless serum ferritin is greater than 800 micrograms/litre). If these tests are not available or the person has thalassaemia or thalassaemia trait, iron therapy should maintain transferrin saturation greater than 20% and
applies only if: anaemia = True AND serum_ferritin ≤ 800.0 micrograms/L (not known for this patient)

[C4] DOES NOT APPLY TO THIS PATIENT (a stated fact rules it out): [NICE NG203 1.9.18] p.51: start / offer: iron therapy (offer high-dose IV iron regimen for in-centre haemodialysis (maximum BNFc regimen for children/young people))
does not apply because: requires dialysis_modality = haemodialysis, but the patient has dialysis_modality = none
text: Offer a high-dose intravenous iron regimen to adults, children and young people with stage 5 CKD on in-centre (hospital or satellite unit) haemodialysis, if they have iron deficiency (see recommendation 1.7.3). See table 3 for an example of a high-dose intravenous iron regimen for adults or use a bioequivalent dose of iron. For children and young people, use the maximum dosing regimen in the Briti

[C5] DOES NOT APPLY TO THIS PATIENT (a stated fact rules it out): [NICE NG203 1.9.21] p.54: start / offer: iron therapy (offer IV iron therapy; offer oral iron only if IV iron is contraindicated or declined after discussion)
does not apply because: requires on_esa = False, but the patient has on_esa = yes; requires dialysis_modality = haemodialysis, but the patient has dialysis_modality = none
text: Offer iron therapy to adults, children and young people with anaemia of CKD who are iron deficient and who are not receiving ESA therapy, before discussing ESA therapy. (In August 2021, this was an off-label use of intravenous iron products for some ages of children and young people. See NICE's information on prescribing medicines). • Discuss the risks and benefits of treatment options. Take into

[C6] DOES NOT APPLY TO THIS PATIENT (a stated fact rules it out): [NICE NG203 1.9.18] p.51: temporarily withhold: iron therapy (withhold IV iron dose in children and young people when serum ferritin >800 micrograms/litre)
does not apply because: requires dialysis_modality = haemodialysis, but the patient has dialysis_modality = none
text: Offer a high-dose intravenous iron regimen to adults, children and young people with stage 5 CKD on in-centre (hospital or satellite unit) haemodialysis, if they have iron deficiency (see recommendation 1.7.3). See table 3 for an example of a high-dose intravenous iron regimen for adults or use a bioequivalent dose of iron. For children and young people, use the maximum dosing regimen in the Briti

[C7] APPLIES ONLY IF (a condition that cannot be checked from the facts): [NICE NG203 1.9.25] grade [2015], p.55: start / offer: iron therapy (consider high-dose low-frequency IV iron (max 2 infusions, min 500 mg each for adults) for iron repletion, considering preferences, costs and resuscitation facilities)
met: age_group = adult ✓; dialysis_modality ≠ haemodialysis ✓
text: When offering intravenous iron therapy to people not having haemodialysis, consider high-dose low-frequency intravenous iron as the treatment of choice for adults and young people when trying to achieve iron repletion. Take into account all of the following: • preferences of the person with anaemia of CKD or, if appropriate, their family or carers • nursing and administration costs • cost of local medicine supply • provision of resuscitation facilities. High-dose and low-frequency iron is a maxi
only if: offering intravenous iron therapy for iron repletion

[C8] APPLIES ONLY IF (a condition that cannot be checked from the facts): [NICE NG203 1.9.24] grade [2015], p.55: start / offer: iron therapy (offer oral iron therapy only if IV iron is contraindicated or person chooses not to have IV iron after discussion)
met: age_group = adult ✓; on_esa = True ✓
text: Offer oral iron therapy to adults and young people who are receiving ESA therapy only if: • intravenous iron therapy is contraindicated or • the person chooses not to have intravenous iron therapy after discussing the relative efficacy and side effects of oral and intravenous iron therapy.
only if: IV iron contraindicated or patient declines IV iron

[C9] APPLIES ONLY IF (a condition that cannot be checked from the facts): [NICE NG203 1.9.22] grade [2015], p.54: advise on: iron therapy (discuss results of iron therapy with the person or family/carers)
met: applies to everyone with CKD
text: Discuss the results of the iron therapy with the person or, if appropriate, with their family or carers and offer ESA therapy if needed (see recommendation 1.9.1).
only if: completed iron therapy

[C10] APPLIES ONLY IF (a condition that cannot be checked from the facts): [NICE NG203 1.9.14] grade [2006, amended 2011], p.50: start / offer: iron therapy (optimise iron status before or at the same time as starting ESAs and during maintenance ESA treatment)
met: applies to everyone with CKD
text: Optimise iron status before or at the same time as starting ESAs and during maintenance treatment with ESAs.
only if: starting or maintaining ESA treatment

[C11] CAVEATS: reduce the dose of: iron therapy (review iron dose at ferritin 500 µg/L; ferritin should not exceed 800 µg/L) if serum_ferritin ≥ 500.0 micrograms/L — NICE NG203 1.8.2 ([2006]), p.42

[C12] WHY (guideline rationale): [NICE NG203 rationale, p.52] The alert states that 'intravenous iron products should only be administered when staff trained to evaluate and manage anaphylactic or anaphylactoid reactions – as well as resuscitation facilities – are immediately available.' The committee agreed that intravenous iron should not be administered at home but recognised that this has a significant impact on people on home dialysis. Most of the evidence was from studies with participants on haemodialysis. The committee agreed that more research would help to inform future guidance on intravenous iron for people with stage 5 CKD who are on peritoneal dialysis. Full details of the evidence and the committee's discussion are in evidence review K:

[C13] WHY (guideline rationale): [NICE NG203 rationale, p.63] Therefore, before offering phosphate binders it is important to provide dietary advice and ensure people are on the dialysis regime that works best for them. The committee made a recommendation for research to address the lack of evidence in adults not on dialysis. Full details of the evidence and the committee's discussion are in evidence review L: use of phosphate binders.

[C14] WHY (guideline rationale): [NICE NG203 rationale, p.63] There was a significant amount of evidence (of varying quality) for adults with stage 5 CKD who are having dialysis. However, evidence was limited for adults not on dialysis, and for children and young people. The committee agreed to extrapolate from the evidence for adults with stage 5 CKD on dialysis, so they could make recommendations for the other groups. People's preferences need to be taken into account when offering phosphate binders, because this could have an impact on adherence. The differences in phosphate binder formulations (for example, chewable and non-chewable) and the effect this has on how they are taken (before, with or after food) mean that people will often prefer one ph

[C15] OTHER RETRIEVED GUIDELINE TEXT (not checked against this patient; use only as background): [NICE NG203 1.9.21, p.54] Offer iron therapy to adults, children and young people with anaemia of CKD who are iron deficient and who are not receiving ESA therapy, before discussing ESA therapy. (In August 2021, this was an off-label use of intravenous iron products for some ages of children and young people. See NICE's information on prescribing medicines). • Discuss the risks and benefits of treatment options. Take into

[C16] OTHER RETRIEVED GUIDELINE TEXT (not checked against this patient; use only as background): [NICE NG203 1.9.24, p.55] Offer oral iron therapy to adults and young people who are receiving ESA therapy only if: • intravenous iron therapy is contraindicated or • the person chooses not to have intravenous iron therapy after discussing the relative efficacy and side effects of oral and intravenous iron therapy.

REFERENCE:
Offer intravenous iron (oral iron only if IV iron is contraindicated or the person declines it after discussion). Because she is not on haemodialysis, consider high-dose, low-frequency IV iron (at most 2 infusions of at least 500 mg each), taking into account preferences, costs and resuscitation facilities.

ANSWER:
[NICE NG203 1.9.23] recommends offering intravenous iron therapy for adults with anaemia of CKD who are iron deficient and receiving ESA therapy. [NICE NG203 1.9.24] states that oral iron therapy should be offered only if IV iron is contraindicated or the patient declines IV iron after discussion. Since the patient does not have any contraindications to IV iron and is not on haemodialysis, [NICE NG203 1.9.23] applies, and intravenous iron therapy should be offered. If the patient has any contraindications to IV iron or declines it, [NICE NG203 1.9.24] would apply, and oral iron therapy should be considered instead.

---

### R207
QUESTION:
An adult with CKD stage 4 has hyperphosphataemia despite dietary measures. Which phosphate binder should be offered first?

CONTEXT (13 items):
[C1] APPLIES TO THIS CASE: [NICE NG203 1.11.7] grade [2021], p.59: advise on: a phosphate binder (take into account person's preferences on phosphate binders)
met: applies to everyone with CKD
text: Take into account the person's preferences on phosphate binders.

[C2] APPLIES TO THIS CASE: [NICE NG203 1.11.12] grade [2021], p.60: start / offer: a phosphate binder (Calcium acetate to control serum phosphate levels)
met: age_group = adult ✓; ckd_g_category in ['G4', 'G5'] ✓; hyperphosphataemia = True ✓
text: Offer adults with CKD stage 4 or 5 and hyperphosphataemia calcium acetate to control serum phosphate levels.

[C3] DOES NOT APPLY TO THIS PATIENT (a stated fact rules it out): [NICE NG203 1.11.9] p.60: start / offer: a phosphate binder (Calcium-based phosphate binder to control serum phosphate levels)
does not apply because: requires age_group = child, but the patient has age not stated
text: Offer children and young people with CKD stage 4 or 5 and hyperphosphataemia a calcium-based phosphate binder to control serum phosphate levels.

[C4] DOES NOT APPLY TO THIS PATIENT (a stated fact rules it out): [NICE NG203 1.11.11] p.60: aim for: a phosphate binder (Titrate dosage to achieve best possible control of serum phosphate while keeping serum calcium below upper normal limit)
does not apply because: requires age_group = child, but the patient has age not stated
text: For all children and young people who are taking more than 1 phosphate binder, titrate the dosage to achieve the best possible control of serum phosphate while keeping serum calcium levels below the upper normal limit.

[C5] APPLIES ONLY IF (a condition that cannot be checked from the facts): [NICE NG203 1.11.8] grade [2021], p.60: start / offer: a phosphate binder (Consider switching to the next recommended phosphate binder if having problems taking the first one)
met: applies to everyone with CKD
text: If the person has problems taking the first phosphate binder offered, consider switching to the next recommended one (see recommendations 1.11.9 to 1.11.15).
only if: problems taking the first phosphate binder offered

[C6] APPLIES ONLY IF (a condition that cannot be checked from the facts): [NICE NG203 1.11.15] grade [2021], p.61: start / offer: a phosphate binder (Only consider lanthanum carbonate if other phosphate binders cannot be used)
met: age_group = adult ✓; ckd_g_category in ['G4', 'G5'] ✓
text: Only consider lanthanum carbonate for adults with CKD stage 4 or 5 if other phosphate binders cannot be used. In August 2021, this was an off-label use of lanthanum carbonate phosphate binders in people not on dialysis and with serum phosphate levels less than 1.78 mmol/l. See NICE's information on prescribing medicines.
only if: other phosphate binders cannot be used

[C7] APPLIES ONLY IF (a condition that cannot be checked from the facts): [NICE NG203 1.11.10] grade [2021], p.60: reduce the dose of: a phosphate binder (Consider reducing dose of calcium-based phosphate binder and adding sevelamer carbonate, or switching to sevelamer carbonate alone)
met: applies to everyone with CKD
text: If serum calcium increases towards, or above, the age-adjusted upper normal limit: • investigate possible causes other than the phosphate binder • consider reducing the dose of the calcium-based phosphate binder and adding sevelamer carbonate or switching to sevelamer carbonate alone.
only if: serum calcium increasing towards or above age-adjusted upper normal limit; on calcium-based phosphate binder

[C8] APPLIES ONLY IF (a condition that cannot be checked from the facts): [NICE NG203 1.11.14] grade [2021], p.61: start / offer: a phosphate binder (Consider calcium carbonate if calcium acetate and sevelamer carbonate cannot be used and a calcium-based binder is needed)
met: applies to everyone with CKD
text: If calcium acetate and sevelamer carbonate cannot be used, consider: • sucroferric oxyhydroxide, for adults on dialysis if a calcium-based phosphate binder is not needed or • calcium carbonate, if a calcium-based phosphate binder is needed. In August 2021, this was an off-label use of these phosphate binders in people not on dialysis. See NICE's information on prescribing medicines.
only if: calcium acetate and sevelamer carbonate cannot be used; calcium-based phosphate binder needed

[C9] APPLIES ONLY IF (a condition that cannot be checked from the facts): [NICE NG203 1.11.16] grade [2021], p.61: start / offer: a phosphate binder (Consider combining a calcium-based phosphate binder with a non-calcium-based phosphate binder)
met: age_group = adult ✓; ckd_g_category in ['G4', 'G5'] ✓; hyperphosphataemia = True ✓
text: If adults with CKD stage 4 or 5 remain hyperphosphataemic after taking the maximum dose recommended in the BNF (or the maximum dose they can tolerate if that is lower), of a calcium-based phosphate binder: • check they are taking it as prescribed • consider combining a calcium-based phosphate binder with a non-calciumbased phosphate binder.
only if: taking maximum BNF or tolerated dose of calcium-based phosphate binder

[C10] WHY (guideline rationale): [NICE NG203 rationale, p.63] Therefore, before offering phosphate binders it is important to provide dietary advice and ensure people are on the dialysis regime that works best for them. The committee made a recommendation for research to address the lack of evidence in adults not on dialysis. Full details of the evidence and the committee's discussion are in evidence review L: use of phosphate binders.

[C11] WHY (guideline rationale): [NICE NG203 rationale, p.63] There was a significant amount of evidence (of varying quality) for adults with stage 5 CKD who are having dialysis. However, evidence was limited for adults not on dialysis, and for children and young people. The committee agreed to extrapolate from the evidence for adults with stage 5 CKD on dialysis, so they could make recommendations for the other groups. People's preferences need to be taken into account when offering phosphate binders, because this could have an impact on adherence. The differences in phosphate binder formulations (for example, chewable and non-chewable) and the effect this has on how they are taken (before, with or after food) mean that people will often prefer one ph

[C12] OTHER RETRIEVED GUIDELINE TEXT (not checked against this patient; use only as background): [NICE NG203 1.11.5, p.59] Before starting phosphate binders for adults, children and young people with CKD stage 4 or 5, optimise: • diet (see recommendations 1.4.7 to 1.4.9 for adults) • dialysis, for people who are having this.

[C13] OTHER RETRIEVED GUIDELINE TEXT (not checked against this patient; use only as background): [NICE NG203 1.11.16, p.61] If adults with CKD stage 4 or 5 remain hyperphosphataemic after taking the maximum dose recommended in the BNF (or the maximum dose they can tolerate if that is lower), of a calcium-based phosphate binder: • check they are taking it as prescribed • consider combining a calcium-based phosphate binder with a non-calciumbased phosphate binder.

REFERENCE:
Offer sevelamer carbonate instead (NICE 1.11.13).

ANSWER:
[NICE NG203 1.11.12] recommends starting calcium acetate for adults with CKD stage 4 or 5 and hyperphosphataemia. [NICE NG203 1.11.15] suggests considering lanthanum carbonate if other phosphate binders cannot be used, but this does not apply to this patient as the patient's age is not stated. If the patient is already taking a calcium-based phosphate binder and experiencing problems, [NICE NG203 1.11.8] suggests switching to the next recommended phosphate binder. If the patient is on the maximum dose of a calcium-based phosphate binder and still has hyperphosphataemia, [NICE NG203 1.11.16] recommends considering combining a calcium-based phosphate binder with a non-calcium-based phosphate binder.

---

### R208
QUESTION:
An adult with CKD has osteoporosis. Can a bisphosphonate be offered?

CONTEXT (6 items):
[C1] NICE NG203 1.12.3 | 1.12 Other complications in adults
Offer bisphosphonates if indicated for the prevention and treatment of osteoporosis in adults with a GFR of 30 ml/min/1.73 m² or more (GFR category G1, G2 or G3).

[C2] UKKA 2023 | implementation: Fracture risk > Rationale
Whilst there has been report of an increased risk of fractures in one trial where participants were treated with canagliflozin, this has not been confirmed in any other study and may represent the play of chance [4, 47]. People with CKD are at increased risk of bone disease and their clinician should be monitoring them to ensure that interventions are utilised to maintain good bone health irrespective of the prescription of SGLT-2 inhibitors. NICE NG203 CKD guidance is available at https://w ww.nice.org.uk/guidance/ng203.

[C3] UKKA 2023 implementation.fracture_risk.1 | implementation: Fracture risk
In people with CKD treated with SGLT-2 inhibitors, we suggest monitoring of bone parameters including calcium, phosphate and PTH should be performed as appropriate for CKD stage (see NICE NG203)

[C4] NICE NG203 1.12.6 | 1.12 Other complications in adults
If vitamin D deficiency has been corrected and symptoms of CKD–mineral and bone disorders persist, offer alfacalcidol (1-alpha-hydroxycholecalciferol) or calcitriol (1-25-dihydroxycholecalciferol) to people with a GFR of less than 30 ml/ min/1.73 m² (GFR category G4 or G5).

[C5] NICE NG203 1.12.4 | 1.12 Other complications in adults
Do not routinely offer vitamin D supplementation to manage or prevent CKD–mineral and bone disorders.

[C6] NICE NG203 1.12.5 | 1.12 Other complications in adults
Offer colecalciferol or ergocalciferol to treat vitamin D deficiency in people with CKD and vitamin D deficiency.

REFERENCE:
eGFR >= 30: Offer bisphosphonates if indicated for osteoporosis (NICE 1.12.3). | eGFR < 30: NICE NG203's bisphosphonate recommendation covers only GFR 30 or above; it does not recommend them at G4–G5, so seek specialist advice.

ANSWER:
According to the NICE NG203 guideline, bisphosphonates can be offered to adults with chronic kidney disease (CKD) and osteoporosis if their glomerular filtration rate (GFR) is 30 ml/min/1.73 m² or more (GFR categories G1, G2, or G3). The UKKA 2023 guidelines do not specifically address the use of bisphosphonates in CKD patients with osteoporosis, but they emphasize the importance of monitoring bone health in CKD patients, regardless of SGLT-2 inhibitor use.

---

### R209
QUESTION:
A patient with progressive, irreversible CKD has an eGFR of 14. When should pre-emptive kidney transplantation be planned or pursued, according to KDIGO 2024?

CONTEXT (25 items):
[C1] APPLIES TO THIS CASE: [KDIGO 2024 PP3.3.1] grade n/a, p.42: advise on: patient education (adopt healthy and diverse diets with higher consumption of plant-based foods compared to animal-based foods and lower consumption of ultraprocessed foods)
met: applies to everyone with CKD
text: Advise people with CKD to adopt healthy and diverse diets with a higher consumption of plant-based foods compared to animal-based foods and a lower consumption of ultraprocessed foods.

[C2] APPLIES TO THIS CASE: [KDIGO 2024 PP3.3.2] grade n/a, p.42: refer for: patient education (renal dietitians or accredited nutrition providers to educate about dietary adaptations regarding sodium, phosphorus, potassium, and protein intake, tailored to individual needs, severity of CKD, and comorbidities)
met: applies to everyone with CKD
text: Use renal dietitians or accredited nutrition providers to educate people with CKD about dietary adaptations regarding sodium, phosphorus, potassium, and protein intake, tailored to their individual needs, and severity of CKD and other comorbid conditions.

[C3] APPLIES TO THIS CASE: [KDIGO 2024 PP5.3.2] grade n/a, p.52: advise on: patient education (provide education programs involving care partners where indicated)
met: applies to everyone with CKD
text: Education programs that also involve care partners where indicated are important to promote informed, activated people with CKD.

[C4] APPLIES TO THIS CASE: [KDIGO 2024 PP4.3.1.1] grade n/a, p.50: advise on: patient education (educate and inform regarding expected benefits and possible risks of medications to identify and report adverse events)
met: applies to everyone with CKD
text: Educate and inform people with CKD regarding the expected benefits and possible risks of medications so that they can identify and report adverse events that can be managed.

[C5] APPLIES TO THIS CASE: [KDIGO 2024 R1.1.4.1] grade 2D, p.35: test with: a kidney biopsy (when clinically appropriate to evaluate cause and guide treatment decisions)
met: applies to everyone with CKD
text: We suggest performing a kidney biopsy as an acceptable, safe, diagnostic test to evaluate cause and guide treatment decisions when clinically appropriate (2D).

[C6] APPLIES TO THIS CASE: [KDIGO 2024 PP5.5.1] grade n/a, p.53: advise on: patient education (inform about options for KRT and comprehensive conservative care)
met: applies to everyone with CKD
text: Inform people with CKD about the options for KRT and comprehensive conservative care.

[C7] WOULD APPLY DEPENDING ON UNKNOWN FACTS: [KDIGO 2024 PP3.6.7] grade n/a, p.44: continue: an ACE inhibitor or ARB (even when eGFR falls below 30 ml/min per 1.73 m²)
met: eGFR < 30.0 mL/min/1.73m² ✓
text: Continue ACEi or ARB in people with CKD even when the eGFR falls below 30 ml/min per 1.73 m².
applies only if: on_rasi = True (not known for this patient)

[C8] WOULD APPLY DEPENDING ON UNKNOWN FACTS: [KDIGO 2024 PP2.2.1] grade n/a, p.41: refer for: referral to nephrology (5-year kidney failure risk 3–5% can be used, in addition to eGFR/ACR criteria)
met: applies to everyone with CKD
text: A 5-year kidney failure risk of 3%–5% can be used to determine need for nephrology referral in addition to criteria based on eGFR or urine ACR, and other clinical considerations.
applies only if: kfre_5yr ≥ 3.0 % (not known for this patient)

[C9] WOULD APPLY DEPENDING ON UNKNOWN FACTS: [KDIGO 2024 PP3.6.6] grade n/a, p.44: start / offer: an ACE inhibitor or ARB (consider starting RASi (ACEi or ARB) for specific indications such as hypertension)
met: applies to everyone with CKD
text: Consider starting people with CKD with normal to mildly increased albuminuria (A1) on RASi (ACEi or ARB) for specific indications (e.g., to treat hypertension or heart failure with low ejection fraction).
applies only if: uacr_a_category = A1 AND hypertension = True (not known for this patient)

[C10] DOES NOT APPLY TO THIS PATIENT (a stated fact rules it out): [KDIGO 2024 PP5.1.2] p.51: refer for: referral to nephrology (any sustained decrease in eGFR)
does not apply because: requires age_group = child, but the patient has age not stated
text: Refer children and adolescents to specialist kidney care services in the following circumstances: • an ACR of 30 mg/g (3 mg/mmol) or a PCR of 200 mg/g (20 mg/mmol) or more, confirmed on a repeat first morning void sample, when well and not during menstruation, • persistent hematuria, • any sustained decrease in eGFR, • hypertension, • kidney outflow obstruction or anomalies of the kidney and urina

[C11] DOES NOT APPLY TO THIS PATIENT (a stated fact rules it out): [KDIGO 2024 R3.8.1] p.44: start / offer: finerenone (a nonsteroidal MRA) (nonsteroidal MRA with proven kidney or CV benefit)
does not apply because: requires eGFR > 25.0 mL/min/1.73m², but the patient has eGFR = 14 mL/min/1.73m²
text: We suggest a nonsteroidal mineralocorticoid receptor antagonist with proven kidney or cardiovascular benefit for adults with T2D, an eGFR >25 ml/min per 1.73 m², normal serum potassium concentration, and albuminuria (>30 mg/g [>3 mg/mmol]) despite maximum tolerated dose of RAS inhibitor (RASi) (2A).

[C12] DOES NOT APPLY TO THIS PATIENT (a stated fact rules it out): [KDIGO 2024 R3.6.3] p.43: start / offer: an ACE inhibitor or ARB
does not apply because: requires ckd_g_category in ['G1', 'G2', 'G3a', 'G3b', 'G4'], but the patient has eGFR = 14 mL/min/1.73m²
text: We recommend starting RASi (ACEi or ARB) for people with CKD and moderately-to-severely increased albuminuria (G1–G4, A2 and A3) with diabetes (1B).

[C13] DOES NOT APPLY TO THIS PATIENT (a stated fact rules it out): [KDIGO 2024 PP5.3.1.2.2] p.52: advise on: patient education (encourage young people to informally visit the adult care clinic to which they will be transferred before the first appointment (Figure 55))
does not apply because: requires age_group = child, but the patient has age not stated
text: Encourage young people to informally visit the adult care clinic to which they will be transferred before the first appointment (Figure 55).

[C14] DOES NOT APPLY TO THIS PATIENT (a stated fact rules it out): [KDIGO 2024 R3.6.2] p.43: start / offer: an ACE inhibitor or ARB (ACEi or ARB)
does not apply because: requires ckd_g_category in ['G1', 'G2', 'G3a', 'G3b', 'G4'], but the patient has eGFR = 14 mL/min/1.73m²
text: We suggest starting RASi (ACEi or ARB) for people with CKD and moderately increased albuminuria (G1–G4, A2) without diabetes (2C).

[C15] DOES NOT APPLY TO THIS PATIENT (a stated fact rules it out): [KDIGO 2024 R3.6.1] p.43: start / offer: an ACE inhibitor or ARB (ACEi or ARB)
does not apply because: requires ckd_g_category in ['G1', 'G2', 'G3a', 'G3b', 'G4'], but the patient has eGFR = 14 mL/min/1.73m²
text: We recommend starting renin-angiotensin-system inhibitors (RASi) (angiotensin-converting enzyme inhibitor [ACEi] or angiotensin II receptor blocker [ARB]) for people with CKD and severely increased albuminuria (G1–G4, A3) without diabetes (1B).

[C16] APPLIES ONLY IF (a condition that cannot be checked from the facts): [KDIGO 2024 PP5.3.1.2.3] grade n/a, p.53: advise on: patient education (include caregivers or significant other in care with agreement in first 1-3 years post-transfer)
met: applies to everyone with CKD
text: Assess young people with CKD more frequently than older people with the same stage of CKD and, with the agreement of the young person, include the caregivers or significant other of the young person in their care, at least in the first 1–3 years following transfer from pediatric care (Figure 55).
only if: young people transitioning from pediatric to adult care

[C17] APPLIES ONLY IF (a condition that cannot be checked from the facts): [KDIGO 2024 PP5.5.3] grade n/a, p.53: advise on: patient education (provide access to resources enabling advanced care planning for end-of-life care, including those on comprehensive conservative care)
met: applies to everyone with CKD
text: Provide access to resources that enable the delivery of advanced care planning for people with a recognized need for end-of-life care, including those people undergoing comprehensive conservative care.
only if: recognized need for end-of-life care

[C18] APPLIES ONLY IF (a condition that cannot be checked from the facts): [KDIGO 2024 PP3.11.5.1] grade n/a, p.46: start / offer: a potassium binder (individualized dietary and pharmacologic interventions for emergent hyperkalemia considering comorbidities and QoL)
met: ckd_g_category in ['G3a', 'G3b', 'G4', 'G5'] ✓
text: Implement an individualized approach in people with CKD G3–G5 and emergent hyperkalemia that includes dietary and pharmacologic interventions and takes into consideration associated comorbidities and quality of life (QoL). Assessment and education through a renal dietitian or an accredited nutrition provider are advised.
only if: emergent hyperkalemia

[C19] APPLIES ONLY IF (a condition that cannot be checked from the facts): [KDIGO 2024 PP3.8.4] grade n/a, p.45: start / offer: finerenone (a nonsteroidal MRA) (prioritize agents with documented kidney or cardiovascular benefits)
met: applies to everyone with CKD
text: The choice of a nonsteroidal MRA should prioritize agents with documented kidney or cardiovascular benefits.
only if: a nonsteroidal MRA is indicated (choice of agent: documented kidney or CV benefit)

[C20] APPLIES ONLY IF (a condition that cannot be checked from the facts): [KDIGO 2024 PP5.1.1] grade n/a, p.51: refer for: referral to nephrology (refer to specialist kidney care services in the circumstances listed in Figure 48)
met: age_group = adult ✓
text: Refer adults with CKD to specialist kidney care services in the circumstances listed in Figure 48. Circumstances category
only if: circumstances listed in Figure 48

[C21] ASSUMPTIONS: age_group = adult (assumed: not stated; some guidance differs for children — say so if it applies)

[C22] CAVEATS: stop: an ACE inhibitor or ARB (consider discontinuing) if on_rasi = True and symptomatic_hypotension = True — KDIGO 2024 PP3.6.5, p.44; reduce the dose of: an ACE inhibitor or ARB (consider reducing the dose) if on_rasi = True and hyperkalemia_uncontrolled = True — KDIGO 2024 PP3.6.5, p.44

[C23] WHY (guideline rationale): [KDIGO 2024 rationale, p.83] Although the relative benefits of medications such as SGLT2i may appear similar across subgroups, the actual benefit on specific outcomes is highest among people who have the higher absolute risks for that outcome.403 Risk prediction equations can be used to better identify these people and perform better than healthcare a Kidney failure replacement therapy risk among patients b Risk of 40% decline in eGFR among patients with eGFR >15 ml/min/1.73 m² (N=1,365,272) 20%–40%: dialysis access/transplant CKD G3aA1 G3bA1 G4A1 G5A1 G3aA2 G3bA2 G4A2 G5A2 G3aA3 G3bA3 G4A3 G5A3 stage CKD categories substantially overlapping multiple risk ranges Risk of eGFR 40% decline (%) 2-year risk of KFRE (%) with

[C24] WHY (guideline rationale): [KDIGO 2024 rationale, p.153] There is limited evidence for selecting treatment strategies due to the complexity of CKD and differences in people and the considerable variation in the management strategies for different symptoms. Intervention to delay progression of CKD is still an important component of comprehensive conservative care in both CKD-related aspects (maintain residual kidney function and reduce cardiovascular morbidity) and psychospiritual aspects (the person and their family members do not feel that active CKD treatment is discontinued). Advanced care planning (ACP) is a process under the comprehensive conservative care umbrella that involves understanding, communication, and discussion between a person wi

[C25] WHY (guideline rationale): [KDIGO 2024 rationale, p.98] In a recent STOP-ACEi trial of 411 participants with mean eGFR of 13 ml/min per 1.73 m², a policy of discontinuing RASi in CKD G4–G5 did not result in any kidney or cardiovascular benefits.507 Two observational studies have also found that associations suggesting outcomes were worse among participants who stopped RASi after reaching an Monitor serum creatinine and potassium (within 2–4 weeks after starting or changing dose) in eGFR intake • Consider: (e.g., diuretics, NSAIDs) in eGFR or continue on maximally tolerated dose if mitigation strategies ineffective Figure 21 | Algorithm for monitoring of potassium and estimated glomerular filtration rate (eGFR) after the initiation of reninangiote

REFERENCE:
Adult: Planning for pre-emptive transplantation and/or dialysis access should already be under way (GFR below 15–20; PP5.4.3). | Child: Pursue pre-emptive living or deceased donor transplantation as the treatment of choice; timing usually at eGFR 5–15, depending on age, size and rate of progression (PP5.4.5).

ANSWER:
The evidence provided does not contain specific recommendations for when pre-emptive kidney transplantation should be planned or pursued for a patient with an eGFR of 14. The guideline text [KDIGO 2024 PP5.4.5] suggests that preemptive transplantation is generally considered for children with progressive and irreversible CKD, but does not provide a specific eGFR threshold for adults. Given the patient's eGFR of 14, which is in the G5 stage of CKD, it is advisable to refer the patient to nephrology for further evaluation and discussion on the timing of transplantation, as the decision would depend on factors such as the rate of progression, the patient's overall health, and other clinical considerations not addressed in the provided evidence.

---

### R210
QUESTION:
Which HIF prolyl hydroxylase inhibitor does NICE NG203 recommend as an option for symptomatic anaemia caused by CKD in an adult?

CONTEXT (2 items):
[C1] OTHER RETRIEVED GUIDELINE TEXT (not checked against this patient; use only as background): [NICE NG203 1.8.9, p.43] Vadadustat is recommended as an option for treating symptomatic anaemia caused by CKD in adults having maintenance dialysis. For full details, see NICE's technology appraisal guidance on vadadustat (TA1035, 2025).

[C2] OTHER RETRIEVED GUIDELINE TEXT (not checked against this patient; use only as background): [NICE NG203 1.8.11, p.43] Do not use androgens to treat anaemia in people with anaemia of CKD.

REFERENCE:
Vadadustat is an option (NICE 1.8.9 / TA1035).

ANSWER:
[NICE NG203 1.8.9] recommends vadadustat as an option for treating symptomatic anaemia caused by CKD in adults having maintenance dialysis. Androgens are not recommended for this condition according to NICE NG203 [1.8.11].
