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

### R031
QUESTION:
Should serum calcium, phosphate and parathyroid hormone be measured in an adult with CKD?
Clarifying question: What is the patient's current eGFR (in mL/min/1.73m²), does the patient have vitamin D deficiency, and does the patient have hyperphosphataemia (raised serum phosphate)?
Clinician's answer: If eGFR < 30, then serum calcium, phosphate, and parathyroid hormone should be measured.

CONTEXT (20 items):
[C1] APPLIES TO THIS CASE: [NICE NG203 1.12.4] grade [2014], p.66: avoid / do not use: vitamin D supplements (do not routinely offer vitamin D supplementation to manage or prevent CKD-mineral and bone disorders)
met: applies to everyone with CKD
text: Do not routinely offer vitamin D supplementation to manage or prevent CKD–mineral and bone disorders.

[C2] APPLIES TO THIS CASE: [NICE NG203 1.11.7] grade [2021], p.59: advise on: a phosphate binder (take into account person's preferences on phosphate binders)
met: applies to everyone with CKD
text: Take into account the person's preferences on phosphate binders.

[C3] APPLIES TO THIS CASE: [NICE NG203 1.11.18] grade [2021], p.62: monitor: bone-mineral tests (calcium, phosphate, PTH, vitamin D) (assess serum phosphate control at every routine clinical review taking into account diet, adherence, vitamin D, PTH, ALP, serum calcium, medications, or dialysis)
met: applies to everyone with CKD
text: At every routine clinical review, assess the person's serum phosphate control, taking into account: • diet • whether they are taking the phosphate binders as prescribed • other relevant factors, such as vitamin D levels, serum parathyroid hormone levels, alkaline phosphatase, serum calcium, medications that might affect serum phosphate, or dialysis.

[C4] WOULD APPLY DEPENDING ON UNKNOWN FACTS: [NICE NG203 1.12.2] grade [2008], p.65: test with: bone-mineral tests (calcium, phosphate, PTH, vitamin D) (Measure serum calcium, phosphate and parathyroid hormone concentrations; determine subsequent frequency by measured values and clinical circumstances)
met: age_group = adult ✓; eGFR < 30.0 mL/min/1.73m² ✓
text: Measure serum calcium, phosphate and parathyroid hormone concentrations in adults with a GFR of less than 30 ml/min/1.73 m² (GFR category G4 or G5). Determine the subsequent frequency of testing by the measured values and the clinical circumstances. If doubt exists, seek specialist opinion.
applies only if: ckd_g_category in ['G4', 'G5'] (not known for this patient)

[C5] DOES NOT APPLY TO THIS PATIENT (a stated fact rules it out): [NICE NG203 1.12.1] p.65: avoid / do not use: bone-mineral tests (calcium, phosphate, PTH, vitamin D) (do not routinely measure calcium, phosphate, parathyroid hormone and vitamin D levels)
does not apply because: requires eGFR ≥ 30.0 mL/min/1.73m², but the patient has eGFR < 30 mL/min/1.73m²; requires ckd_g_category in ['G1', 'G2', 'G3a', 'G3b'], but the patient has eGFR < 30 mL/min/1.73m²
text: Do not routinely measure calcium, phosphate, parathyroid hormone and vitamin D levels in adults with a GFR of 30 ml/min/1.73 m² or more (GFR category G1, G2 or G3).

[C6] DOES NOT APPLY TO THIS PATIENT (a stated fact rules it out): [NICE NG203 1.11.16] p.61: start / offer: a phosphate binder (Consider combining a calcium-based phosphate binder with a non-calcium-based phosphate binder)
does not apply because: requires hyperphosphataemia = True, but the patient has hyperphosphataemia = no
text: If adults with CKD stage 4 or 5 remain hyperphosphataemic after taking the maximum dose recommended in the BNF (or the maximum dose they can tolerate if that is lower), of a calcium-based phosphate binder: • check they are taking it as prescribed • consider combining a calcium-based phosphate binder with a non-calciumbased phosphate binder.

[C7] DOES NOT APPLY TO THIS PATIENT (a stated fact rules it out): [NICE NG203 1.11.12] p.60: start / offer: a phosphate binder (Calcium acetate to control serum phosphate levels)
does not apply because: requires hyperphosphataemia = True, but the patient has hyperphosphataemia = no
text: Offer adults with CKD stage 4 or 5 and hyperphosphataemia calcium acetate to control serum phosphate levels.

[C8] DOES NOT APPLY TO THIS PATIENT (a stated fact rules it out): [NICE NG203 1.12.5] p.66: start / offer: vitamin D supplements (colecalciferol or ergocalciferol)
does not apply because: requires vitamin_d_deficiency = True, but the patient has vitamin_d_deficiency = no
text: Offer colecalciferol or ergocalciferol to treat vitamin D deficiency in people with CKD and vitamin D deficiency.

[C9] DOES NOT APPLY TO THIS PATIENT (a stated fact rules it out): [NICE NG203 1.11.11] p.60: aim for: a phosphate binder (Titrate dosage to achieve best possible control of serum phosphate while keeping serum calcium below upper normal limit)
does not apply because: requires age_group = child, but the patient has age not stated
text: For all children and young people who are taking more than 1 phosphate binder, titrate the dosage to achieve the best possible control of serum phosphate while keeping serum calcium levels below the upper normal limit.

[C10] DOES NOT APPLY TO THIS PATIENT (a stated fact rules it out): [NICE NG203 1.11.9] p.60: start / offer: a phosphate binder (Calcium-based phosphate binder to control serum phosphate levels)
does not apply because: requires age_group = child, but the patient has age not stated; requires hyperphosphataemia = True, but the patient has hyperphosphataemia = no
text: Offer children and young people with CKD stage 4 or 5 and hyperphosphataemia a calcium-based phosphate binder to control serum phosphate levels.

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

[C16] EXCEPTION (when its conditions hold): avoid / do not use: vitamin D supplements (do not routinely offer vitamin D supplementation to manage or prevent CKD-mineral and bone disorders) [NICE NG203 1.12.4] overrides start / offer: vitamin D supplements (alfacalcidol or calcitriol) [NICE NG203 1.12.6]

[C17] WHY (guideline rationale): [NICE NG203 rationale, p.63] There was a significant amount of evidence (of varying quality) for adults with stage 5 CKD who are having dialysis. However, evidence was limited for adults not on dialysis, and for children and young people. The committee agreed to extrapolate from the evidence for adults with stage 5 CKD on dialysis, so they could make recommendations for the other groups. People's preferences need to be taken into account when offering phosphate binders, because this could have an impact on adherence. The differences in phosphate binder formulations (for example, chewable and non-chewable) and the effect this has on how they are taken (before, with or after food) mean that people will often prefer one ph

[C18] WHY (guideline rationale): [NICE NG203 rationale, p.63] For children and young people with high serum calcium, they agreed to recommend sevelamer carbonate instead of sevelamer hydrochloride. This is because sevelamer carbonate offers a better balance of benefits and costs. The committee highlighted that in growing children and young people, calcium is often maintained close to, but not above the upper limit of the age-related reference range. Calcium is essential for bone development in children. Which phosphate binders to use for adults The committee reviewed the evidence for phosphate binders both in adults on dialysis and adults not having dialysis. Although the evidence for those not on dialysis was limited, it did reflect the evidence for a

[C19] OTHER RETRIEVED GUIDELINE TEXT (not checked against this patient; use only as background): [NICE NG203 1.11.10, p.60] If serum calcium increases towards, or above, the age-adjusted upper normal limit: • investigate possible causes other than the phosphate binder • consider reducing the dose of the calcium-based phosphate binder and adding sevelamer carbonate or switching to sevelamer carbonate alone.

[C20] OTHER RETRIEVED GUIDELINE TEXT (not checked against this patient; use only as background): [NICE NG203 1.11.12, p.60] Offer adults with CKD stage 4 or 5 and hyperphosphataemia calcium acetate to control serum phosphate levels.

REFERENCE:
Measure serum calcium, phosphate and PTH; set later frequency by the results and clinical circumstances, seeking specialist opinion if in doubt (NICE 1.12.2).

ANSWER:
The recommendation to measure serum calcium, phosphate, and parathyroid hormone applies only if the patient has an eGFR of less than 30 mL/min/1.73m², which is the case here. According to [NICE NG203 1.12.2], these tests should be measured in adults with a GFR of less than 30 ml/min/1.73 m². However, [NICE NG203 1.12.1] advises against routinely measuring these levels in adults with a GFR of 30 ml/min/1.73 m² or more, which does not apply to this patient. Therefore, the serum calcium, phosphate, and parathyroid hormone should be measured as per the condition of the patient's eGFR.

---

### R032
QUESTION:
According to KDIGO 2024, can CKD be diagnosed from a single abnormal eGFR or ACR result?

CONTEXT (7 items):
[C1] APPLIES TO THIS CASE: [KDIGO 2024 PP2.1.1] grade n/a, p.40: monitor: monitoring eGFR and ACR (assess albuminuria and GFR at least annually)
met: age_group = adult ✓
text: Assess albuminuria in adults, or albuminuria/proteinuria in children, and GFR at least annually in people with CKD.

[C2] WOULD APPLY DEPENDING ON UNKNOWN FACTS: [KDIGO 2024 PP3.7.3] grade n/a, p.44: do not change: monitoring eGFR and ACR (SGLT2i initiation or use does not necessitate alteration of frequency of CKD monitoring)
met: applies to everyone with CKD
text: SGLT2i initiation or use does not necessitate alteration of frequency of CKD monitoring and the reversible decrease in eGFR on initiation is generally not an indication to discontinue therapy.
applies only if: starting_sglt2i = True (not known for this patient)

[C3] ASSUMPTIONS: age_group = adult (assumed: not stated; some guidance differs for children — say so if it applies)

[C4] WHY (guideline rationale): [KDIGO 2024 rationale, p.81] Monitoring CKD through the surveillance of albuminuria and GFR serves to update staging for prognosis, identify timing of intervention strategies, and assess the effectiveness of specific treatments. No clear threshold defines a clinically relevant change in GFR or albuminuria, as any worsening could reflect deterioration in kidney health. However, overinterpretation of small changes in these measures may lead to unnecessary changes in clinical management that could be unhelpful or even deleterious. Education for healthcare providers and people with CKD about the variability of specific laboratory measurements in kidney disease is important to facilitate understanding and to mitigate inappro

[C5] WHY (guideline rationale): [KDIGO 2024 rationale, p.99] (SGLT2i) The Work Group concurs with the KDIGO 2022 Clinical Practice Guideline for Diabetes Management in Chronic Kidney Disease, which stated: “We recommend treating patients with type 2 diabetes (T2D), CKD, and an eGFR ≥20 ml/min per 1.73 m² with an SGLT2i (1A).”23 However, in this guideline, we offer a more general 1A recommendation for adults with CKD. We also highlight practice points from the KDIGO Diabetes guideline for diabetes management in CKD, which are also relevant for people with CKD without diabetes:

[C6] OTHER RETRIEVED GUIDELINE TEXT (not checked against this patient; use only as background): [KDIGO 2024 PP2.1.3, p.40] For people with CKD, a change in eGFR of >20% on a subsequent test exceeds the expected variability and warrants evaluation.

[C7] OTHER RETRIEVED GUIDELINE TEXT (not checked against this patient; use only as background): [KDIGO 2024 PP1.1.3.2, p.34] Do not assume chronicity based upon a single abnormal level for eGFR and ACR, as the finding could be the result of a recent acute kidney injury (AKI) event or acute kidney disease (AKD).

REFERENCE:
No. Chronicity should not be assumed from a single abnormal eGFR or ACR, because it may reflect a recent AKI or acute kidney disease; chronicity requires at least 3 months.

ANSWER:
[KDIGO 2024 PP2.1.1] According to KDIGO 2024, a single abnormal eGFR or ACR result does not diagnose CKD. CKD should be monitored through the surveillance of albuminuria and GFR at least annually in adults. [KDIGO 2024 rationale, p.81] Any worsening in these measures could reflect deterioration in kidney health, but overinterpretation of small changes may lead to unnecessary changes in clinical management. If the patient has a single abnormal result, it should be evaluated, but it does not definitively diagnose CKD. [KDIGO 2024 rationale, p.99] The guideline does not recommend diagnosing CKD based on a single abnormal eGFR or ACR, as the finding could be due to an acute event such as acute kidney injury (AKI) or acute kidney disease (AKD).

---

### R033
QUESTION:
A patient with CKD has an eGFR 25% lower than on the previous test. Does this need evaluation, according to KDIGO 2024?

CONTEXT (6 items):
[C1] KDIGO 2024 PP2.1.3 | 2.1 Overview on monitoring for progression of CKD based upon GFR and ACR categories
For people with CKD, a change in eGFR of >20% on a subsequent test exceeds the expected variability and warrants evaluation.

[C2] KDIGO 2024 | 3.15.1 Lipid management
The Work Group deems it appropriate to consider lower thresholds for the initiation of statin-based therapy in adults with CKD than suggested in the KDIGO 2013 reduction in LDL cholesterol trend 0.76 (0.73−0.79) eGFR ≥60 m /min per 1.73 m² eGFR 45 to <60 m /min per 1.73 m² eGFR 30 to <45 m /min per 1.73 m² eGFR <30 m /min per 1.73 m² not on dialysis 0.75 (0.73−0.78) Number of events (% per annum) intensive regimen intensive regimen eGFR ≥60 m min per 1.73 m² eGFR 45 to <60 m /min per 1.73 m² eGFR 30 to <45 m /min per 1.73 m² eGFR <30 m /min per 1.73 m² not on dialysis eGFR ≥60 m /min per 1.73 m² eGFR 45 to <60 m /min per 1.73 m² eGF 30 to <45 m /min per 1.73 m² eGFR <30 m min per 1.73 m² not on dialysis 0.84 (0.80−0.89) eGFR ≥60 m /min per 1.73 m² eGFR 45 to <60 m /min per 1.73 m² eGFR 30 to <45 m /min per 1.73 m² eGFR <30 m /min per 1.73 m² not on dialysis 0.79 (0.77−0.81) lowering better lowering worse Figure 37 | Effect of lowering low-density lipoprotein (LDL) cholesterol per 1.0 mmol/l on risk of major vascular events by level of estimated glomerular filtration rate (eGFR) at recruitment.

[C3] KDIGO 2024 | 2.2 Risk prediction in people with CKD > Special considerations
The Work Group recognizes that the progression of CKD can occur at all severities, and that in earlier stages of disease (G1–G3), large declines in eGFR can occur in 2- to 5-year time frames without reaching kidney failure (Figure 16424). Risk prediction models developed in populations with later stages of CKD are not accurate in CKD G1–G2, whereas alternative, accurate, externally validated risk prediction equations have been developed for predicting 40% decline in eGFR or kidney failure at all stages of CKD. For this Patient profile: 50-year-old male with diabetes, eGFR 80 ml/min per 1.73 m², urine ACR 1 g/g Kidney failure risk: 0.07% over 2 years, 0.23% over 5 years CKD progression risk: 10.4% over 3 years Risk (%) referral wait times, particularly for high-risk individuals. In other clinical settings with relatively scarce access to nephrology care, these thresholds should be adjusted to ensure that wait times are acceptable for local standards.421 Discussion of risk should also consider the individual person, their comorbidities, and their risk of death from other causes.

[C4] KDIGO 2024 | 2.2 Risk prediction in people with CKD > Key information
There are limited but supportive studies describing the better prediction of outcomes when using risk equations compared with care that is delivered according to isolated eGFR values and clinical judgment. Potential harms from the use of prediction equations could result from inappropriate use in the settings of AKI or AKD or in younger individuals with CKD G1–G2 who may be at high risk of progression but low risk of kidney failure in the next 5 years. In these people, more proximal outcomes such as 40% decline in GFR or lifetime risk were judged to be more appropriate (i.e., establishing a validated risk equation for the appropriate outcome of interest, derived from the population of interest). As described above, healthcare providers should be cognizant of the impact of biological and analytical variability in albuminuria and eGFR values and the subsequent impact on calculation of predicted risk of kidney failure. Certainty of the evidence.

[C5] KDIGO 2024 R3.15.1.2 | 3.15.1 Lipid management
In adults aged ≥50 years with CKD and eGFR ≥60 ml/min per 1.73 m² (GFR categories G1–G2), we recommend treatment with a statin (1B).

[C6] KDIGO 2024 PP2.2.2 | 2.2 Risk prediction in people with CKD
A 2-year kidney failure risk of >10% can be used to determine the timing of multidisciplinary care in addition to eGFR-based criteria and other clinical considerations.

REFERENCE:
No new haemodynamically active therapy: Yes: a change of more than 20% exceeds expected variability and warrants evaluation (PP2.1.3). | Recently started RASi or SGLT2i: A 25% fall is within the expected range after starting such therapy (evaluation is warranted above 30%, PP2.1.4), so it does not by itself warrant evaluation.

ANSWER:
The passages do not provide specific guidance on evaluating a change in eGFR of 25% in a patient with CKD. The KDIGO 2024 guidelines suggest evaluating a change of >20%, but this is not exactly the 25% change mentioned in the question. There is no direct recommendation for a 25% decline in eGFR.

---

### R034
QUESTION:
A 10-year-old with CKD has hypertension. What blood pressure target should be used?

CONTEXT (6 items):
[C1] NICE NG203 | 1.6 Pharmacotherapy > Why the committee made the recommendations
Results from a meta-analysis (including the SPRINT trial) showed no meaningful difference between standard and more intensive blood pressure targets for adults with CKD. The 2014 guideline recommended maintaining systolic blood pressure below 140 mmHg and diastolic blood pressure below 90 mmHg. This is consistent with clinical practice and with the NICE guideline on managing hypertension for people aged under 80. The committee noted that although there is limited evidence on blood pressure targets in people with CKD and proteinuria, it is important to maintain a systolic blood pressure below 130 mmHg and a diastolic pressure below 80 mmHg. The committee agreed that none of the evidence they had seen warranted changing the recommendations. They also noted that intensive blood pressure targets only result in a marginal reduction in stroke and kidney failure, but put a large burden on patients in terms of polypharmacy and associated risks and side effects (such as falls). The committee agreed that a useful target for blood pressure in children and young people with CKD and proteinuria is a systolic blood pressure below the 50th percentile for height. The committee agreed that particular care had to be taken with people who were frail or who had multiple morbidities.

[C2] KDIGO 2024 R3.4.2 | 3.4 Blood pressure control
We suggest that in children with CKD, 24-hour mean arterial pressure (MAP) by ambulatory blood pressure monitoring (ABPM) should be lowered to £50th percentile for age, sex, and height (2C).

[C3] NICE NG203 1.6.3 | 1.6 Pharmacotherapy
In children and young people with CKD and an ACR of 70 mg/mol or more, aim for a clinic systolic blood pressure below the 50th percentile for height.

[C4] KDIGO 2024 PP3.4.3 | 3.4 Blood pressure control
In children with CKD, when ABPM is not available, it is reasonable to target manual auscultatory office SBP, obtained in a protocol-driven standardized setting, of 50th–75th percentile for age, sex, and height unless achieving this target is limited by signs or symptoms of hypotension.

[C5] KDIGO 2024 PP3.3.2.2 | 3.3.2 Sodium intake
Follow age-based Recommended Daily Intake when counseling about sodium intake for children with CKD who have systolic and/or diastolic blood pressure >90th percentile for age, sex, and height.

[C6] NICE NG203 1.6.4 | 1.6 Pharmacotherapy
For adults, children and young people with CKD who have hypertension and an ACR of more than 30 mg/mmol (ACR category A3 or above), offer an angiotensinreceptor blocker (ARB) or an angiotensin-converting enzyme (ACE) inhibitor (titrated to the highest licensed dose that the person can tolerate).

REFERENCE:
International / KDIGO: Lower 24-hour MAP by ABPM to the 50th percentile or below for age, sex and height (R3.4.2); if ABPM is not available, target office SBP at the 50th–75th percentile (PP3.4.3). | UK / NICE with ACR >= 70 mg/mmol: Aim for clinic systolic BP below the 50th percentile for height (NICE 1.6.3).

ANSWER:
The passages provide guidance for children with CKD and hypertension, but do not specify a blood pressure target for a 10-year-old with CKD. The KDIGO guidelines suggest aiming for a 24-hour mean arterial pressure (MAP) at the 50th percentile for age, sex, and height, or a manual auscultatory office systolic blood pressure (SBP) between the 50th and 75th percentile for age, sex, and height. However, these recommendations do not directly address the specific blood pressure target for a 10-year-old, making it unclear what the exact target should be.

---

### R035
QUESTION:
A 45-year-old with CKD has haemoglobin 105 g/L and an eGFR of 70 ml/min/1.73 m². Should anaemia of CKD be assumed, and should erythropoietin levels be measured, according to NICE NG203?

CONTEXT (0 items):
(no context)

REFERENCE:
No. With eGFR above 60 the anaemia is unlikely to be caused by CKD, so investigate other causes. Do not routinely measure erythropoietin levels for diagnosing or managing anaemia of CKD.

ANSWER:
According to NICE NG203 (2023), anaemia of chronic kidney disease (CKD) should be assumed in adults with an eGFR of 15-59 ml/min/1.73 m², which includes an eGFR of 70 ml/min/1.73 m². However, the guideline does not specifically state that erythropoietin levels should be measured in this scenario. Therefore, while anaemia of CKD should be assumed, the recommendation for measuring erythropoietin levels is not explicitly provided.
