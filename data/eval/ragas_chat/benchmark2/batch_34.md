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

### R166
QUESTION:
Should serum calcium, phosphate and parathyroid hormone be measured in an adult with CKD?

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
met: age_group = adult ✓
text: Measure serum calcium, phosphate and parathyroid hormone concentrations in adults with a GFR of less than 30 ml/min/1.73 m² (GFR category G4 or G5). Determine the subsequent frequency of testing by the measured values and the clinical circumstances. If doubt exists, seek specialist opinion.
applies only if: eGFR < 30.0 mL/min/1.73m² AND ckd_g_category in ['G4', 'G5'] (not known for this patient)

[C5] WOULD APPLY DEPENDING ON UNKNOWN FACTS: [NICE NG203 1.12.5] grade [2014], p.66: start / offer: vitamin D supplements (colecalciferol or ergocalciferol)
met: applies to everyone with CKD
text: Offer colecalciferol or ergocalciferol to treat vitamin D deficiency in people with CKD and vitamin D deficiency.
applies only if: vitamin_d_deficiency = True (not known for this patient)

[C6] WOULD APPLY DEPENDING ON UNKNOWN FACTS: [NICE NG203 1.11.12] grade [2021], p.60: start / offer: a phosphate binder (Calcium acetate to control serum phosphate levels)
met: age_group = adult ✓
text: Offer adults with CKD stage 4 or 5 and hyperphosphataemia calcium acetate to control serum phosphate levels.
applies only if: ckd_g_category in ['G4', 'G5'] AND hyperphosphataemia = True (not known for this patient)

[C7] DOES NOT APPLY TO THIS PATIENT (a stated fact rules it out): [NICE NG203 1.11.11] p.60: aim for: a phosphate binder (Titrate dosage to achieve best possible control of serum phosphate while keeping serum calcium below upper normal limit)
does not apply because: requires age_group = child, but the patient has age not stated
text: For all children and young people who are taking more than 1 phosphate binder, titrate the dosage to achieve the best possible control of serum phosphate while keeping serum calcium levels below the upper normal limit.

[C8] DOES NOT APPLY TO THIS PATIENT (a stated fact rules it out): [NICE NG203 1.11.9] p.60: start / offer: a phosphate binder (Calcium-based phosphate binder to control serum phosphate levels)
does not apply because: requires age_group = child, but the patient has age not stated
text: Offer children and young people with CKD stage 4 or 5 and hyperphosphataemia a calcium-based phosphate binder to control serum phosphate levels.

[C9] APPLIES ONLY IF (a condition that cannot be checked from the facts): [NICE NG203 1.11.8] grade [2021], p.60: start / offer: a phosphate binder (Consider switching to the next recommended phosphate binder if having problems taking the first one)
met: applies to everyone with CKD
text: If the person has problems taking the first phosphate binder offered, consider switching to the next recommended one (see recommendations 1.11.9 to 1.11.15).
only if: problems taking the first phosphate binder offered

[C10] APPLIES ONLY IF (a condition that cannot be checked from the facts): [NICE NG203 1.11.10] grade [2021], p.60: reduce the dose of: a phosphate binder (Consider reducing dose of calcium-based phosphate binder and adding sevelamer carbonate, or switching to sevelamer carbonate alone)
met: applies to everyone with CKD
text: If serum calcium increases towards, or above, the age-adjusted upper normal limit: • investigate possible causes other than the phosphate binder • consider reducing the dose of the calcium-based phosphate binder and adding sevelamer carbonate or switching to sevelamer carbonate alone.
only if: serum calcium increasing towards or above age-adjusted upper normal limit; on calcium-based phosphate binder

[C11] APPLIES ONLY IF (a condition that cannot be checked from the facts): [NICE NG203 1.11.14] grade [2021], p.61: start / offer: a phosphate binder (Consider calcium carbonate if calcium acetate and sevelamer carbonate cannot be used and a calcium-based binder is needed)
met: applies to everyone with CKD
text: If calcium acetate and sevelamer carbonate cannot be used, consider: • sucroferric oxyhydroxide, for adults on dialysis if a calcium-based phosphate binder is not needed or • calcium carbonate, if a calcium-based phosphate binder is needed. In August 2021, this was an off-label use of these phosphate binders in people not on dialysis. See NICE's information on prescribing medicines.
only if: calcium acetate and sevelamer carbonate cannot be used; calcium-based phosphate binder needed

