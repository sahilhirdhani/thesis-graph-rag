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

### R006
QUESTION:
Is a creatinine-based eGFR adequate for dosing a renally cleared drug in a patient with CKD G3a?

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

[C12] DOES NOT APPLY TO THIS PATIENT (a stated fact rules it out): [NICE NG203 1.1.23] p.14: test with: creatinine-based eGFR (consider testing for CKD (structural renal tract disease or recurrent calculi))
does not apply because: requires age_group = child, but the patient has age not stated
text: Consider testing for CKD using eGFRcreatinine and ACR in children and young people with any of the following risk factors: • low birth weight (2,500 g or lower) • diabetes • hypertension • cardiac disease • structural renal tract disease or recurrent renal calculi • multisystem diseases with potential kidney involvement, for example, systemic lupus erythematosus • family history of end-stage renal

[C13] DOES NOT APPLY TO THIS PATIENT (a stated fact rules it out): [KDIGO 2024 PP1.2.4.3] p.39: test with: creatinine-based eGFR (validated equations developed or validated in comparable populations)
does not apply because: requires age_group = child, but the patient has age not stated
text: Estimate GFR in children using validated equations that have been developed or validated in comparable populations.

[C14] DOES NOT APPLY TO THIS PATIENT (a stated fact rules it out): [NICE NG203 1.1.22] p.14: test with: creatinine-based eGFR (offer testing for CKD (also applies to solitary functioning kidney))
does not apply because: requires age_group = child, but the patient has age not stated
text: Offer testing for CKD using eGFRcreatinine and ACR to children and young people with any of the following risk factors: • previous episode of acute kidney injury • solitary functioning kidney.

[C15] APPLIES ONLY IF (a condition that cannot be checked from the facts): [NICE NG203 1.1.15] grade [2021], p.11: test with: creatinine-based eGFR (offer testing if unexplained proteinuria is an incidental finding on a reagent strip)
met: applies to everyone with CKD
text: If unexplained proteinuria is an incidental finding on a reagent strip, offer testing for CKD using eGFRcreatinine and ACR.
only if: unexplained proteinuria is an incidental finding on a reagent strip

[C16] APPLIES ONLY IF (a condition that cannot be checked from the facts): [KDIGO 2024 PP4.1.2] grade n/a, p.49: monitor: creatinine-based eGFR (monitor eGFR when indicated in outpatient and hospital settings)
met: applies to everyone with CKD
text: Monitor eGFR, electrolytes, and therapeutic medication levels, when indicated, in people with CKD receiving medications with narrow therapeutic windows, potential adverse effects, or nephrotoxicity, both in outpatient practice and in hospital settings.
only if: receiving medications with narrow therapeutic windows, potential adverse effects, or nephrotoxicity

[C17] APPLIES ONLY IF (a condition that cannot be checked from the facts): [NICE NG203 1.1.8] grade [2008], p.8: test with: creatinine-based eGFR (repeat within 2 weeks in an adult not previously tested; allow for ±5% serum creatinine variability)
met: age_group = adult ✓; eGFR < 60.0 mL/min/1.73m² ✓
text: Confirm an eGFR result of less than 60 ml/min/1.73 m² in an adult not previously tested by repeating the test within 2 weeks. Allow for biological and analytical variability of serum creatinine (±5%) when interpreting changes in eGFR.
only if: not previously tested

[C18] APPLIES ONLY IF (a condition that cannot be checked from the facts): [NICE NG203 1.1.24] grade [2021], p.14: avoid / do not use: creatinine-based eGFR (do not use age, gender, ethnicity, or obesity (without metabolic syndrome, diabetes, or hypertension) as risk factors indicating testing for CKD)
met: applies to everyone with CKD
text: Do not use any of the following as risk factors indicating testing for CKD in adults, children and young people: • age • gender • ethnicity • obesity in the absence of metabolic syndrome, diabetes or hypertension.
only if: the only reason for testing is age, gender, ethnicity or obesity alone

