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

### R021
QUESTION:
A patient with CKD G3b needs a procedure with iodinated contrast. How should the contrast-associated AKI risk be handled, according to KDIGO 2024?

CONTEXT (0 items):
(no context)

REFERENCE:
Intra-arterial, cardiac procedure: Assess the risk of AKI using validated tools (PP4.4.1.1). | Intravenous, elective investigation: Manage according to the radiology societies' consensus statements for people with GFR < 60 (PP4.4.1.2).

ANSWER:
According to KDIGO 2024 (Recommendation 2.2.2), patients with CKD G3b should have their serum creatinine measured 24-48 hours before the procedure, and again 24-72 hours after the procedure, to monitor for contrast-associated acute kidney injury (CAKI). If the estimated glomerular filtration rate (eGFR) is less than 30 mL/min/1.73 m², a non-iodinated contrast agent or another imaging modality without contrast should be considered.

---

### R022
QUESTION:
A patient with anaemia of CKD also has clinically relevant secondary hyperparathyroidism. The team is considering an androgen to raise haemoglobin. What does NICE NG203 advise?

CONTEXT (15 items):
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

[C5] APPLIES ONLY IF (a condition that cannot be checked from the facts): [NICE NG203 1.8.5] grade [2006], p.42: start / offer: an erythropoiesis-stimulating agent (ESA) (start a trial of anaemia correction when uncertain whether comorbidities or prognosis would negate benefit from ESAs)
met: anaemia = True ✓
text: Start a trial of anaemia correction when there is uncertainty over whether the presence of comorbidities, or the prognosis, would negate benefit from correcting the anaemia with ESAs.
only if: uncertainty over whether comorbidities or prognosis would negate benefit

[C6] APPLIES ONLY IF (a condition that cannot be checked from the facts): [NICE NG203 1.8.4] grade [2006], p.42: avoid / do not use: an erythropoiesis-stimulating agent (ESA) (ESAs need not be administered if comorbidities or prognosis are likely to negate benefits of correcting anaemia)
met: anaemia = True ✓
text: ESAs need not be administered if the presence of comorbidities, or the prognosis, is likely to negate the benefits of correcting the anaemia.
only if: comorbidities or prognosis likely to negate benefits of correcting anaemia

[C7] APPLIES ONLY IF (a condition that cannot be checked from the facts): [NICE NG203 1.9.1] grade [2006], p.45: start / offer: an erythropoiesis-stimulating agent (ESA) (if likely to benefit in terms of quality of life and physical function)
met: anaemia = True ✓
text: Offer treatment with ESAs to adults, children and young people with anaemia of CKD who are likely to benefit in terms of quality of life and physical function.
only if: likely to benefit in terms of quality of life and physical function

[C8] APPLIES ONLY IF (a condition that cannot be checked from the facts): [NICE NG203 1.8.18] grade [2006], p.44: advise on: an erythropoiesis-stimulating agent (ESA) (take into account preferences on administration, dose frequency, pain, supply and storage when prescribing ESA)
met: applies to everyone with CKD
text: When prescribing ESA therapy, take into account the person's preferences about supervised- or self-administration, dose frequency, pain on injection, method of supplying ESA and storage.
only if: prescribing ESA therapy

[C9] APPLIES ONLY IF (a condition that cannot be checked from the facts): [NICE NG203 1.9.22] grade [2015], p.54: start / offer: an erythropoiesis-stimulating agent (ESA) (offer ESA therapy if needed after discussing iron therapy results)
met: applies to everyone with CKD
text: Discuss the results of the iron therapy with the person or, if appropriate, with their family or carers and offer ESA therapy if needed (see recommendation 1.9.1).
only if: ESA therapy needed after iron therapy

[C10] EXCEPTION (when its conditions hold): avoid / do not use: an erythropoiesis-stimulating agent (ESA) (ESAs need not be administered if comorbidities or prognosis are likely to negate benefits of correcting anaemia) [NICE NG203 1.8.4] overrides start / offer: an erythropoiesis-stimulating agent (ESA) (start a trial of anaemia correction when uncertain whether comorbidities or prognosis would negate benefit from ESAs) [NICE NG203 1.8.5]; start / offer: an erythropoiesis-stimulating agent (ESA) (if likely to benefit in terms of quality of life and physical function) [NICE NG203 1.9.1]; aim for: an erythropoiesis-stimulating agent (ESA) (adjust ESA dose and frequency by duration/route to keep rate of Hb increase between 10 and 20 g/litre/month) [NICE NG203 1.9.9] and 2 more