[C12] APPLIES ONLY IF (a condition that cannot be checked from the facts): [NICE NG203 1.12.7] grade [2014], p.66: monitor: bone-mineral tests (calcium, phosphate, PTH, vitamin D) (serum calcium and phosphate concentrations)
met: age_group = adult ✓
text: Monitor serum calcium and phosphate concentrations in people receiving alfacalcidol or calcitriol supplements.
only if: receiving alfacalcidol or calcitriol supplements

[C13] APPLIES ONLY IF (a condition that cannot be checked from the facts): [NICE NG203 1.11.13] grade [2021], p.61: start / offer: a phosphate binder (Sevelamer carbonate if calcium acetate is not indicated (e.g. hypercalcaemia or low PTH) or not tolerated)
met: applies to everyone with CKD
text: Offer sevelamer carbonate if calcium acetate is not indicated (for example, because of hypercalcaemia or low serum parathyroid hormone levels) or not tolerated.
only if: calcium acetate not indicated or not tolerated

[C14] EXCEPTION (when its conditions hold): avoid / do not use: vitamin D supplements (do not routinely offer vitamin D supplementation to manage or prevent CKD-mineral and bone disorders) [NICE NG203 1.12.4] overrides start / offer: vitamin D supplements (colecalciferol or ergocalciferol) [NICE NG203 1.12.5]; start / offer: vitamin D supplements (alfacalcidol or calcitriol) [NICE NG203 1.12.6]

[C15] CAVEATS: avoid / do not use: bone-mineral tests (calcium, phosphate, PTH, vitamin D) (do not routinely measure calcium, phosphate, parathyroid hormone and vitamin D levels) if eGFR ≥ 30.0 mL/min/1.73m² and ckd_g_category in ['G1', 'G2', 'G3a', 'G3b'] — NICE NG203 1.12.1 ([2008]), p.65

[C16] WHY (guideline rationale): [NICE NG203 rationale, p.63] There was a significant amount of evidence (of varying quality) for adults with stage 5 CKD who are having dialysis. However, evidence was limited for adults not on dialysis, and for children and young people. The committee agreed to extrapolate from the evidence for adults with stage 5 CKD on dialysis, so they could make recommendations for the other groups. People's preferences need to be taken into account when offering phosphate binders, because this could have an impact on adherence. The differences in phosphate binder formulations (for example, chewable and non-chewable) and the effect this has on how they are taken (before, with or after food) mean that people will often prefer one ph

[C17] WHY (guideline rationale): [NICE NG203 rationale, p.63] For children and young people with high serum calcium, they agreed to recommend sevelamer carbonate instead of sevelamer hydrochloride. This is because sevelamer carbonate offers a better balance of benefits and costs. The committee highlighted that in growing children and young people, calcium is often maintained close to, but not above the upper limit of the age-related reference range. Calcium is essential for bone development in children. Which phosphate binders to use for adults The committee reviewed the evidence for phosphate binders both in adults on dialysis and adults not having dialysis. Although the evidence for those not on dialysis was limited, it did reflect the evidence for a

[C18] WHY (guideline rationale): [NICE NG203 rationale, p.63] Therefore, before offering phosphate binders it is important to provide dietary advice and ensure people are on the dialysis regime that works best for them. The committee made a recommendation for research to address the lack of evidence in adults not on dialysis. Full details of the evidence and the committee's discussion are in evidence review L: use of phosphate binders.

[C19] OTHER RETRIEVED GUIDELINE TEXT (not checked against this patient; use only as background): [NICE NG203 1.12.1, p.65] Do not routinely measure calcium, phosphate, parathyroid hormone and vitamin D levels in adults with a GFR of 30 ml/min/1.73 m² or more (GFR category G1, G2 or G3).

[C20] OTHER RETRIEVED GUIDELINE TEXT (not checked against this patient; use only as background): [NICE NG203 1.12.7, p.66] Monitor serum calcium and phosphate concentrations in people receiving alfacalcidol or calcitriol supplements.