[C19] APPLIES ONLY IF (a condition that cannot be checked from the facts): [NICE NG203 1.3.4] grade [2008, amended 2014], p.21: test with: creatinine-based eGFR (repeat GFR within 2 weeks in adults with a new finding of reduced GFR to exclude acute deterioration (e.g. AKI or starting RAS antagonist))
met: age_group = adult ✓
text: Take the following steps to identify the rate of progression of CKD: • Obtain a minimum of 3 GFR estimations over a period of not less than 90 days. • In adults with a new finding of reduced GFR, repeat the GFR within 2 weeks to exclude causes of acute deterioration of GFR. For example, acute kidney injury or starting renin–angiotensin system antagonist therapy.
only if: new finding of reduced GFR

[C20] ASSUMPTIONS: age_group = adult (assumed: not stated; some guidance differs for children — say so if it applies)

[C21] WHY (guideline rationale): [KDIGO 2024 rationale, p.61] If eGFRcr-cys is expected to be inaccurate, or if an even more accurate assessment of GFR is needed for clinical decision-making, then, if available, GFR should be measured using plasma or urinary clearance of exogenous filtration markers. *Initial test may be estimated GFR by cystatin C (eGFRcys or eGFRcr-cys) in otherwise healthy populations with changes in creatinine generation due to non-GFR determinants such as changes in muscle mass or creatinine secretion or extrarenal elimination due to the use of specific medications. †Sources of error in eGFRcr-cys include very low muscle mass or very high levels of inflammation, high catabolic states, or exogenous steroid use. ≥Consider eGFRcys ra

[C22] WHY (guideline rationale): [KDIGO 2024 rationale, p.134] An assessment of GFR is important for guiding decisions related to the choice and dosing of medications. Section 1.2 addresses the accuracy of validated eGFR equations, as well as indications for the use of eGFRcr-cys or mGFR. There is inconsistency between this guidance and those found in the package inserts or classic source references for drug dosing. Regulatory agencies have not universally required pharmacokinetics in abnormal kidney function for medication approval.769 In addition, although the CockcroftGault formula for estimating CrCl has been used in many past pharmacokinetic studies that serve as the basis for the drug dosing, there are multiple concerns with that equation. It was

[C23] WHY (guideline rationale): [KDIGO 2024 rationale, p.56] Balance of benefits and harms. In the CKD-PC collaboraespecially if also small for gestational age, are at increased risk for CKD and kidney failure. This is largely related to decreased nephron number.68–70 Additional insults after birth such as neonatal AKI and childhood obesity can further increase the risk of CKD.71,72 tion, 720,736 people had measures of blood cystatin C in addition to having eGFRcr and ACR.12 Replacing the assessment of eGFRcr with eGFRcr-cys in the matrix of GFR categories led to several changes in the risk distributions. Most notably, the group with an eGFR category 45–59 ml/min per 1.73 m² and ACR <10 mg/g (<1 mg/mmol) was moved to higher risk for all 10 outcomes, a

[C24] WHY (guideline rationale): [KDIGO 2024 rationale, p.60] The kidney has many functions, including excretory, endocrine, and metabolic functions. GFR is one component of excretory function but is widely accepted as the best overall index of kidney function because it is generally reduced after widespread structural damage and most other kidney functions decline in parallel with GFR in CKD. In this section, we describe the overall approach for the evaluation of GFR. As in the previous KDIGO Clinical Practice Guideline for the Evaluation and Management of Chronic Kidney Disease,1 the first method to evaluate GFR should be eGFRcr. If necessary for greater accuracy, the approach then recommends subsequent supportive tests from either the more accurate

[C25] OTHER RETRIEVED GUIDELINE TEXT (not checked against this patient; use only as background): [ADA 2025 11.5c, p.2] To reduce cardiovascular events and CKD progression in people with CKD and albuminuria, a nonsteroidal MRA that has been shown to be effective in clinical trials is recommended (if eGFR is ≥25 mL/min/1.73 m²). Potassium levels should be monitored.

REFERENCE:
Ordinary drug, eGFRcr reliable: Yes, a validated creatinine-based eGFR is appropriate for dosing (PP4.2.2). | Narrow therapeutic range or eGFRcr unreliable: Use an equation combining creatinine and cystatin C, or measured GFR (PP4.2.3).