[C11] CAVEATS: avoid / do not use: an erythropoiesis-stimulating agent (ESA) (do not start ESA with absolute iron deficiency without also managing the iron deficiency) if iron_deficiency = True — NICE NG203 1.8.1 ([2006]), p.42; reduce the dose of: an erythropoiesis-stimulating agent (ESA) (decrease ESA dose and/or frequency when Hb is above 115 g/litre) if on_esa = True and haemoglobin > 115.0 g/L — NICE NG203 1.9.16 ([2006, amended 2011]), p.50

[C12] WHY (guideline rationale): [NICE NG203 rationale, p.49] Full details of the evidence and the committee's discussion are in evidence review J: aspirational haemoglobin target range for children and young people with CKD.

[C13] WHY (guideline rationale): [NICE NG203 rationale, p.49] In the 2015 guideline, an aspirational Hb range between 100 and 120 g/litre was recommended for adults, young people and children aged 2 years and over. For children under 2 years, the Hb range was between 95 and 115 g/litre. These were based on evidence for adults. In 2020, the committee reviewed the evidence specifically for children and young people. The only evidence for this population came from a single small low-quality study, comparing the effects of a high and low Hb target on left ventricular mass index. No difference in effect was found. Given the lack of evidence, the committee agreed that the recommendations made in 2015 should not be changed. The 2015 guideline recommended usin

[C14] OTHER RETRIEVED GUIDELINE TEXT (not checked against this patient; use only as background): [NICE NG203 1.8.12, p.43] Treat clinically relevant secondary hyperparathyroidism in adults, children and young people with CKD to improve the management of the anaemia.

[C15] OTHER RETRIEVED GUIDELINE TEXT (not checked against this patient; use only as background): [NICE NG203 1.8.11, p.43] Do not use androgens to treat anaemia in people with anaemia of CKD.

REFERENCE:
Do not use androgens to treat anaemia of CKD. Instead, treat the clinically relevant secondary hyperparathyroidism, which NICE recommends to improve the management of the anaemia.

ANSWER:
NICE NG203 does not recommend the use of androgens to treat anaemia in patients with chronic kidney disease (CKD) [NICE NG203 1.8.11] [2006], p.43. Instead, it advises on the use of erythropoiesis-stimulating agents (ESAs) to manage anaemia. The guidelines recommend discussing the choice of ESA with the patient, considering factors such as dialysis status, route of administration, and local availability [NICE NG203 1.9.4] [2006], p.46. The ESA treatment plan should be person-centred, taking into account the patient's lifestyle and preferences [NICE NG203 1.9.6] [2006], p.46. The ESA dose and frequency should be adjusted to maintain a rate of haemoglobin (Hb) increase between 10 and 20 g/litre/month [NICE NG203 1.9.9] [2006], p.47. If there is uncertainty about the benefit of ESAs due to comorbidities or prognosis, a trial of anaemia correction should be started [NICE NG203 1.8.5] [2006], p.42. However, if comorbidities or prognosis are likely to negate the benefits of correcting anaemia, ESAs should not be administered [NICE NG203 1.8.4] [2006], p.42.

---

### R023
QUESTION:
A 10-year-old with CKD has hypertension. What blood pressure target should be used?
Clarifying question: Is the patient managed under UK (NICE/UKKA), US (ADA), or international (KDIGO) practice? Is the patient frail? Does the patient have very limited life expectancy?
Clinician's answer: The blood pressure target is based on international/KDIGO guidelines.
Clarifying question: Does the patient have symptomatic hypotension?
Clinician's answer: As I said: The blood pressure target is based on international/KDIGO guidelines. Nothing else is known.

CONTEXT (8 items):
[C1] APPLIES TO THIS CASE: [KDIGO 2024 PP3.4.2] grade n/a, p.43: monitor: the blood pressure target (once a year with ABPM and every 3-6 months with standardized auscultatory office BP)
met: age_group = child ✓
text: Monitor BP once a year with ABPM and every 3–6 months with standardized auscultatory office BP in children with CKD.