REFERENCE:
eGFR >= 30: Do not routinely measure calcium, phosphate, PTH or vitamin D (NICE 1.12.1). | eGFR < 30: Measure serum calcium, phosphate and PTH; set later frequency by the results and clinical circumstances, seeking specialist opinion if in doubt (NICE 1.12.2).

ANSWER:
[NICE NG203 1.12.4] advises against routinely measuring serum calcium, phosphate, and parathyroid hormone in adults with CKD unless there is a specific indication, such as vitamin D deficiency. However, [NICE NG203 1.12.2] recommends measuring these levels in adults with an eGFR < 30 mL/min/1.73m² and CKD G4 or G5. Since the patient's eGFR is not provided, if the eGFR is < 30 mL/min/1.73m² and the patient is in CKD G4 or G5, these tests should be measured. If the eGFR is ≥ 30 mL/min/1.73m², these tests are not routinely recommended. The decision should also consider the patient's preferences and clinical circumstances, as advised by [NICE NG203 1.11.7] and [NICE NG203 1.11.18].

---

### R167
QUESTION:
Is a creatinine-based eGFR adequate for dosing a renally cleared drug in a patient with CKD G3a?
Clarifying question: Does the patient have diabetes, and if so which type (options: none, T1, T2)?
Clinician's answer: For this patient: Ordinary drug, eGFRcr reliable.

CONTEXT (25 items):
[C1] APPLIES TO THIS CASE: [KDIGO 2024 R1.4.1] grade 2C, p.40: test with: creatinine-based eGFR (point-of-care testing (POCT) for creatinine where access to laboratory is limited or POCT facilitates clinical pathway)
met: applies to everyone with CKD
text: We suggest that point-of-care testing (POCT) may be used for creatinine and urine albumin measurement where access to a laboratory is limited or providing a test at the point-of-care facilitates the clinical pathway (2C).

[C2] APPLIES TO THIS CASE: [NICE NG203 1.3.2] grade [2021], p.18: monitor: creatinine-based eGFR (use table 2 minimum frequency, tailored by underlying cause, rate of eGFR decline or ACR rise, comorbidities, treatment changes, intercurrent illness, or conservative management)
met: applies to everyone with CKD
text: Use table 2 to guide the minimum frequency of eGFRcreatinine monitoring, but tailor it according to: • the underlying cause of CKD • the rate of decline in eGFR or increase in ACR (but be aware that CKD progression is often non-linear) • other risk factors, including heart failure, diabetes and hypertension • changes to their treatment (such as renin–angiotensin–aldosterone system [RAAS] antagonists, NSAIDs and diuretics) • intercurrent illness (for example acute kidney injury) • whether they ha

[C3] APPLIES TO THIS CASE: [KDIGO 2024 PP1.1.1.2] grade n/a, p.34: test with: creatinine-based eGFR (repeat following incidental detection of low eGFR)
met: applies to everyone with CKD
text: Following incidental detection of elevated urinary albumin-to-creatinine ratio (ACR), hematuria, or low estimated GFR (eGFR), repeat tests to confirm presence of CKD.

[C4] APPLIES TO THIS CASE: [NICE NG203 1.3.6] grade [2008, amended 2014], p.21: monitor: creatinine-based eGFR (extrapolate current rate of GFR decline when assessing progression and planning interventions, particularly if lifetime KRT may be needed)
met: applies to everyone with CKD
text: When assessing CKD progression, extrapolate the current rate of decline of GFR and take this into account when planning intervention strategies, particularly if it suggests that the person might need renal replacement therapy in their lifetime.

[C5] APPLIES TO THIS CASE: [KDIGO 2024 PP4.2.2] grade n/a, p.49: test with: creatinine-based eGFR (validated eGFR equations using SCr are appropriate for drug dosing in most people and clinical settings)
met: applies to everyone with CKD
text: For most people and clinical settings, validated eGFR equations using SCr are appropriate for drug dosing.

[C6] APPLIES TO THIS CASE: [KDIGO 2024 R1.2.4.1] grade 1D, p.39: test with: creatinine-based eGFR (use validated GFR estimating equation rather than serum filtration markers alone)
met: applies to everyone with CKD
text: We recommend using a validated GFR estimating equation to derive GFR from serum filtration markers (eGFR) rather than relying on the serum filtration markers alone (1D).