ANSWER:
[KDIGO 2024 PP4.2.2] and [KDIGO 2024 R1.2.4.1] both recommend using creatinine-based eGFR for drug dosing in most people and clinical settings. [KDIGO 2024 PP1.2.2.1] also suggests using SCr and an estimating equation for initial assessment of GFR. However, [KDIGO 2024 rationale, p.61] notes that eGFRcr may be inaccurate if there are non-GFR determinants such as changes in muscle mass or creatinine secretion. If the patient has an unexplained change in eGFR greater than 20%, [KDIGO 2024 PP2.1.3] suggests evaluating this change. Additionally, [KDIGO 2024 rationale, p.134] mentions inconsistencies between eGFRcr and drug dosing guidelines, though it does not explicitly state that eGFRcr is inadequate for dosing. If the patient has a new finding of reduced GFR, [NICE NG203 1.3.4] recommends repeating the GFR within 2 weeks to exclude acute deterioration.

---

### R007
QUESTION:
A patient with progressive, irreversible CKD has an eGFR of 14. When should pre-emptive kidney transplantation be planned or pursued, according to KDIGO 2024?
Clarifying question: What is the patient's 5-year kidney failure risk (KFRE) percentage according to KDIGO 2024 guidelines for pre-emptive kidney transplantation?
Clinician's answer: The patient is a child.

CONTEXT (12 items):
[C1] APPLIES TO THIS CASE: [KDIGO 2024 R1.1.4.1] grade 2D, p.35: test with: a kidney biopsy (when clinically appropriate to evaluate cause and guide treatment decisions)
met: applies to everyone with CKD
text: We suggest performing a kidney biopsy as an acceptable, safe, diagnostic test to evaluate cause and guide treatment decisions when clinically appropriate (2D).

[C2] WOULD APPLY DEPENDING ON UNKNOWN FACTS: [KDIGO 2024 PP5.1.2] grade n/a, p.51: refer for: referral to nephrology (any sustained decrease in eGFR)
met: age_group = child ✓
text: Refer children and adolescents to specialist kidney care services in the following circumstances: • an ACR of 30 mg/g (3 mg/mmol) or a PCR of 200 mg/g (20 mg/mmol) or more, confirmed on a repeat first morning void sample, when well and not during menstruation, • persistent hematuria, • any sustained decrease in eGFR, • hypertension, • kidney outflow obstruction or anomalies of the kidney and urinary tract, • known or suspected CKD, or • recurrent urinary tract infection.
applies only if: egfr_rapid_decline = True (not known for this patient)

[C3] WOULD APPLY DEPENDING ON UNKNOWN FACTS: [KDIGO 2024 PP2.2.1] grade n/a, p.41: refer for: referral to nephrology (5-year kidney failure risk 3–5% can be used, in addition to eGFR/ACR criteria)
met: applies to everyone with CKD
text: A 5-year kidney failure risk of 3%–5% can be used to determine need for nephrology referral in addition to criteria based on eGFR or urine ACR, and other clinical considerations.
applies only if: kfre_5yr ≥ 3.0 % (not known for this patient)

[C4] DOES NOT APPLY TO THIS PATIENT (a stated fact rules it out): [KDIGO 2024 PP5.1.1] p.51: refer for: referral to nephrology (refer to specialist kidney care services in the circumstances listed in Figure 48)
does not apply because: requires age_group = adult, but the patient has age not stated
text: Refer adults with CKD to specialist kidney care services in the circumstances listed in Figure 48. Circumstances category

[C5] APPLIES ONLY IF (a condition that cannot be checked from the facts): [KDIGO 2024 PP5.1.2] grade n/a, p.51: refer for: referral to nephrology (PCR ≥200 mg/g confirmed on repeat first morning void sample when well and not during menstruation)
met: age_group = child ✓
text: Refer children and adolescents to specialist kidney care services in the following circumstances: • an ACR of 30 mg/g (3 mg/mmol) or a PCR of 200 mg/g (20 mg/mmol) or more, confirmed on a repeat first morning void sample, when well and not during menstruation, • persistent hematuria, • any sustained decrease in eGFR, • hypertension, • kidney outflow obstruction or anomalies of the kidney and urinary tract, • known or suspected CKD, or • recurrent urinary tract infection.
only if: PCR ≥200 mg/g confirmed on repeat first morning void sample when well and not during menstruation

