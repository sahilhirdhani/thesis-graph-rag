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

### R061
QUESTION:
Which HIF prolyl hydroxylase inhibitor does NICE NG203 recommend as an option for symptomatic anaemia caused by CKD in an adult?

CONTEXT (2 items):
[C1] OTHER RETRIEVED GUIDELINE TEXT (not checked against this patient; use only as background): [NICE NG203 1.8.9, p.43] Vadadustat is recommended as an option for treating symptomatic anaemia caused by CKD in adults having maintenance dialysis. For full details, see NICE's technology appraisal guidance on vadadustat (TA1035, 2025).

[C2] OTHER RETRIEVED GUIDELINE TEXT (not checked against this patient; use only as background): [NICE NG203 1.8.11, p.43] Do not use androgens to treat anaemia in people with anaemia of CKD.

REFERENCE:
Not on dialysis, CKD stage 3–5, no iron deficiency: Roxadustat is an option (NICE 1.8.8 / TA807). | On maintenance dialysis: Vadadustat is an option (NICE 1.8.9 / TA1035).

ANSWER:
[NICE NG203 1.8.9] recommends vadadustat as an option for treating symptomatic anaemia caused by CKD in adults having maintenance dialysis. Androgens are not recommended for this condition according to NICE NG203 [1.8.11].

---

### R062
QUESTION:
A haemodialysis patient with anaemia of CKD has not reached the aspirational Hb range despite 320 IU/kg per week of subcutaneous epoetin; intercurrent illness and blood loss have been excluded, and a haematological disorder is suspected. Per NICE NG203, how is this classified and what should be considered?
Clarifying question: What is the patient's current eGFR (in mL/min/1.73m²), haemoglobin (in g/L), and does the patient have hyperphosphataemia (raised serum phosphate)?
Clinician's answer: I don't know; no further information is available.
Clarifying question: Is the patient taking an ACE inhibitor or ARB? Does the patient have vitamin D deficiency?
Clinician's answer: I don't know; no further information is available.

CONTEXT (25 items):
[C1] APPLIES TO THIS CASE: [NICE NG203 1.10.2] grade [2006, amended 2015], p.56: monitor: iron status tests (carry out routine monitoring of iron stores using serum ferritin at intervals of 1 to 3 months to prevent iron overload)
met: applies to everyone with CKD
text: Carry out routine monitoring of iron stores to prevent iron overload using serum ferritin at intervals of 1 to 3 months.

[C2] APPLIES TO THIS CASE: [NICE NG203 1.11.18] grade [2021], p.62: monitor: bone-mineral tests (calcium, phosphate, PTH, vitamin D) (assess serum phosphate control at every routine clinical review taking into account diet, adherence, vitamin D, PTH, ALP, serum calcium, medications, or dialysis)
met: applies to everyone with CKD
text: At every routine clinical review, assess the person's serum phosphate control, taking into account: • diet • whether they are taking the phosphate binders as prescribed • other relevant factors, such as vitamin D levels, serum parathyroid hormone levels, alkaline phosphatase, serum calcium, medications that might affect serum phosphate, or dialysis.

[C3] APPLIES TO THIS CASE: [NICE NG203 1.9.7] grade [2006], p.47: advise on: an erythropoiesis-stimulating agent (ESA) (agree and revise route of ESA administration considering population, pain, frequency, preferences, efficacy and cost)
met: anaemia = True ✓
text: Agree the route of administration of ESAs between the person with anaemia of CKD and the prescriber, and revise as appropriate. Take into account the following factors: • patient population (for example, people having haemodialysis) • pain of injection • frequency of administration • the person's lifestyle and preferences • efficacy (for example, subcutaneous compared with intravenous administration, or long-acting compared with short-acting preparations) • cost of medicine supply.