[C7] APPLIES TO THIS CASE: [KDIGO 2024 PP1.2.2.1] grade n/a, p.36: test with: creatinine-based eGFR (use SCr and an estimating equation for initial assessment of GFR (eGFRcr))
met: applies to everyone with CKD
text: Use serum creatinine (SCr) and an estimating equation for initial assessment of GFR (Figure 11). Initial test – eGFRcr*

[C8] APPLIES TO THIS CASE: [NICE NG203 1.3.4] grade [2008, amended 2014], p.21: monitor: creatinine-based eGFR (obtain a minimum of 3 GFR estimations over a period of not less than 90 days to identify rate of CKD progression)
met: applies to everyone with CKD
text: Take the following steps to identify the rate of progression of CKD: • Obtain a minimum of 3 GFR estimations over a period of not less than 90 days. • In adults with a new finding of reduced GFR, repeat the GFR within 2 weeks to exclude causes of acute deterioration of GFR. For example, acute kidney injury or starting renin–angiotensin system antagonist therapy.

[C9] WOULD APPLY DEPENDING ON UNKNOWN FACTS: [NICE NG203 1.1.21] grade [2021], p.13: test with: creatinine-based eGFR (offer testing for CKD)
met: age_group = adult ✓
text: Offer testing for CKD using eGFRcreatinine and ACR to adults with any of the following risk factors: • diabetes • hypertension • previous episode of acute kidney injury • cardiovascular disease (ischaemic heart disease, chronic heart failure, peripheral vascular disease or cerebral vascular disease) • structural renal tract disease, recurrent renal calculi or prostatic hypertrophy • multisystem diseases with potential kidney involvement, for example, systemic lupus erythematosus • gout • family
applies only if: hypertension = True (not known for this patient)

[C10] WOULD APPLY DEPENDING ON UNKNOWN FACTS: [KDIGO 2024 PP2.1.3] grade n/a, p.40: test with: creatinine-based eGFR (change in eGFR >20% on subsequent test warrants evaluation)
met: applies to everyone with CKD
text: For people with CKD, a change in eGFR of >20% on a subsequent test exceeds the expected variability and warrants evaluation.
applies only if: egfr_drop_pct > 20.0 % (not known for this patient)

[C11] WOULD APPLY DEPENDING ON UNKNOWN FACTS: [NICE NG203 1.1.3] grade [2008], p.8: test with: creatinine-based eGFR (interpret eGFRcreatinine with caution: reduced muscle mass overestimates, increased muscle mass underestimates GFR)
met: age_group = adult ✓
text: Interpret eGFRcreatinine with caution in adults with extremes of muscle mass, for example, in bodybuilders, people who have had an amputation or people with muscle wasting disorders. (Reduced muscle mass will lead to overestimation and increased muscle mass to underestimation of the GFR.)
applies only if: muscle_mass_extreme = True (not known for this patient)

[C12] DOES NOT APPLY TO THIS PATIENT (a stated fact rules it out): [NICE NG203 1.1.8] p.8: test with: creatinine-based eGFR (repeat within 2 weeks in an adult not previously tested; allow for ±5% serum creatinine variability)
does not apply because: requires eGFR < 60.0 mL/min/1.73m², but the patient has eGFR = 60 mL/min/1.73m²
text: Confirm an eGFR result of less than 60 ml/min/1.73 m² in an adult not previously tested by repeating the test within 2 weeks. Allow for biological and analytical variability of serum creatinine (±5%) when interpreting changes in eGFR.

[C13] DOES NOT APPLY TO THIS PATIENT (a stated fact rules it out): [NICE NG203 1.1.23] p.14: test with: creatinine-based eGFR (consider testing for CKD (structural renal tract disease or recurrent calculi))
does not apply because: requires age_group = child, but the patient has age not stated
text: Consider testing for CKD using eGFRcreatinine and ACR in children and young people with any of the following risk factors: • low birth weight (2,500 g or lower) • diabetes • hypertension • cardiac disease • structural renal tract disease or recurrent renal calculi • multisystem diseases with potential kidney involvement, for example, systemic lupus erythematosus • family history of end-stage renal

[C14] DOES NOT APPLY TO THIS PATIENT (a stated fact rules it out): [KDIGO 2024 PP1.2.4.3] p.39: test with: creatinine-based eGFR (validated equations developed or validated in comparable populations)
does not apply because: requires age_group = child, but the patient has age not stated
text: Estimate GFR in children using validated equations that have been developed or validated in comparable populations.