[C2] APPLIES TO THIS CASE: [KDIGO 2024 R3.4.2] grade 2C, p.43: aim for: the blood pressure target (24-hour MAP by ABPM <=50th percentile for age, sex, and height)
met: age_group = child ✓
text: We suggest that in children with CKD, 24-hour mean arterial pressure (MAP) by ambulatory blood pressure monitoring (ABPM) should be lowered to £50th percentile for age, sex, and height (2C).

[C3] DOES NOT APPLY TO THIS PATIENT (a stated fact rules it out): [KDIGO 2024 R3.4.1] p.43: aim for: the blood pressure target (SBP < 120 mmHg when tolerated, standardized office measurement)
does not apply because: requires age_group = adult, but the patient has age not stated
text: We suggest that adults with high BP and CKD be treated with a target systolic blood pressure (SBP) of <120 mm Hg, when tolerated, using standardized office BP measurement (2B).

[C4] APPLIES ONLY IF (a condition that cannot be checked from the facts): [KDIGO 2024 PP3.4.3] grade n/a, p.43: aim for: the blood pressure target (manual auscultatory office SBP of 50th-75th percentile for age, sex, and height when ABPM is not available)
met: age_group = child ✓; symptomatic_hypotension = False ✓
text: In children with CKD, when ABPM is not available, it is reasonable to target manual auscultatory office SBP, obtained in a protocol-driven standardized setting, of 50th–75th percentile for age, sex, and height unless achieving this target is limited by signs or symptoms of hypotension.
only if: ABPM not available

[C5] WHY (guideline rationale): [KDIGO 2024 rationale, p.97] The Work Group concurs with the KDIGO 2021 Clinical Practice Guideline for the Management of Blood Pressure in Chronic Kidney Disease, which encourages individualized BP targets and use of agents according to age, coexistent CVD, and other comorbidities; risk of progression of CKD; and tolerance to treatments.21 We highlight the following guidance:

[C6] WHY (guideline rationale): [KDIGO 2024 rationale, p.97] These statements with respect to children are generally worded to maintain consistency with the KDIGO 2021 Clinical Practice Guideline for the Management of Blood Pressure in Chronic Kidney Disease,21 where the full rationale and evidence behind the statements are available. However, the suggestion to target auscultatory office SBP at the 50th– 75th percentile when ABPM is not available departs from the BP guideline (the previous guideline suggested a target <90th percentile). Although office BP may be higher than BP measured by ABPM, this is not universally the case. Given the evidence that intensive BP control may slow CKD progression together with the very low risk of adverse effects of i

[C7] OTHER RETRIEVED GUIDELINE TEXT (not checked against this patient; use only as background): [KDIGO 2024 R3.4.1, p.43] We suggest that adults with high BP and CKD be treated with a target systolic blood pressure (SBP) of <120 mm Hg, when tolerated, using standardized office BP measurement (2B).

[C8] OTHER RETRIEVED GUIDELINE TEXT (not checked against this patient; use only as background): [KDIGO 2024 PP3.4.3, p.43] In children with CKD, when ABPM is not available, it is reasonable to target manual auscultatory office SBP, obtained in a protocol-driven standardized setting, of 50th–75th percentile for age, sex, and height unless achieving this target is limited by signs or symptoms of hypotension.

REFERENCE:
Lower 24-hour MAP by ABPM to the 50th percentile or below for age, sex and height (R3.4.2); if ABPM is not available, target office SBP at the 50th–75th percentile (PP3.4.3).

ANSWER:
Based on the KDIGO 2024 guidelines, the blood pressure target for a 10-year-old with CKD should be based on ambulatory blood pressure monitoring (ABPM). Specifically, the target is to achieve a 24-hour mean arterial pressure (MAP) by ABPM that is at or below the 50th percentile for age, sex, and height (2C). If ABPM is not available, it is reasonable to target a manual auscultatory office systolic blood pressure (SBP) of 50th to 75th percentile for age, sex, and height, unless achieving this target is limited by signs or symptoms of hypotension. If ABPM is available, this should be the preferred method for monitoring blood pressure.

---

### R024
QUESTION:
Does KDIGO 2024 support PCSK-9 inhibitors in people with CKD?