[C4] APPLIES TO THIS CASE: [NICE NG203 1.7.3] grade [2015], p.41: test with: iron status tests (every 1 to 3 months: use % HRC (>6%) if processed within 6h, else CHr (<29 pg), or TSAT (<20%) + serum ferritin (<100 micrograms/L) if unavailable or thalassaemia/trait)
met: dialysis_modality = haemodialysis ✓
text: Carry out testing to diagnose iron deficiency and determine potential responsiveness to iron therapy and long-term iron requirements every 3 months (every 1 to 3 months for people having haemodialysis). • Use percentage of hypochromic red blood cells (% HRC; more than 6%), but only if processing of blood sample is possible within 6 hours. • If using percentage of hypochromic red blood cells is not possible, use reticulocyte Hb content (CHr; less than 29 pg) or equivalent tests – for example, ret

[C5] APPLIES TO THIS CASE: [NICE NG203 1.9.4] grade [2006], p.46: advise on: an erythropoiesis-stimulating agent (ESA) (discuss choice of ESA when starting and at review considering dialysis status, route, availability and evidence)
met: anaemia = True ✓
text: Discuss the choice of ESA with the person with anaemia of CKD when starting treatment and at subsequent review, taking into account: • the person's dialysis status • the route of administration • the local availability of ESAs • the lack of evidence comparing the efficacy of ESAs.