[C15] DOES NOT APPLY TO THIS PATIENT (a stated fact rules it out): [NICE NG203 1.1.22] p.14: test with: creatinine-based eGFR (offer testing for CKD (also applies to solitary functioning kidney))
does not apply because: requires age_group = child, but the patient has age not stated
text: Offer testing for CKD using eGFRcreatinine and ACR to children and young people with any of the following risk factors: • previous episode of acute kidney injury • solitary functioning kidney.

[C16] APPLIES ONLY IF (a condition that cannot be checked from the facts): [NICE NG203 1.1.15] grade [2021], p.11: test with: creatinine-based eGFR (offer testing if unexplained proteinuria is an incidental finding on a reagent strip)
met: applies to everyone with CKD
text: If unexplained proteinuria is an incidental finding on a reagent strip, offer testing for CKD using eGFRcreatinine and ACR.
only if: unexplained proteinuria is an incidental finding on a reagent strip

[C17] APPLIES ONLY IF (a condition that cannot be checked from the facts): [KDIGO 2024 PP4.1.2] grade n/a, p.49: monitor: creatinine-based eGFR (monitor eGFR when indicated in outpatient and hospital settings)
met: applies to everyone with CKD
text: Monitor eGFR, electrolytes, and therapeutic medication levels, when indicated, in people with CKD receiving medications with narrow therapeutic windows, potential adverse effects, or nephrotoxicity, both in outpatient practice and in hospital settings.
only if: receiving medications with narrow therapeutic windows, potential adverse effects, or nephrotoxicity

[C18] APPLIES ONLY IF (a condition that cannot be checked from the facts): [NICE NG203 1.1.24] grade [2021], p.14: avoid / do not use: creatinine-based eGFR (do not use age, gender, ethnicity, or obesity (without metabolic syndrome, diabetes, or hypertension) as risk factors indicating testing for CKD)
met: applies to everyone with CKD
text: Do not use any of the following as risk factors indicating testing for CKD in adults, children and young people: • age • gender • ethnicity • obesity in the absence of metabolic syndrome, diabetes or hypertension.
only if: the only reason for testing is age, gender, ethnicity or obesity alone

[C19] APPLIES ONLY IF (a condition that cannot be checked from the facts): [NICE NG203 1.3.4] grade [2008, amended 2014], p.21: test with: creatinine-based eGFR (repeat GFR within 2 weeks in adults with a new finding of reduced GFR to exclude acute deterioration (e.g. AKI or starting RAS antagonist))
met: age_group = adult ✓
text: Take the following steps to identify the rate of progression of CKD: • Obtain a minimum of 3 GFR estimations over a period of not less than 90 days. • In adults with a new finding of reduced GFR, repeat the GFR within 2 weeks to exclude causes of acute deterioration of GFR. For example, acute kidney injury or starting renin–angiotensin system antagonist therapy.
only if: new finding of reduced GFR

[C20] APPLIES ONLY IF (a condition that cannot be checked from the facts): [KDIGO 2024 R1.1.2.1] grade 1B, p.34: test with: creatinine-based eGFR (use eGFRcr for staging; if cystatin C is available, estimate GFR category from eGFRcr-cys)
met: age_group = adult ✓
text: In adults at risk for CKD, we recommend using creatinine-based estimated glomerular filtration rate (eGFRcr). If cystatin C is available, the GFR category should be estimated from the combination of creatinine and cystatin C (creatinine and cystatin C–based estimated glomerular filtration rate [eGFRcr-cys]) (1B).
only if: at risk for CKD

[C21] ASSUMPTIONS: age_group = adult (assumed: not stated; some guidance differs for children — say so if it applies)

[C22] WHY (guideline rationale): [KDIGO 2024 rationale, p.61] If eGFRcr-cys is expected to be inaccurate, or if an even more accurate assessment of GFR is needed for clinical decision-making, then, if available, GFR should be measured using plasma or urinary clearance of exogenous filtration markers. *Initial test may be estimated GFR by cystatin C (eGFRcys or eGFRcr-cys) in otherwise healthy populations with changes in creatinine generation due to non-GFR determinants such as changes in muscle mass or creatinine secretion or extrarenal elimination due to the use of specific medications. †Sources of error in eGFRcr-cys include very low muscle mass or very high levels of inflammation, high catabolic states, or exogenous steroid use. ≥Consider eGFRcys ra