CONTEXT (12 items):
[C1] WOULD APPLY DEPENDING ON UNKNOWN FACTS: [KDIGO 2024 R3.15.1.2] grade 1B, p.47: start / offer: a statin
met: age_group = adult ✓
text: In adults aged ≥50 years with CKD and eGFR ≥60 ml/min per 1.73 m² (GFR categories G1–G2), we recommend treatment with a statin (1B).
applies only if: age ≥ 50.0 years AND eGFR ≥ 60.0 mL/min/1.73m² AND ckd_g_category in ['G1', 'G2'] (not known for this patient)

[C2] WOULD APPLY DEPENDING ON UNKNOWN FACTS: [KDIGO 2024 R3.15.1.3] grade 2A, p.47: start / offer: a statin
met: age_group = adult ✓; dialysis = False ✓; kidney_transplant = False ✓
text: In adults aged 18–49 years with CKD but not treated with chronic dialysis or kidney transplantation, we suggest statin treatment in people with one or more of the following (2A): • known coronary disease (myocardial infarction or coronary revascularization), • diabetes mellitus, • prior ischemic stroke, or • estimated 10-year incidence of coronary death or nonfatal myocardial infarction >10%.
applies only if: age between 18.0–49.0 years AND ischemic_cvd = True (not known for this patient)

[C3] WOULD APPLY DEPENDING ON UNKNOWN FACTS: [KDIGO 2024 PP3.15.1.3] grade n/a, p.47: start / offer: a statin (lower (<10%) estimated 10-year incidence of coronary death or nonfatal MI may be appropriate threshold)
met: age_group = adult ✓
text: In adults with CKD aged 18–49, a lower (i.e., <10%) estimated 10-year incidence of coronary death or nonfatal myocardial infarction may also be appropriate thresholds for initiation of statin-based therapy.
applies only if: age between 18.0–49.0 years AND cv_risk_10yr < 10.0 % (not known for this patient)

[C4] WOULD APPLY DEPENDING ON UNKNOWN FACTS: [KDIGO 2024 R3.15.1.1] grade 1A, p.47: start / offer: a statin (statin or statin/ezetimibe combination)
met: dialysis = False ✓; kidney_transplant = False ✓
text: In adults aged ≥50 years with eGFR <60 ml/min per 1.73 m² but not treated with chronic dialysis or kidney transplantation (GFR categories G3a–G5), we recommend treatment with a statin or statin/ezetimibe combination (1A).
applies only if: age ≥ 50.0 years AND eGFR < 60.0 mL/min/1.73m² (not known for this patient)

[C5] APPLIES ONLY IF (a condition that cannot be checked from the facts): [KDIGO 2024 PP3.15.1.2] grade n/a, p.47: start / offer: a statin (choose statin-based regimens to maximize absolute reduction in LDL cholesterol)
met: applies to everyone with CKD
text: In people with CKD, choose statin-based regimens to maximize the absolute reduction in lowdensity lipoprotein (LDL) cholesterol to achieve the largest treatment benefits.
only if: lipid-lowering therapy is indicated (choice of regimen: statin-based)

[C6] ASSUMPTIONS: dialysis = False (assumed: exclusion in KDIGO 2024 R3.15.1.3 (2A), p.47 not mentioned); kidney_transplant = False (assumed: exclusion in KDIGO 2024 R3.15.1.3 (2A), p.47 not mentioned)

[C7] WHY (guideline rationale): [KDIGO 2024 rationale, p.118] Data suggest the underuse of proven effective treatment in people with CKD presenting with acute coronary syndrome.663 Prevention of ASCVD should consider pharmaceutical, dietary, and lifestyle intervention, which target traditional cardiovascular risk factors (e.g., BP and dyslipidemias), as well as CKD-MBD, which accelerates vascular calcification resulting in both vascular intima (resulting in increased amounts of calcium in atherosclerotic plaques664) and vascular media calcification (leading to increased vascular stiffness).604 recommendations on when to initiate such therapies set out in the KDIGO Clinical Practice Guideline for Lipid Management in Chronic Kidney Disease.19 The Work Gr