[C6] APPLIES TO THIS CASE: [NICE NG203 1.11.7] grade [2021], p.59: advise on: a phosphate binder (take into account person's preferences on phosphate binders)
met: applies to everyone with CKD
text: Take into account the person's preferences on phosphate binders.

[C7] APPLIES TO THIS CASE: [NICE NG203 1.9.11] grade [2021], p.48: aim for: the haemoglobin target (maintain aspirational Hb 100 to 120 g/litre; avoid Hb above 120 g/litre; adjust ESA when Hb is within 5 g/litre of limits)
met: anaemia = True ✓; age ≥ 2.0 years ✓
text: Do not routinely correct Hb to normal levels with ESAs in adults, children and young people with anaemia of CKD. • Typically maintain the aspirational Hb range between 100 and 120 g/litre for adults, young people and children aged 2 years and over, and between 95 and 115 g/litre for children under 2 years, reflecting the lower normal range in that age group. • To keep the Hb level within the aspirational range, do not wait until Hb levels are outside the aspirational range before adjusting treat

[C8] APPLIES TO THIS CASE: [NICE NG203 1.9.20] grade [2015], p.53: monitor: iron status tests (monitor marker of iron status every 1 to 3 months)
met: on_esa = True ✓; dialysis_modality = haemodialysis ✓
text: Offer iron therapy to adults, children and young people receiving ESA maintenance therapy to keep their: • percentage of hypochromic red blood cells less than 6% (unless serum ferritin is greater than 800 micrograms/litre) • reticulocyte Hb count or equivalent tests above 29 pg (unless serum ferritin is greater than 800 micrograms/litre) • transferrin saturation level above 20% and serum ferritin level above 100 micrograms/litre (unless serum ferritin is greater than 800 micrograms/ litre). The

[C9] WOULD APPLY DEPENDING ON UNKNOWN FACTS: [NICE NG203 1.9.16] grade [2006, amended 2011], p.50: aim for: an erythropoiesis-stimulating agent (ESA) (increase ESA dose and/or frequency when Hb <105 g/L)
met: on_esa = True ✓
text: Take into account Hb measurements when determining the dose and frequency of ESA administration. • Investigate the cause of an unexpected change in Hb level (that is, intercurrent illness or bleeding) to enable intervention and optimise iron status. • Increase or decrease ESA dose and/or frequency when Hb measurements fall outside action thresholds (usually below 105 g/litre or above 115 g/litre), or for example when the rate of change of Hb suggests an established trend (for example, greater th
applies only if: haemoglobin < 105.0 g/L (not known for this patient)

[C10] WOULD APPLY DEPENDING ON UNKNOWN FACTS: [NICE NG203 1.12.2] grade [2008], p.65: test with: bone-mineral tests (calcium, phosphate, PTH, vitamin D) (Measure serum calcium, phosphate and parathyroid hormone concentrations; determine subsequent frequency by measured values and clinical circumstances)
met: age_group = adult ✓
text: Measure serum calcium, phosphate and parathyroid hormone concentrations in adults with a GFR of less than 30 ml/min/1.73 m² (GFR category G4 or G5). Determine the subsequent frequency of testing by the measured values and the clinical circumstances. If doubt exists, seek specialist opinion.
applies only if: eGFR < 30.0 mL/min/1.73m² AND ckd_g_category in ['G4', 'G5'] (not known for this patient)

[C11] DOES NOT APPLY TO THIS PATIENT (a stated fact rules it out): [NICE NG203 1.11.16] p.61: start / offer: a phosphate binder (Consider combining a calcium-based phosphate binder with a non-calcium-based phosphate binder)
does not apply because: requires hyperphosphataemia = True, but the patient has hyperphosphataemia = no
text: If adults with CKD stage 4 or 5 remain hyperphosphataemic after taking the maximum dose recommended in the BNF (or the maximum dose they can tolerate if that is lower), of a calcium-based phosphate binder: • check they are taking it as prescribed • consider combining a calcium-based phosphate binder with a non-calciumbased phosphate binder.

[C12] DOES NOT APPLY TO THIS PATIENT (a stated fact rules it out): [NICE NG203 1.9.16] p.50: reduce the dose of: an erythropoiesis-stimulating agent (ESA) (decrease ESA dose and/or frequency when Hb is above 115 g/litre)
does not apply because: requires haemoglobin > 115.0 g/L, but the patient has haemoglobin < 110 g/L
text: Take into account Hb measurements when determining the dose and frequency of ESA administration. • Investigate the cause of an unexpected change in Hb level (that is, intercurrent illness or bleeding) to enable intervention and optimise iron status. • Increase or decrease ESA dose and/or frequency when Hb measurements fall outside action thresholds (usually below 105 g/litre or above 115 g/litre),

[C13] DOES NOT APPLY TO THIS PATIENT (a stated fact rules it out): [NICE NG203 1.10.12] p.58: start / offer: an erythropoiesis-stimulating agent (ESA) (Consider restarting ESA therapy if red cell transfusion rate increased after trial stop)
does not apply because: requires on_esa = False, but the patient has on_esa = yes
text: Review the rate of red cell transfusion and consider a trial period of stopping ESA in people who have ESA resistance (typically on haemodialysis and on high-dose ESA) and are having frequent transfusions when: • all reversible causes of ESA resistance have been taken into account and excluded and • the person's condition is otherwise stable (without intercurrent illness such as infection) and • t

[C14] DOES NOT APPLY TO THIS PATIENT (a stated fact rules it out): [NICE NG203 1.11.12] p.60: start / offer: a phosphate binder (Calcium acetate to control serum phosphate levels)
does not apply because: requires hyperphosphataemia = True, but the patient has hyperphosphataemia = no
text: Offer adults with CKD stage 4 or 5 and hyperphosphataemia calcium acetate to control serum phosphate levels.

[C15] DOES NOT APPLY TO THIS PATIENT (a stated fact rules it out): [NICE NG203 1.9.15] p.50: aim for: an erythropoiesis-stimulating agent (ESA) (consider increasing ESA therapy if an ACEi/ARB is used)
does not apply because: requires on_rasi = True, but the patient has on_rasi = no
text: Use of ACE inhibitors or angiotensin type II receptor antagonists is not precluded, but if they are used, an increase in ESA therapy should be considered.

[C16] DOES NOT APPLY TO THIS PATIENT (a stated fact rules it out): [NICE NG203 1.11.11] p.60: aim for: a phosphate binder (Titrate dosage to achieve best possible control of serum phosphate while keeping serum calcium below upper normal limit)
does not apply because: requires age_group = child, but the patient has age not stated
text: For all children and young people who are taking more than 1 phosphate binder, titrate the dosage to achieve the best possible control of serum phosphate while keeping serum calcium levels below the upper normal limit.

[C17] APPLIES ONLY IF (a condition that cannot be checked from the facts): [NICE NG203 1.8.5] grade [2006], p.42: start / offer: an erythropoiesis-stimulating agent (ESA) (start a trial of anaemia correction when uncertain whether comorbidities or prognosis would negate benefit from ESAs)
met: anaemia = True ✓
text: Start a trial of anaemia correction when there is uncertainty over whether the presence of comorbidities, or the prognosis, would negate benefit from correcting the anaemia with ESAs.
only if: uncertainty over whether comorbidities or prognosis would negate benefit

[C18] APPLIES ONLY IF (a condition that cannot be checked from the facts): [NICE NG203 1.9.1] grade [2006], p.45: start / offer: an erythropoiesis-stimulating agent (ESA) (if likely to benefit in terms of quality of life and physical function)
met: anaemia = True ✓
text: Offer treatment with ESAs to adults, children and young people with anaemia of CKD who are likely to benefit in terms of quality of life and physical function.
only if: likely to benefit in terms of quality of life and physical function

[C19] APPLIES ONLY IF (a condition that cannot be checked from the facts): [NICE NG203 1.10.1] grade [2006], p.56: avoid / do not use: iron status tests (Do not check iron levels earlier than 1 week after administering intravenous iron; timing depends on product and dose)
met: anaemia = True ✓
text: Do not check iron levels earlier than 1 week after administering intravenous iron in adults, children and young people with anaemia of CKD. The length of time to monitoring of iron status is dependent on the product used and the amount of iron given.
only if: within 1 week of intravenous iron administration

[C20] APPLIES ONLY IF (a condition that cannot be checked from the facts): [NICE NG203 1.11.10] grade [2021], p.60: test with: bone-mineral tests (calcium, phosphate, PTH, vitamin D) (Investigate possible causes of rising serum calcium other than the phosphate binder)
met: applies to everyone with CKD
text: If serum calcium increases towards, or above, the age-adjusted upper normal limit: • investigate possible causes other than the phosphate binder • consider reducing the dose of the calcium-based phosphate binder and adding sevelamer carbonate or switching to sevelamer carbonate alone.
only if: serum calcium increasing towards or above age-adjusted upper normal limit

[C21] APPLIES ONLY IF (a condition that cannot be checked from the facts): [NICE NG203 1.8.18] grade [2006], p.44: advise on: an erythropoiesis-stimulating agent (ESA) (take into account preferences on administration, dose frequency, pain, supply and storage when prescribing ESA)
met: applies to everyone with CKD
text: When prescribing ESA therapy, take into account the person's preferences about supervised- or self-administration, dose frequency, pain on injection, method of supplying ESA and storage.
only if: prescribing ESA therapy

[C22] EXCEPTION (when its conditions hold): avoid / do not use: an erythropoiesis-stimulating agent (ESA) (ESAs need not be administered if comorbidities or prognosis are likely to negate benefits of correcting anaemia) [NICE NG203 1.8.4] overrides start / offer: an erythropoiesis-stimulating agent (ESA) (start a trial of anaemia correction when uncertain whether comorbidities or prognosis would negate benefit from ESAs) [NICE NG203 1.8.5]; start / offer: an erythropoiesis-stimulating agent (ESA) (if likely to benefit in terms of quality of life and physical function) [NICE NG203 1.9.1]; aim for: an erythropoiesis-stimulating agent (ESA) (adjust ESA dose and frequency by duration/route to keep rate of Hb increase between 10 and 20 g/litre/month) [NICE NG203 1.9.9] and 2 more

[C23] EXCEPTION (when its conditions hold): stop: an erythropoiesis-stimulating agent (ESA) (Consider a trial period of stopping ESA and review red cell transfusion rate between 1 and 3 months after stopping) [NICE NG203 1.10.12] overrides start / offer: an erythropoiesis-stimulating agent (ESA) (start a trial of anaemia correction when uncertain whether comorbidities or prognosis would negate benefit from ESAs) [NICE NG203 1.8.5]; start / offer: an erythropoiesis-stimulating agent (ESA) (if likely to benefit in terms of quality of life and physical function) [NICE NG203 1.9.1]; aim for: an erythropoiesis-stimulating agent (ESA) (adjust ESA dose and frequency by duration/route to keep rate of Hb increase between 10 and 20 g/litre/month) [NICE NG203 1.9.9] and 2 more

[C24] EXCEPTION (when its conditions hold): avoid / do not use: vitamin D supplements (do not routinely offer vitamin D supplementation to manage or prevent CKD-mineral and bone disorders) [NICE NG203 1.12.4] overrides start / offer: vitamin D supplements (alfacalcidol or calcitriol) [NICE NG203 1.12.6]

[C25] ASSUMPTIONS: age_group = adult (assumed: not stated; some guidance differs for children — say so if it applies)

REFERENCE:
This is ESA resistance (aspirational Hb not achieved despite at least 300 IU/kg/week subcutaneous epoetin, after other causes are excluded). Consider referring to a haematology service, particularly because an underlying haematological disorder is suspected.

ANSWER:
Given the patient's haemoglobin level is below the aspirational range of 100 to 120 g/litre, [NICE NG203 1.9.11] recommends maintaining the aspirational Hb range between 100 and 120 g/litre for adults, young people, and children aged 2 years and over. If the patient's haemoglobin is <105 g/L, [NICE NG203 1.9.16] suggests investigating the cause and adjusting the ESA dose and frequency. However, since the patient's haemoglobin is <110 g/L, this recommendation does not apply. The patient's anaemia is being managed with ESA, and [NICE NG203 1.9.7] advises agreeing the route of ESA administration considering the patient's preferences, efficacy, and cost. If a haematological disorder is suspected, [NICE NG203 1.7.3] recommends testing to diagnose iron deficiency and determine potential responsiveness to iron therapy every 3 months, as the patient is on ESA and has haemodialysis. The patient's iron status should be monitored using serum ferritin, percentage of hypochromic red blood cells, or reticulocyte Hb content, as appropriate. If the patient's eGFR is not known, further monitoring and testing may be necessary depending on the actual eGFR value.

---

### R063
QUESTION:
What does KDIGO 2024 say about kidney biopsy for evaluating the cause of CKD?

CONTEXT (6 items):
[C1] KDIGO 2024 | 1.1.4 Evaluation of cause
This recommendation places a high value on an acceptable safety profile of kidney biopsies when used to evaluate the cause of CKD and to plan appropriate treatment.

[C2] KDIGO 2024 | 1.1.4 Evaluation of cause
A recent KDIGO Controversies Conference listed the following recommendations for when genetic testing can be particularly exam medications of urinary tract abnormalities history environmental history of systemic diseases for possible genetic causes, including family pedigree for CKD Laboratory tests, imaging, and tissue sample, such as: • Urine albumin-to-creatinine ratio Figure 8 | Evaluation of cause of chronic kidney disease (CKD). informative: (i) high prevalence of monogenic subtypes within the clinical category, (ii) early age of onset of CKD, (iii) syndromic/ multisystem features, (iv) consanguinity, (v) possibility of identifying a condition amenable to targeted treatment, and (vi) CKD/ kidney failure of unknown etiology when kidney biopsy would not be informative due to advanced disease.100 The KDIGO Controversies Conference also highlighted the importance of an educated workforce with expertise in kidney genetics, genomics, and computational research for appropriate use and interpretation of these tests (Figure 10100). Access to genetic counseling and medical genetics is important for psychosocial support, appropriate use of genetic testing, and to limit costs.102 Most people with a new diagnosis of CKD and their healthcare providers would prefer to undertake evaluation for the underlying cause to ensure that the best possible care is provided.

[C3] KDIGO 2024 R1.1.4.1 | 1.1.4 Evaluation of cause
We suggest performing a kidney biopsy as an acceptable, safe, diagnostic test to evaluate cause and guide treatment decisions when clinically appropriate (2D).

[C4] KDIGO 2024 | 1.1.4 Evaluation of cause > Rationale
Kidney biopsy is an important part of the investigations for the cause of CKD. It is often deferred because of the potential for harm or lack of recognition of potential utility. The evidence to support safety of biopsy is heterogeneous and therefore uncertain, but in the studies evaluated, appears to confer low risk of harm, supporting our suggestion that kidney biopsies should be considered when it is thought that they can provide information to identify cause, facilitate prognostication, and inform treatment strategies.

[C5] KDIGO 2024 | 1.1.4 Evaluation of cause > Key information
Thus, this recommendation puts a high value on the specificity of a kidney biopsy for the evaluation of cause as well as the very low certainty evidence demonstrating a low risk of complications associated with kidney biopsy. Because the potential that the information gleaned from the biopsy may not directly or immediately benefit the person, the Work Group judged that some people may prefer to decline a kidney biopsy. The decision to pursue biopsy should be a shared decision and be informed by probability of and utility of the information obtained on both diagnostic and prognostic fronts. Resource use and costs. Resources available for evaluation of cause will vary worldwide and is dependent on the healthcare systems. People with CKD may not be able to pay for biopsy or afford the time away from work for the procedure. Resources in specific countries may not permit appropriate analysis of the obtained samples. Thus, healthcare providers’ decisions to perform a kidney biopsy in the presence of limited resources may therefore be influenced based on expected yield for that individual and the perceived value of the extra information gained. Considerations for implementation. To optimize benefit and safety, a standardized approach for kidney biopsy with a vetted and standardized operating protocol designed for local implementation is warranted.

[C6] KDIGO 2024 | 1.1.4 Evaluation of cause > Key information
Balance of benefits and harms. The benefits of kidney biopsy in terms of diagnosis, prognosis, and planning appropriate treatment for both the person with CKD and healthcare Table 6 | Guidance for the selection of additional tests for evaluation of cause Ultrasound, intravenous urography, CT kidneys ureters bladder, nuclear medicine studies, MRI Assess kidney structure (i.e., kidney shape, size, symmetry, and evidence of obstruction) for cystic disease and reflux disease. Evolving role of additional technologies (e.g., 3D ultrasound) Usually examined by light microscopy, immunofluorescence, and electron microscopy, and, in some situations, may include molecular diagnostics Used for exact diagnosis, planning treatment, assessing activity and chronicity of disease, and likelihood of treatment response; may also be used to assess genetic disease Laboratory tests: Chemistry including acid-base and electrolytes, serologic tests such as anti-PLA2R, ANCA, anti-GBM antibodies Serum-free light chains, serum, and urine protein electrophoresis/immunofixation Urinalysis and urine sediment examination Refer to KDIGO 2021 Clinical Practice Guideline for the Management of Increasing recognition of the role of light chains in kidney disease even in the absence of multiple myeloma (monoclonal gammopathy of renal significance [MGRS])98 Presence of persistent hematuria or albuminuria is critical in determining differential diagnosis APOL1, COL4A3, COL4A4, COL4A5, NPHS1, UMOD, Evolving as a tool for diagnosis, increased utilization is expected.

REFERENCE:
KDIGO suggests kidney biopsy as an acceptable, safe diagnostic test to evaluate the cause and guide treatment decisions when clinically appropriate (2D).

ANSWER:
According to the KDIGO 2024 guidelines, a kidney biopsy is suggested as an acceptable, safe diagnostic test to evaluate the cause of chronic kidney disease (CKD) and guide treatment decisions when clinically appropriate [KDIGO 2024 R1.1.4.1, p.35]. The guidelines emphasize the importance of considering the potential benefits and harms, including the low risk of complications associated with the procedure [KDIGO 2024 rationale, p.60]. However, the decision to pursue a biopsy should be a shared decision, taking into account the probability of obtaining useful information and the potential impact on prognosis and treatment planning [KDIGO 2024 rationale, p.58].

---

### R064
QUESTION:
An 86-year-old with CKD G4 and anaemia of CKD has several serious comorbidities. Should ESA treatment be given?
Clarifying question: Is the patient currently diagnosed with iron deficiency, and if so, what are the serum ferritin levels and transferrin saturation?
Clinician's answer: Comorbidities/prognosis clearly negate benefit.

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

[C13] WHY (guideline rationale): [NICE NG203 rationale, p.49] Full details of the evidence and the committee's discussion are in evidence review J: aspirational haemoglobin target range for children and young people with CKD.

[C14] WHY (guideline rationale): [NICE NG203 rationale, p.49] In the 2015 guideline, an aspirational Hb range between 100 and 120 g/litre was recommended for adults, young people and children aged 2 years and over. For children under 2 years, the Hb range was between 95 and 115 g/litre. These were based on evidence for adults. In 2020, the committee reviewed the evidence specifically for children and young people. The only evidence for this population came from a single small low-quality study, comparing the effects of a high and low Hb target on left ventricular mass index. No difference in effect was found. Given the lack of evidence, the committee agreed that the recommendations made in 2015 should not be changed. The 2015 guideline recommended usin

[C15] OTHER RETRIEVED GUIDELINE TEXT (not checked against this patient; use only as background): [NICE NG203 1.8.4, p.42] ESAs need not be administered if the presence of comorbidities, or the prognosis, is likely to negate the benefits of correcting the anaemia.

[C16] OTHER RETRIEVED GUIDELINE TEXT (not checked against this patient; use only as background): [NICE NG203 1.9.1, p.45] Offer treatment with ESAs to adults, children and young people with anaemia of CKD who are likely to benefit in terms of quality of life and physical function.

REFERENCE:
ESAs need not be administered (NICE 1.8.4).

ANSWER:
Given the patient's comorbidities and prognosis clearly negating the benefit of ESA treatment, [NICE NG203 1.8.4] and [NICE NG203 1.8.5] both apply. [NICE NG203 1.8.4] advises against using ESAs if comorbidities or prognosis are likely to negate the benefits, which is the case here. [NICE NG203 1.8.5] suggests starting a trial when there is uncertainty, but the clinician's assessment of the patient's prognosis negates this recommendation. Therefore, ESA treatment should not be given to this patient.

---

### R065
QUESTION:
A patient with CKD and atrial fibrillation needs anticoagulation. Should a NOAC or warfarin be used?

CONTEXT (0 items):
(no context)

REFERENCE:
CKD G1–G4: Use a NOAC in preference to warfarin (R3.16.1, 1C), with the dose adjusted for GFR and extra caution at G4 (PP3.16.2). | CKD G5 / dialysis: KDIGO's preference for NOACs is limited to G1–G4; at G5 there is no such recommendation, and any NOAC needs GFR-based dose adjustment with caution (PP3.16.2).

ANSWER:
For patients with chronic kidney disease (CKD) and atrial fibrillation, the National Institute for Health and Care Excellence (NICE) NG203 (2023) recommends using non-vitamin K oral anticoagulants (NOACs) over warfarin due to their more predictable pharmacokinetics and lower risk of intracranial hemorrhage. However, the choice should be made considering the patient's GFR and the specific NOAC's dosing requirements, as both guidelines acknowledge the need for careful dose adjustment.