[C23] WHY (guideline rationale): [KDIGO 2024 rationale, p.134] An assessment of GFR is important for guiding decisions related to the choice and dosing of medications. Section 1.2 addresses the accuracy of validated eGFR equations, as well as indications for the use of eGFRcr-cys or mGFR. There is inconsistency between this guidance and those found in the package inserts or classic source references for drug dosing. Regulatory agencies have not universally required pharmacokinetics in abnormal kidney function for medication approval.769 In addition, although the CockcroftGault formula for estimating CrCl has been used in many past pharmacokinetic studies that serve as the basis for the drug dosing, there are multiple concerns with that equation. It was

[C24] WHY (guideline rationale): [KDIGO 2024 rationale, p.56] Balance of benefits and harms. In the CKD-PC collaboraespecially if also small for gestational age, are at increased risk for CKD and kidney failure. This is largely related to decreased nephron number.68–70 Additional insults after birth such as neonatal AKI and childhood obesity can further increase the risk of CKD.71,72 tion, 720,736 people had measures of blood cystatin C in addition to having eGFRcr and ACR.12 Replacing the assessment of eGFRcr with eGFRcr-cys in the matrix of GFR categories led to several changes in the risk distributions. Most notably, the group with an eGFR category 45–59 ml/min per 1.73 m² and ACR <10 mg/g (<1 mg/mmol) was moved to higher risk for all 10 outcomes, a

[C25] WHY (guideline rationale): [KDIGO 2024 rationale, p.60] The kidney has many functions, including excretory, endocrine, and metabolic functions. GFR is one component of excretory function but is widely accepted as the best overall index of kidney function because it is generally reduced after widespread structural damage and most other kidney functions decline in parallel with GFR in CKD. In this section, we describe the overall approach for the evaluation of GFR. As in the previous KDIGO Clinical Practice Guideline for the Evaluation and Management of Chronic Kidney Disease,1 the first method to evaluate GFR should be eGFRcr. If necessary for greater accuracy, the approach then recommends subsequent supportive tests from either the more accurate

REFERENCE:
Yes, a validated creatinine-based eGFR is appropriate for dosing (PP4.2.2).

ANSWER:
A creatinine-based eGFR is adequate for dosing a renally cleared drug in a patient with CKD G3a, according to the KDIGO 2024 guideline [KDIGO 2024 PP4.2.2, KDIGO 2024 R1.2.4.1, KDIGO 2024 PP1.2.2.1, KDIGO 2024 PP4.1.2]. This recommendation applies to everyone with CKD and is based on the use of validated eGFR equations using serum creatinine for drug dosing in most clinical settings. There is no disagreement among the guidelines on this point.

---

### R168
QUESTION:
What does KDIGO 2024 say about kidney biopsy for evaluating the cause of CKD?

CONTEXT (0 items):
(no context)

REFERENCE:
KDIGO suggests kidney biopsy as an acceptable, safe diagnostic test to evaluate the cause and guide treatment decisions when clinically appropriate (2D).

ANSWER:
KDIGO 2024 does not provide specific recommendations on the routine use of kidney biopsy for evaluating the cause of CKD. However, it emphasizes that a kidney biopsy should be considered in cases where the diagnosis is uncertain, the clinical course is atypical, or there is a need to guide management, such as in the differentiation of glomerular diseases from tubulointerstitial diseases.

---

### R169
QUESTION:
Should a patient with CKD be advised to limit potassium-rich foods?

CONTEXT (0 items):
(no context)

REFERENCE:
CKD G3–G5 with history of hyperkalaemia: Yes: advise limiting foods rich in bioavailable potassium, such as processed foods (KDIGO PP3.11.5.2). | No hyperkalaemia / earlier stage: No routine restriction; give dietary advice on potassium appropriate to CKD severity (NICE 1.4.7).

ANSWER:
The NICE NG203 guideline does not provide a specific recommendation on limiting potassium-rich foods for all CKD patients. However, KDIGO 2024 recommends individualized dietary advice, which may include limiting potassium intake for patients with advanced CKD stages where potassium levels are elevated or at risk of hyperkalemia. Therefore, the decision to limit potassium-rich foods should be based on the patient's specific stage of CKD and clinical condition.