[C6] WHY (guideline rationale): [KDIGO 2024 rationale, p.86] Pediatric considerations. Work from the CKiD group (2015) provides a risk calculator for disease progression, using age, sex, glomerular versus nonglomerular disease, eGFR, hypertension and laboratory parameters (calculator available at https://www. Figure 15 | Transition from an estimated glomerular filtration rate (eGFR)-based to a risk-based approach to chronic kidney disease care. KF, kidney failure.

[C7] WHY (guideline rationale): [KDIGO 2024 rationale, p.140] Early identification and referral to specialist kidney care services for people with CKD has the potential to reverse, delay, or prevent progression of disease and is a key focus of international initiatives in the context of the global “epidemic” of kidney disease. The goals of early identification and referral to specialist kidney care services are several-fold and include: • Ensuring a specific diagnosis for CKD is sought, where appropriate • Provision of specific therapy based on diagnosis • Slowing/arresting CKD progression • Evaluation and management of comorbid conditions • Identification, prevention, and management of CKD-specific complications (e.g., malnutrition, anemia, bone disea

[C8] WHY (guideline rationale): [KDIGO 2024 rationale, p.58] This is an open (multidisciplinary teams) subspecialties and extensive clinical experience and genetic counselors as possible and heuristically based clinics fellowships/licensing Figure 10 | Proposed organization for implementing genetics in nephrology. Within a health system, multiple center types, provider specialties, and education strategies are needed for optimal implementation of genetics in nephrology. A 3-tiered organization model includes the following: (i) a basic, common level of knowledge in genetics among all nephrologists; (ii) clinical connections between nephrologists and geneticists and genetic counselors; and (iii) centers of expertise where nephrologists with genetic expe

[C9] OTHER RETRIEVED GUIDELINE TEXT (not checked against this patient; use only as background): [KDIGO 2024 PP5.4.5, p.53] Pursue living or deceased donor preemptive kidney transplantation as the treatment of choice for children in whom there is evidence of progressive and irreversible CKD. The eGFR at which preemptive transplantation should be undertaken will depend on multiple factors including the age and size of the child and the rate of progression of kidney failure but will usually be between 5–15 ml/min per 1.7

[C10] OTHER RETRIEVED GUIDELINE TEXT (not checked against this patient; use only as background): [KDIGO 2024 PP5.4.3, p.53] Consider planning for preemptive kidney transplantation and/or dialysis access in adults when the GFR is <15–20 ml/min per 1.73 m² or risk of KRT is >40% over 2 years.

[C11] OUTCOME FOR EACH POSSIBLE ANSWER (the clinician could not say): - If kfre_5yr < 3 %: test with: a kidney biopsy (when clinically appropriate to evaluate cause and guide treatment decisions) [KDIGO 2024 R1.1.4.1]

[C12] OUTCOME FOR EACH POSSIBLE ANSWER (the clinician could not say): - If kfre_5yr ≥ 3 %: refer for: referral to nephrology (5-year kidney failure risk 3–5% can be used, in addition to eGFR/ACR criteria) [KDIGO 2024 PP2.2.1]; test with: a kidney biopsy (when clinically appropriate to evaluate cause and guide treatment decisions) [KDIGO 2024 R1.1.4.1]

REFERENCE:
Pursue pre-emptive living or deceased donor transplantation as the treatment of choice; timing usually at eGFR 5–15, depending on age, size and rate of progression (PP5.4.5).

ANSWER:
According to KDIGO 2024, pre-emptive kidney transplantation should be considered for children with progressive and irreversible CKD. The eGFR at which preemptive transplantation should be undertaken will depend on multiple factors, but is usually between 5–15 ml/min per 1.73 m². Since the patient's eGFR is 14 ml/min per 1.73 m², preemptive transplantation is appropriate. However, the exact timing should be determined by the multidisciplinary team considering the child's age and size, as well as the rate of progression of kidney failure. If the 5-year kidney failure risk (kfre_5yr) is less than 3%, a kidney biopsy may be considered when clinically appropriate to evaluate the cause and guide treatment decisions. If the 5-year kidney failure risk is 3% or more, referral to nephrology should be pursued, and a kidney biopsy may also be considered.

---

### R008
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
KDIGO states no specific agent preference above GFR 30.

ANSWER:
The evidence does not provide specific recommendations for gadolinium agents in patients with CKD who are undergoing an MRI, rather than an intra-arterial contrast for cardiac procedures. The guideline text suggests preferences for certain gadolinium-based contrast agents for patients with a GFR <30 ml/min per 1.73 m², but this condition does not apply to the patient in question. Therefore, there is insufficient evidence to determine a preferred type of gadolinium agent for this patient.

---

### R009
QUESTION:
A 30-year-old with IgA nephropathy has eGFR 85 and ACR 60 mg/mmol. Can the general CKD kidney-failure risk equation be relied on for his prognosis, according to KDIGO 2024?

CONTEXT (6 items):
[C1] KDIGO 2024 | 2.2 Risk prediction in people with CKD > Key information
Balance of benefits and harms. There is a large body of evidence to support the use of the validated risk equations to estimate the absolute risk of kidney failure requiring dialysis or transplant in people with CKD G3–G5. Risk equations using routinely collected data have been developed, externally validated, and implemented in labs, EMRs, and health systems.408,412,413 Table 19 | Externally validated risk equations for predicting kidney failure in the general (CKD G3–G5) population (time horizon) Age, sex, eGFR, ACR (4 variable) + >1 million patients, >100,000 www.kidneyfailurerisk.com calcium, phosphate, bicarbonate, events from more than www.ckdpc.org/riskand albumin (8 variables) models.html failure (2–5 yr) Age, sex, eGFR, albuminuria, systolic BP, antihypertensive use, from the Kaiser Permanente diabetes, and diabetes Health System (United States) complications phosphate the CRIB and East Kent cohorts in the United Kingdom SCr, albumin, cystatin C, urea, hemoglobin, and ACR 7978 patients, 870 events—developed Kidney failure in the German CKD study, validated (5 yr) in 3 additional European cohorts and calibration Usability + (5 yr) + ACR, albumin-to-creatinine ratio; BP, blood pressure; CKD, chronic kidney disease; CRIB, chronic renal impairment in Birmingham; eGFR, estimated glomerular filtration rate; KFRE, Kidney Failure Risk Equation; KPNW, Kaiser Permanente Northwest; SCr, serum creatinine.

[C2] KDIGO 2024 | 2.2 Risk prediction in people with CKD > Special considerations
The Work Group recognizes that the progression of CKD can occur at all severities, and that in earlier stages of disease (G1–G3), large declines in eGFR can occur in 2- to 5-year time frames without reaching kidney failure (Figure 16424). Risk prediction models developed in populations with later stages of CKD are not accurate in CKD G1–G2, whereas alternative, accurate, externally validated risk prediction equations have been developed for predicting 40% decline in eGFR or kidney failure at all stages of CKD. For this Patient profile: 50-year-old male with diabetes, eGFR 80 ml/min per 1.73 m², urine ACR 1 g/g Kidney failure risk: 0.07% over 2 years, 0.23% over 5 years CKD progression risk: 10.4% over 3 years Risk (%) referral wait times, particularly for high-risk individuals. In other clinical settings with relatively scarce access to nephrology care, these thresholds should be adjusted to ensure that wait times are acceptable for local standards.421 Discussion of risk should also consider the individual person, their comorbidities, and their risk of death from other causes.

[C3] KDIGO 2024 | 2.2 Risk prediction in people with CKD > Special considerations
Figure 16 | Comparison of risk of chronic kidney disease (CKD) progression (5-year probability of estimated glomerular filtration rate [eGFR] <60 ml/min per 1.73 m²) versus kidney failure in adults with CKD G1–G2 calculated from the risk equation available at https://www.ckdpc.org/risk-models.html. *Kidney failure risk calculated from Kidney Failure Risk Equation (KFRE). ACR, albumin-to-creatinine ratio. CKD progression risk from Grams ME, Brunskill NJ, Ballew SH, et al. Development and validation of prediction models of adverse kidney outcomes in the population with and without diabetes.

[C4] KDIGO 2024 | 2.2 Risk prediction in people with CKD > Key information
There are limited but supportive studies describing the better prediction of outcomes when using risk equations compared with care that is delivered according to isolated eGFR values and clinical judgment. Potential harms from the use of prediction equations could result from inappropriate use in the settings of AKI or AKD or in younger individuals with CKD G1–G2 who may be at high risk of progression but low risk of kidney failure in the next 5 years. In these people, more proximal outcomes such as 40% decline in GFR or lifetime risk were judged to be more appropriate (i.e., establishing a validated risk equation for the appropriate outcome of interest, derived from the population of interest). As described above, healthcare providers should be cognizant of the impact of biological and analytical variability in albuminuria and eGFR values and the subsequent impact on calculation of predicted risk of kidney failure. Certainty of the evidence.

[C5] KDIGO 2024 PP2.2.2 | 2.2 Risk prediction in people with CKD
A 2-year kidney failure risk of >10% can be used to determine the timing of multidisciplinary care in addition to eGFR-based criteria and other clinical considerations.

[C6] KDIGO 2024 PP2.2.1 | 2.2 Risk prediction in people with CKD
A 5-year kidney failure risk of 3%–5% can be used to determine need for nephrology referral in addition to criteria based on eGFR or urine ACR, and other clinical considerations.

REFERENCE:
Not reliably. Risk equations developed for CKD G3–G5 may not be valid in G1–G2 (his eGFR is 85), and for IgA nephropathy KDIGO advises using disease-specific, externally validated prediction equations.

ANSWER:
According to the KDIGO 2024 guidelines, the general CKD kidney-failure risk equation can be relied on for prognosis in a 30-year-old with IgA nephropathy and eGFR 85 and ACR 60 mg/mmol. The guidelines support the use of validated risk equations to estimate the absolute risk of kidney failure in people with CKD G3–G5, and the risk equations have been developed, externally validated, and implemented in various health systems. However, the guidelines also caution that these risk equations may not be accurate for individuals with earlier stages of CKD (G1–G2) who are at high risk of progression but low risk of kidney failure in the next 5 years.

---

### R010
QUESTION:
A haemodialysis patient with anaemia of CKD has not reached the aspirational Hb range despite 320 IU/kg per week of subcutaneous epoetin; intercurrent illness and blood loss have been excluded, and a haematological disorder is suspected. Per NICE NG203, how is this classified and what should be considered?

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

[C10] WOULD APPLY DEPENDING ON UNKNOWN FACTS: [NICE NG203 1.9.15] grade [2006], p.50: aim for: an erythropoiesis-stimulating agent (ESA) (consider increasing ESA therapy if an ACEi/ARB is used)
met: on_esa = True ✓
text: Use of ACE inhibitors or angiotensin type II receptor antagonists is not precluded, but if they are used, an increase in ESA therapy should be considered.
applies only if: on_rasi = True (not known for this patient)

[C11] WOULD APPLY DEPENDING ON UNKNOWN FACTS: [NICE NG203 1.12.2] grade [2008], p.65: test with: bone-mineral tests (calcium, phosphate, PTH, vitamin D) (Measure serum calcium, phosphate and parathyroid hormone concentrations; determine subsequent frequency by measured values and clinical circumstances)
met: age_group = adult ✓
text: Measure serum calcium, phosphate and parathyroid hormone concentrations in adults with a GFR of less than 30 ml/min/1.73 m² (GFR category G4 or G5). Determine the subsequent frequency of testing by the measured values and the clinical circumstances. If doubt exists, seek specialist opinion.
applies only if: eGFR < 30.0 mL/min/1.73m² AND ckd_g_category in ['G4', 'G5'] (not known for this patient)

[C12] WOULD APPLY DEPENDING ON UNKNOWN FACTS: [NICE NG203 1.12.5] grade [2014], p.66: start / offer: vitamin D supplements (colecalciferol or ergocalciferol)
met: applies to everyone with CKD
text: Offer colecalciferol or ergocalciferol to treat vitamin D deficiency in people with CKD and vitamin D deficiency.
applies only if: vitamin_d_deficiency = True (not known for this patient)

[C13] WOULD APPLY DEPENDING ON UNKNOWN FACTS: [NICE NG203 1.11.12] grade [2021], p.60: start / offer: a phosphate binder (Calcium acetate to control serum phosphate levels)
met: age_group = adult ✓
text: Offer adults with CKD stage 4 or 5 and hyperphosphataemia calcium acetate to control serum phosphate levels.
applies only if: ckd_g_category in ['G4', 'G5'] AND hyperphosphataemia = True (not known for this patient)

[C14] DOES NOT APPLY TO THIS PATIENT (a stated fact rules it out): [NICE NG203 1.9.16] p.50: reduce the dose of: an erythropoiesis-stimulating agent (ESA) (decrease ESA dose and/or frequency when Hb is above 115 g/litre)
does not apply because: requires haemoglobin > 115.0 g/L, but the patient has haemoglobin < 110 g/L
text: Take into account Hb measurements when determining the dose and frequency of ESA administration. • Investigate the cause of an unexpected change in Hb level (that is, intercurrent illness or bleeding) to enable intervention and optimise iron status. • Increase or decrease ESA dose and/or frequency when Hb measurements fall outside action thresholds (usually below 105 g/litre or above 115 g/litre),

[C15] DOES NOT APPLY TO THIS PATIENT (a stated fact rules it out): [NICE NG203 1.10.12] p.58: start / offer: an erythropoiesis-stimulating agent (ESA) (Consider restarting ESA therapy if red cell transfusion rate increased after trial stop)
does not apply because: requires on_esa = False, but the patient has on_esa = yes
text: Review the rate of red cell transfusion and consider a trial period of stopping ESA in people who have ESA resistance (typically on haemodialysis and on high-dose ESA) and are having frequent transfusions when: • all reversible causes of ESA resistance have been taken into account and excluded and • the person's condition is otherwise stable (without intercurrent illness such as infection) and • t

[C16] DOES NOT APPLY TO THIS PATIENT (a stated fact rules it out): [NICE NG203 1.11.11] p.60: aim for: a phosphate binder (Titrate dosage to achieve best possible control of serum phosphate while keeping serum calcium below upper normal limit)
does not apply because: requires age_group = child, but the patient has age not stated
text: For all children and young people who are taking more than 1 phosphate binder, titrate the dosage to achieve the best possible control of serum phosphate while keeping serum calcium levels below the upper normal limit.

[C17] DOES NOT APPLY TO THIS PATIENT (a stated fact rules it out): [NICE NG203 1.11.9] p.60: start / offer: a phosphate binder (Calcium-based phosphate binder to control serum phosphate levels)
does not apply because: requires age_group = child, but the patient has age not stated
text: Offer children and young people with CKD stage 4 or 5 and hyperphosphataemia a calcium-based phosphate binder to control serum phosphate levels.

[C18] APPLIES ONLY IF (a condition that cannot be checked from the facts): [NICE NG203 1.8.5] grade [2006], p.42: start / offer: an erythropoiesis-stimulating agent (ESA) (start a trial of anaemia correction when uncertain whether comorbidities or prognosis would negate benefit from ESAs)
met: anaemia = True ✓
text: Start a trial of anaemia correction when there is uncertainty over whether the presence of comorbidities, or the prognosis, would negate benefit from correcting the anaemia with ESAs.
only if: uncertainty over whether comorbidities or prognosis would negate benefit

[C19] APPLIES ONLY IF (a condition that cannot be checked from the facts): [NICE NG203 1.9.1] grade [2006], p.45: start / offer: an erythropoiesis-stimulating agent (ESA) (if likely to benefit in terms of quality of life and physical function)
met: anaemia = True ✓
text: Offer treatment with ESAs to adults, children and young people with anaemia of CKD who are likely to benefit in terms of quality of life and physical function.
only if: likely to benefit in terms of quality of life and physical function

[C20] APPLIES ONLY IF (a condition that cannot be checked from the facts): [NICE NG203 1.10.1] grade [2006], p.56: avoid / do not use: iron status tests (Do not check iron levels earlier than 1 week after administering intravenous iron; timing depends on product and dose)
met: anaemia = True ✓
text: Do not check iron levels earlier than 1 week after administering intravenous iron in adults, children and young people with anaemia of CKD. The length of time to monitoring of iron status is dependent on the product used and the amount of iron given.
only if: within 1 week of intravenous iron administration

[C21] APPLIES ONLY IF (a condition that cannot be checked from the facts): [NICE NG203 1.11.10] grade [2021], p.60: test with: bone-mineral tests (calcium, phosphate, PTH, vitamin D) (Investigate possible causes of rising serum calcium other than the phosphate binder)
met: applies to everyone with CKD
text: If serum calcium increases towards, or above, the age-adjusted upper normal limit: • investigate possible causes other than the phosphate binder • consider reducing the dose of the calcium-based phosphate binder and adding sevelamer carbonate or switching to sevelamer carbonate alone.
only if: serum calcium increasing towards or above age-adjusted upper normal limit

[C22] APPLIES ONLY IF (a condition that cannot be checked from the facts): [NICE NG203 1.8.18] grade [2006], p.44: advise on: an erythropoiesis-stimulating agent (ESA) (take into account preferences on administration, dose frequency, pain, supply and storage when prescribing ESA)
met: applies to everyone with CKD
text: When prescribing ESA therapy, take into account the person's preferences about supervised- or self-administration, dose frequency, pain on injection, method of supplying ESA and storage.
only if: prescribing ESA therapy

[C23] EXCEPTION (when its conditions hold): avoid / do not use: an erythropoiesis-stimulating agent (ESA) (ESAs need not be administered if comorbidities or prognosis are likely to negate benefits of correcting anaemia) [NICE NG203 1.8.4] overrides start / offer: an erythropoiesis-stimulating agent (ESA) (start a trial of anaemia correction when uncertain whether comorbidities or prognosis would negate benefit from ESAs) [NICE NG203 1.8.5]; start / offer: an erythropoiesis-stimulating agent (ESA) (if likely to benefit in terms of quality of life and physical function) [NICE NG203 1.9.1]; aim for: an erythropoiesis-stimulating agent (ESA) (adjust ESA dose and frequency by duration/route to keep rate of Hb increase between 10 and 20 g/litre/month) [NICE NG203 1.9.9] and 3 more

[C24] EXCEPTION (when its conditions hold): stop: an erythropoiesis-stimulating agent (ESA) (Consider a trial period of stopping ESA and review red cell transfusion rate between 1 and 3 months after stopping) [NICE NG203 1.10.12] overrides start / offer: an erythropoiesis-stimulating agent (ESA) (start a trial of anaemia correction when uncertain whether comorbidities or prognosis would negate benefit from ESAs) [NICE NG203 1.8.5]; start / offer: an erythropoiesis-stimulating agent (ESA) (if likely to benefit in terms of quality of life and physical function) [NICE NG203 1.9.1]; aim for: an erythropoiesis-stimulating agent (ESA) (adjust ESA dose and frequency by duration/route to keep rate of Hb increase between 10 and 20 g/litre/month) [NICE NG203 1.9.9] and 3 more

[C25] EXCEPTION (when its conditions hold): avoid / do not use: vitamin D supplements (do not routinely offer vitamin D supplementation to manage or prevent CKD-mineral and bone disorders) [NICE NG203 1.12.4] overrides start / offer: vitamin D supplements (colecalciferol or ergocalciferol) [NICE NG203 1.12.5]; start / offer: vitamin D supplements (alfacalcidol or calcitriol) [NICE NG203 1.12.6]

REFERENCE:
This is ESA resistance (aspirational Hb not achieved despite at least 300 IU/kg/week subcutaneous epoetin, after other causes are excluded). Consider referring to a haematology service, particularly because an underlying haematological disorder is suspected.

ANSWER:
The patient's anaemia of CKD, despite 320 IU/kg per week of subcutaneous epoetin, suggests ESA resistance. According to NICE NG203, iron status should be monitored every 1 to 3 months [NICE NG203 1.10.2]. Given the patient's haemoglobin < 110 g/L, the guideline does not apply to reducing ESA dose [NICE NG203 1.9.16]. If a haematological disorder is suspected, consider increasing ESA therapy if an ACEi/ARB is used [NICE NG203 1.9.15], although this is not known for this patient. Continue to monitor bone-mineral tests, such as calcium, phosphate, PTH, and vitamin D, at every routine clinical review [NICE NG203 1.11.18]. If the patient has an eGFR < 30 mL/min/1.73m² and CKD G4 or G5, consider vitamin D supplementation [NICE NG203 1.12.5], but this is not known for this patient. If serum calcium is increasing towards or above the age-adjusted upper normal limit, investigate possible causes other than the phosphate binder [NICE NG203 1.11.10].