[C8] WHY (guideline rationale): [KDIGO 2024 rationale, p.120] The Work Group deems it appropriate to consider lower thresholds for the initiation of statin-based therapy in adults with CKD than suggested in the KDIGO 2013 reduction in LDL cholesterol trend 0.76 (0.73−0.79) eGFR ≥60 m /min per 1.73 m² eGFR 45 to <60 m /min per 1.73 m² eGFR 30 to <45 m /min per 1.73 m² eGFR <30 m /min per 1.73 m² not on dialysis 0.75 (0.73−0.78) Number of events (% per annum) intensive regimen intensive regimen eGFR ≥60 m min per 1.73 m² eGFR 45 to <60 m /min per 1.73 m² eGFR 30 to <45 m /min per 1.73 m² eGFR <30 m /min per 1.73 m² not on dialysis eGFR ≥60 m /min per 1.73 m² eGFR 45 to <60 m /min per 1.73 m² eGF 30 to <45 m /min per 1.73 m² eGFR <30 m min per 1.73 m² not

[C9] WHY (guideline rationale): [KDIGO 2024 rationale, p.118] specific interventions to modify risk Prevalence and diagnosis. People with CKD are at increased risk of CVD,654,655 a key feature of which is structural heart disease, heart failure, and sudden death.656–658 Increased risk of atherosclerotic disease also accompanies CKD.654 These risks increase progressively as eGFR declines (Figure 3612).4 Risk of death from CVD exceeds the risk of progression to kidney failure for the majority of people with CKD. The diagnosis of cardiac disease can be more complex and challenging in CKD, with many standard tests needing careful ACR (mg/g) eGFRcr eGFRcr Cardiovascular mortality: 76 cohorts Figure 36 | Risk of all-cause and cardiovascular mortality by esti

[C10] WHY (guideline rationale): [KDIGO 2024 rationale, p.118] In addition, a strain pattern may mask diagnostic ST depression, and acute coronary syndrome is less likely to present with classical ischemic symptoms and electrocardiographic changes than in the general population, instead often manifesting as heart failure symptoms or syncope.659,660 In people with GFR <60 ml/min per 1.73 m² (GFR categories G3a–G5), KDIGO has previously recommended that serum concentrations of troponin be interpreted with caution with respect to diagnosis of acute coronary syndrome.1 More sensitive troponin assays maintain high diagnostic accuracy in people with CKD, but higher assay-specific optimal cutoff levels may be considered.661 Regardless of assay, careful attenti

[C11] OTHER RETRIEVED GUIDELINE TEXT (not checked against this patient; use only as background): [KDIGO 2024 PP3.15.1.4, p.47] Consider prescribing proprotein convertase subtilisin/kexin type 9 (PCSK-9) inhibitors to people with CKD who have an indication for their use. Dietary approaches.

[C12] OTHER RETRIEVED GUIDELINE TEXT (not checked against this patient; use only as background): [KDIGO 2024 PP3.6.7, p.44] Continue ACEi or ARB in people with CKD even when the eGFR falls below 30 ml/min per 1.73 m².

REFERENCE:
Yes: consider prescribing PCSK-9 inhibitors to people with CKD who have an indication for their use (practice point).

ANSWER:
The evidence provided does not directly address the use of PCSK-9 inhibitors in people with CKD. The guideline text suggests considering PCSK-9 inhibitors for people with CKD who have an indication for their use, but it does not provide specific recommendations for initiating or offering these inhibitors. The guidelines focus more on statin therapy and do not provide detailed guidance on PCSK-9 inhibitors.

---

### R025
QUESTION:
A patient on an ACE inhibitor now has an eGFR of 24 ml/min/1.73 m². Should the ACE inhibitor be stopped?

CONTEXT (6 items):
[C1] KDIGO 2024 | 3.6 Renin-angiotensin system inhibitors
In a recent STOP-ACEi trial of 411 participants with mean eGFR of 13 ml/min per 1.73 m², a policy of discontinuing RASi in CKD G4–G5 did not result in any kidney or cardiovascular benefits.507 Two observational studies have also found that associations suggesting outcomes were worse among participants who stopped RASi after reaching an Monitor serum creatinine and potassium (within 2–4 weeks after starting or changing dose) in eGFR intake • Consider: (e.g., diuretics, NSAIDs) in eGFR or continue on maximally tolerated dose if mitigation strategies ineffective Figure 21 | Algorithm for monitoring of potassium and estimated glomerular filtration rate (eGFR) after the initiation of reninangiotensin system inhibitors. ACEi, angiotensin-converting enzyme inhibitor; AKI, acute kidney injury; ARB, angiotensin II receptor blocker; NSAID, nonsteroidal anti-inflammatory drug. Modified from Kidney Disease: Improving Global Outcomes Diabetes Work Group. KDIGO 2022 Kidney Disease Improving Global Outcomes. Published by Elsevier Inc. on behalf of the International Society of Nephrology. This is an open eGFR <30 ml/min per 1.73 m², compared with those who continue.508,509 In addition, a recent individual patient level data meta-analysis demonstrated a benefit in delaying KRT in patients with eGFR <30 ml/min per 1.73 m².510