---

### R170
QUESTION:
An adult with CKD G2 is starting a new long-term medicine. Does kidney function need closer monitoring because of it?

CONTEXT (6 items):
[C1] NICE NG203 1.3.8 | 1.3 Frequency of monitoring
In adults with CKD the chronic use of NSAIDs may be associated with progression and acute use is associated with a reversible decrease in GFR. Exercise caution when giving NSAIDs to people with CKD over prolonged periods of time. Monitor the effects on GFR, particularly in people with a low baseline GFR and/or in the presence of other risks for progression.

[C2] NICE NG203 1.3.5 | 1.3 Frequency of monitoring
Be aware that adults with CKD are at increased risk of progression to end-stage renal disease if they have either of the following: • a sustained decrease in GFR of 25% or more over 12 months or • a sustained decrease in GFR of 15 ml/min/1.73 m² or more over 12 months.

[C3] KDIGO 2024 | 2.1 Overview on monitoring for progression of CKD
Previous guidelines have suggested the routine monitoring of albuminuria and GFR. Prior guidelines have suggested annual monitoring for those with CKD G1–G2, every 6 months for those with CKD G3, every 3 months for CKD G4, and every 6 weeks for CKD G5 disease. Given the greater risk of disease progression, those with higher risk of disease progression should undergo more frequent monitoring (Figure 1329). More frequent monitoring may be indicated in people with changing clinical status, intercurrent events, and after therapeutic interventions to assess response and adherence and ensure safety. In addition, progression risk may vary by the etiology of CKD within a specific stage based on GFR and albuminuria or proteinuria.

[C4] NICE NG203 1.3.7 | 1.3 Frequency of monitoring
Work with adults who have any of the following risk factors for CKD progression to optimise their health: • cardiovascular disease • proteinuria • previous episode of acute kidney injury • hypertension • diabetes • smoking • African, African-Caribbean or Asian family origin • chronic use of NSAIDs • untreated urinary outflow tract obstruction.

[C5] NICE NG203 1.1.20 | 1.1 Investigations for chronic kidney disease
Monitor GFR at least annually in adults, children and young people who are taking medicines that can adversely affect kidney function, such as calcineurin inhibitors (for example, ciclosporin or tacrolimus), lithium or non-steroidal anti-inflammatory drugs (long-term chronic use of NSAIDs).

[C6] KDIGO 2024 | 2.1 Overview on monitoring for progression of CKD
Monitoring CKD through the surveillance of albuminuria and GFR serves to update staging for prognosis, identify timing of intervention strategies, and assess the effectiveness of specific treatments. No clear threshold defines a clinically relevant change in GFR or albuminuria, as any worsening could reflect deterioration in kidney health. However, overinterpretation of small changes in these measures may lead to unnecessary changes in clinical management that could be unhelpful or even deleterious. Education for healthcare providers and people with CKD about the variability of specific laboratory measurements in kidney disease is important to facilitate understanding and to mitigate inappropriate changes in treatment strategies due to nonclinically significant fluctuations in either positive or negative directions. There is an expected variability in GFR caused by both biological and analytical factors of the biomarkers used (Figure 12). We have chosen to consider the 95% CI of test reproducibility for both eGFR and ACR as an important factor for determining thresholds for clinical evaluation. The initial evaluation of an observed change in either eGFR or ACR should be to repeat the test(s) so as to determine if the observed change is clinically significant progression of CKD or is within biological and analytical variability of the test.

REFERENCE:
Calcineurin inhibitor, lithium or long-term NSAID: Yes: monitor GFR at least annually (NICE 1.1.20), with electrolytes and drug levels where indicated (KDIGO PP4.1.2). | Medicine without nephrotoxicity or a narrow therapeutic window: No extra monitoring is required because of the medicine; continue routine CKD monitoring.

ANSWER:
The provided guidelines do not specifically address the need for closer monitoring of kidney function when starting a new long-term medicine in an adult with CKD G2. While the guidelines mention monitoring in those with chronic use of NSAIDs and other risk factors for CKD progression, they do not provide a clear recommendation for all new long-term medications in CKD G2 patients.