[C2] NICE NG203 1.1.5 | 1.1 Investigations for chronic kidney disease
Clinical laboratories should report eGFR either as a whole number if it is 90 ml/ min/1.73 m² or less, or as 'greater than 90 ml/min/1.73 m²'.

[C3] KDIGO 2024 PP3.6.7 | 3.6 Renin-angiotensin system inhibitors
Continue ACEi or ARB in people with CKD even when the eGFR falls below 30 ml/min per 1.73 m².

[C4] KDIGO 2024 PP3.6.5 | 3.6 Renin-angiotensin system inhibitors
Consider reducing the dose or discontinuing ACEi or ARB in the setting of either symptomatic hypotension or uncontrolled hyperkalemia despite medical treatment, or to reduce uremic symptoms while treating kidney failure (estimated glomerular filtration rate [eGFR] <15 ml/min per 1.73 m²).

[C5] ADA 2025 | Interventions > Blood pressure, ACE inhibitors and ARBs
Note that in all clinical trials demonstrating efficacy of ACE inhibitors and ARBs in slowing kidney disease progression, the maximum tolerated doses were used— not very low doses that do not provide benefit. Moreover, there are now studies demonstrating outcome benefits on both mortality and slowed CKD progression in people with diabetes who have an eGFR <30 mL/min/1.73 m² (80). Additionally, when increases in serum creatinine reach 30% without associated hyperkalemia, RAS blockade should be continued (36,81). Two recent large retrospective analyses provide additional support for the aggressive use of ACE inhibitors and ARBs in individuals with CKD. Ku et al. (82) reviewed 17 trials that included 11,800 individuals with CKD (defined as eGFR <60 mL/min/1.73 m² ); 82% had diabetes. The authors reported that a <13% decline in eGFR over a 3-month period or a <21% decline in a 1-month period was associated with better long-term kidney outcomes. Hattori et al. (83) evaluated 6,065 participants between 2005 and 2021 (approximately 40% had diabetes) with eGFR ranging from 10 to 60 mL/min/1.73 m² who had ACE inhibitors or ARBs stopped (usually due to hyperkalemia or AKI) and found that those who restarted the ACE inhibitor or ARB had better long-term kidney outcomes and lower mortality (there was no significant difference in hyperkalemia in those who restarted ACE in-hibitors or ARBs).

[C6] NICE NG203 1.6.20 | 1.6 Pharmacotherapy
If there is a decrease in eGFR or increase in serum creatinine after starting or increasing the dose of renin–angiotensin system antagonists, but it is less than 25% (eGFR) or 30% (serum creatinine) of baseline, repeat the test in 1 to 2 weeks. Do not modify the renin–angiotensin system antagonist dose if the change in eGFR is less than 25% or the change in serum creatinine is less than 30%.

REFERENCE:
No hyperkalaemia: No; continue the ACE inhibitor even though eGFR is below 30 (KDIGO PP3.6.7). | Hyperkalaemia preventing RAS antagonist use: Assess for and treat other factors that promote hyperkalaemia, and recheck serum potassium (NICE 1.6.16), rather than simply stopping.

ANSWER:
Based on the guidelines, the ACE inhibitor should not be stopped in this case. The KDIGO 2024 guidelines recommend continuing ACEi or ARB in people with CKD even when the eGFR falls below 30 ml/min per 1.73 m² [KDIGO 2024 PP3.6.7]. Additionally, NICE NG203 suggests not modifying the renin–angiotensin system antagonist dose if the change in eGFR is less than 25% [NICE NG203 1.6.20]. The eGFR has decreased from a higher value to 24 ml/min/1.73 m², which is a 24% decrease, less than the 25% threshold for modification suggested by NICE. Therefore, the ACE inhibitor should be continued, and the patient should be monitored for any signs of hypotension or hyperkalemia.
