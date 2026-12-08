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

### R081
QUESTION:
A patient taking an SGLT2 inhibitor develops a mycotic genital infection. Should the SGLT2 inhibitor be stopped?

CONTEXT (0 items):
(no context)

REFERENCE:
First episode: No; continue the SGLT2 inhibitor while treating the infection (UKKA). | Recurrent infections: Continue it, and consider prophylactic antifungal treatment, reviewed after 6 months or earlier if indicated (UKKA).

ANSWER:
According to the UK Kidney Association 2023 SGLT2 inhibitor guideline, mycotic genital infections are not a specific reason to discontinue SGLT2 inhibitors. However, KDIGO 2024 and NICE NG203 do not provide specific recommendations on discontinuing SGLT2 inhibitors due to mycotic infections. Therefore, the decision should be based on clinical judgment and the severity of the infection.

---

### R082
QUESTION:
A 10-year-old with CKD has hypertension. What blood pressure target should be used?

CONTEXT (21 items):
[C1] APPLIES TO THIS CASE: [KDIGO 2024 PP3.4.2] grade n/a, p.43: monitor: the blood pressure target (once a year with ABPM and every 3-6 months with standardized auscultatory office BP)
met: age_group = child ✓
text: Monitor BP once a year with ABPM and every 3–6 months with standardized auscultatory office BP in children with CKD.

[C2] APPLIES TO THIS CASE: [ADA 2025 11.3] grade A, p.1: aim for: the blood pressure target (<130/80 mmHg; reduce BP variability)
met: applies to everyone with CKD
text: Optimize blood pressure management (aim for <130/80 mmHg [Fig. 10.2]) and reduce blood pressure variability to reduce the risk or slow the progression of CKD and reduce cardiovascular risk.

[C3] APPLIES TO THIS CASE: [KDIGO 2024 R3.4.2] grade 2C, p.43: aim for: the blood pressure target (24-hour MAP by ABPM <=50th percentile for age, sex, and height)
met: age_group = child ✓
text: We suggest that in children with CKD, 24-hour mean arterial pressure (MAP) by ambulatory blood pressure monitoring (ABPM) should be lowered to £50th percentile for age, sex, and height (2C).

[C4] WOULD APPLY DEPENDING ON UNKNOWN FACTS: [NICE NG203 1.6.3] grade [2021], p.30: aim for: the blood pressure target (clinic systolic BP below the 50th percentile for height (source text says 'mg/mol', read as mg/mmol))
met: age_group = child ✓
text: In children and young people with CKD and an ACR of 70 mg/mol or more, aim for a clinic systolic blood pressure below the 50th percentile for height.
applies only if: uACR ≥ 70.0 mg/mmol (not known for this patient)

[C5] WOULD APPLY DEPENDING ON UNKNOWN FACTS: [KDIGO 2024 PP3.4.1] grade n/a, p.43: aim for: the blood pressure target (consider less intensive BP-lowering therapy)
met: applies to everyone with CKD
text: Consider less intensive BP-lowering therapy in people with frailty, high risk of falls and fractures, very limited life expectancy, or symptomatic postural hypotension.
applies only if: symptomatic_hypotension = True (not known for this patient)

[C6] DOES NOT APPLY TO THIS PATIENT (a stated fact rules it out): [KDIGO 2024 R3.4.1] p.43: aim for: the blood pressure target (SBP < 120 mmHg when tolerated, standardized office measurement)
does not apply because: requires age_group = adult, but the patient has age not stated
text: We suggest that adults with high BP and CKD be treated with a target systolic blood pressure (SBP) of <120 mm Hg, when tolerated, using standardized office BP measurement (2B).

[C7] DOES NOT APPLY TO THIS PATIENT (a stated fact rules it out): [NICE NG203 1.6.2] p.30: aim for: the blood pressure target (clinic SBP < 130 (120-129), DBP < 80 mmHg)
does not apply because: requires age_group = adult, but the patient has age not stated
text: In adults with CKD and an ACR of 70 mg/mmol or more, aim for a clinic systolic blood pressure below 130 mmHg (target range 120 to 129 mmHg) and a clinic diastolic blood pressure below 80 mmHg.

[C8] DOES NOT APPLY TO THIS PATIENT (a stated fact rules it out): [NICE NG203 1.6.1] p.30: aim for: the blood pressure target (clinic SBP < 140 (120-139), DBP < 90 mmHg)
does not apply because: requires age_group = adult, but the patient has age not stated
text: In adults with CKD and an ACR under 70 mg/mmol, aim for a clinic systolic blood pressure below 140 mmHg (target range 120 to 139 mmHg) and a clinic diastolic blood pressure below 90 mmHg.

[C9] DISAGREEMENT between guidelines (threshold, depends on frailty): aim for: the blood pressure target (consider less intensive BP-lowering therapy) [KDIGO 2024 PP3.4.1] vs aim for: the blood pressure target (<130/80 mmHg; reduce BP variability) [ADA 2025 11.3]

[C10] DISAGREEMENT between guidelines (threshold, depends on frailty, uACR): aim for: the blood pressure target (consider less intensive BP-lowering therapy) [KDIGO 2024 PP3.4.1] vs aim for: the blood pressure target (clinic systolic BP below the 50th percentile for height (source text says 'mg/mol', read as mg/mmol)) [NICE NG203 1.6.3]

[C11] DISAGREEMENT between guidelines (threshold, applies now): aim for: the blood pressure target (24-hour MAP by ABPM <=50th percentile for age, sex, and height) [KDIGO 2024 R3.4.2] vs aim for: the blood pressure target (<130/80 mmHg; reduce BP variability) [ADA 2025 11.3]

[C12] DISAGREEMENT between guidelines (threshold, depends on uACR): aim for: the blood pressure target (24-hour MAP by ABPM <=50th percentile for age, sex, and height) [KDIGO 2024 R3.4.2] vs aim for: the blood pressure target (clinic systolic BP below the 50th percentile for height (source text says 'mg/mol', read as mg/mmol)) [NICE NG203 1.6.3]

[C13] DISAGREEMENT between guidelines (threshold, depends on uACR): aim for: the blood pressure target (<130/80 mmHg; reduce BP variability) [ADA 2025 11.3] vs aim for: the blood pressure target (clinic systolic BP below the 50th percentile for height (source text says 'mg/mol', read as mg/mmol)) [NICE NG203 1.6.3]

[C14] EXCEPTION (when its conditions hold): aim for: the blood pressure target (<130/80 mmHg; reduce BP variability) [ADA 2025 11.3] overrides aim for: the blood pressure target (manual auscultatory office SBP of 50th-75th percentile for age, sex, and height when ABPM is not available) [KDIGO 2024 PP3.4.3]

[C15] EXCEPTION (when its conditions hold): aim for: the blood pressure target (clinic systolic BP below the 50th percentile for height (source text says 'mg/mol', read as mg/mmol)) [NICE NG203 1.6.3] overrides aim for: the blood pressure target (manual auscultatory office SBP of 50th-75th percentile for age, sex, and height when ABPM is not available) [KDIGO 2024 PP3.4.3]

[C16] WHY (guideline rationale): [NICE NG203 rationale, p.31] Results from a meta-analysis (including the SPRINT trial) showed no meaningful difference between standard and more intensive blood pressure targets for adults with CKD. The 2014 guideline recommended maintaining systolic blood pressure below 140 mmHg and diastolic blood pressure below 90 mmHg. This is consistent with clinical practice and with the NICE guideline on managing hypertension for people aged under 80. The committee noted that although there is limited evidence on blood pressure targets in people with CKD and proteinuria, it is important to maintain a systolic blood pressure below 130 mmHg and a diastolic pressure below 80 mmHg. The committee agreed that none of the evidence they

[C17] WHY (guideline rationale): [ADA 2025 rationale, p.6] ACE inhibitors and ARBs remain a mainstay of management for people with CKD with albuminuria and for the treatment of hypertension in people with diabetes (with or without CKD in people with diabetes). Indeed, all the trials that evaluated the benefits of SGLT2 inhibition or nonsteroidal MRA effects were done in individuals who were being treated with an ACE inhibitor or ARB, in some trials up to maximum tolerated doses. Hypertension is a strong risk factor for the development and progression of CKD (66). Antihypertensive therapy reduces the risk of albuminuria (67–70), and among people with type 1 or 2 diabetes with established CKD (eGFR mg/g creatinine), ACE inhibitor or ARB therapy reduce

[C18] WHY (guideline rationale): [KDIGO 2024 rationale, p.97] These statements with respect to children are generally worded to maintain consistency with the KDIGO 2021 Clinical Practice Guideline for the Management of Blood Pressure in Chronic Kidney Disease,21 where the full rationale and evidence behind the statements are available. However, the suggestion to target auscultatory office SBP at the 50th– 75th percentile when ABPM is not available departs from the BP guideline (the previous guideline suggested a target <90th percentile). Although office BP may be higher than BP measured by ABPM, this is not universally the case. Given the evidence that intensive BP control may slow CKD progression together with the very low risk of adverse effects of i

[C19] WHY (guideline rationale): [KDIGO 2024 rationale, p.97] Pediatric considerations. The Work Group concurs with the KDIGO 2021 Clinical Practice Guideline for the Management of Blood Pressure in Chronic Kidney Disease, and we highlight the following guidance21:

[C20] OTHER RETRIEVED GUIDELINE TEXT (not checked against this patient; use only as background): [KDIGO 2024 PP3.4.3, p.43] In children with CKD, when ABPM is not available, it is reasonable to target manual auscultatory office SBP, obtained in a protocol-driven standardized setting, of 50th–75th percentile for age, sex, and height unless achieving this target is limited by signs or symptoms of hypotension.

[C21] OTHER RETRIEVED GUIDELINE TEXT (not checked against this patient; use only as background): [KDIGO 2024 PP3.3.2.2, p.43] Follow age-based Recommended Daily Intake when counseling about sodium intake for children with CKD who have systolic and/or diastolic blood pressure >90th percentile for age, sex, and height.

REFERENCE:
International / KDIGO: Lower 24-hour MAP by ABPM to the 50th percentile or below for age, sex and height (R3.4.2); if ABPM is not available, target office SBP at the 50th–75th percentile (PP3.4.3). | UK / NICE with ACR >= 70 mg/mmol: Aim for clinic systolic BP below the 50th percentile for height (NICE 1.6.3).

ANSWER:
The blood pressure target for a 10-year-old with CKD should be monitored annually with ABPM and every 3-6 months with standardized auscultatory office BP, aiming for a 24-hour mean arterial pressure (MAP) by ABPM ≤50th percentile for age, sex, and height, as per KDIGO 2024 [R3.4.2]. Additionally, the target should be <130/80 mmHg to reduce variability and risk, as recommended by ADA 2025 [11.3]. If the patient has symptoms of hypotension, less intensive BP-lowering therapy may be considered, as suggested by KDIGO 2024 [PP3.4.1].

---

### R083
QUESTION:
Per NICE NG203, how should a first eGFR result below 60 ml/min/1.73 m² in an adult who has never been tested before be confirmed?

CONTEXT (20 items):
[C1] APPLIES TO THIS CASE: [NICE NG203 1.3.2] grade [2021], p.18: monitor: creatinine-based eGFR (use table 2 minimum frequency, tailored by underlying cause, rate of eGFR decline or ACR rise, comorbidities, treatment changes, intercurrent illness, or conservative management)
met: applies to everyone with CKD
text: Use table 2 to guide the minimum frequency of eGFRcreatinine monitoring, but tailor it according to: • the underlying cause of CKD • the rate of decline in eGFR or increase in ACR (but be aware that CKD progression is often non-linear) • other risk factors, including heart failure, diabetes and hypertension • changes to their treatment (such as renin–angiotensin–aldosterone system [RAAS] antagonists, NSAIDs and diuretics) • intercurrent illness (for example acute kidney injury) • whether they ha

[C2] APPLIES TO THIS CASE: [NICE NG203 1.3.6] grade [2008, amended 2014], p.21: monitor: creatinine-based eGFR (extrapolate current rate of GFR decline when assessing progression and planning interventions, particularly if lifetime KRT may be needed)
met: applies to everyone with CKD
text: When assessing CKD progression, extrapolate the current rate of decline of GFR and take this into account when planning intervention strategies, particularly if it suggests that the person might need renal replacement therapy in their lifetime.

[C3] APPLIES TO THIS CASE: [NICE NG203 1.3.4] grade [2008, amended 2014], p.21: monitor: creatinine-based eGFR (obtain a minimum of 3 GFR estimations over a period of not less than 90 days to identify rate of CKD progression)
met: applies to everyone with CKD
text: Take the following steps to identify the rate of progression of CKD: • Obtain a minimum of 3 GFR estimations over a period of not less than 90 days. • In adults with a new finding of reduced GFR, repeat the GFR within 2 weeks to exclude causes of acute deterioration of GFR. For example, acute kidney injury or starting renin–angiotensin system antagonist therapy.

[C4] WOULD APPLY DEPENDING ON UNKNOWN FACTS: [NICE NG203 1.1.21] grade [2021], p.13: test with: creatinine-based eGFR (offer testing for CKD)
met: age_group = adult ✓
text: Offer testing for CKD using eGFRcreatinine and ACR to adults with any of the following risk factors: • diabetes • hypertension • previous episode of acute kidney injury • cardiovascular disease (ischaemic heart disease, chronic heart failure, peripheral vascular disease or cerebral vascular disease) • structural renal tract disease, recurrent renal calculi or prostatic hypertrophy • multisystem diseases with potential kidney involvement, for example, systemic lupus erythematosus • gout • family
applies only if: hypertension = True (not known for this patient)

[C5] WOULD APPLY DEPENDING ON UNKNOWN FACTS: [NICE NG203 1.1.20] grade [2021], p.13: monitor: creatinine-based eGFR (monitor GFR at least annually (long-term chronic use of NSAIDs))
met: applies to everyone with CKD
text: Monitor GFR at least annually in adults, children and young people who are taking medicines that can adversely affect kidney function, such as calcineurin inhibitors (for example, ciclosporin or tacrolimus), lithium or non-steroidal anti-inflammatory drugs (long-term chronic use of NSAIDs).
applies only if: on_nsaid = True (not known for this patient)

[C6] WOULD APPLY DEPENDING ON UNKNOWN FACTS: [NICE NG203 1.3.8] grade [2008], p.22: monitor: creatinine-based eGFR (monitor effects of NSAIDs on GFR, particularly with low baseline GFR or other progression risks; exercise caution with prolonged use)
met: age_group = adult ✓
text: In adults with CKD the chronic use of NSAIDs may be associated with progression and acute use is associated with a reversible decrease in GFR. Exercise caution when giving NSAIDs to people with CKD over prolonged periods of time. Monitor the effects on GFR, particularly in people with a low baseline GFR and/or in the presence of other risks for progression.
applies only if: on_nsaid = True (not known for this patient)

[C7] WOULD APPLY DEPENDING ON UNKNOWN FACTS: [NICE NG203 1.1.3] grade [2008], p.8: test with: creatinine-based eGFR (interpret eGFRcreatinine with caution: reduced muscle mass overestimates, increased muscle mass underestimates GFR)
met: age_group = adult ✓
text: Interpret eGFRcreatinine with caution in adults with extremes of muscle mass, for example, in bodybuilders, people who have had an amputation or people with muscle wasting disorders. (Reduced muscle mass will lead to overestimation and increased muscle mass to underestimation of the GFR.)
applies only if: muscle_mass_extreme = True (not known for this patient)

[C8] DOES NOT APPLY TO THIS PATIENT (a stated fact rules it out): [NICE NG203 1.1.23] p.14: test with: creatinine-based eGFR (consider testing for CKD (structural renal tract disease or recurrent calculi))
does not apply because: requires age_group = child, but the patient has age not stated
text: Consider testing for CKD using eGFRcreatinine and ACR in children and young people with any of the following risk factors: • low birth weight (2,500 g or lower) • diabetes • hypertension • cardiac disease • structural renal tract disease or recurrent renal calculi • multisystem diseases with potential kidney involvement, for example, systemic lupus erythematosus • family history of end-stage renal

[C9] DOES NOT APPLY TO THIS PATIENT (a stated fact rules it out): [NICE NG203 1.1.22] p.14: test with: creatinine-based eGFR (offer testing for CKD (also applies to solitary functioning kidney))
does not apply because: requires age_group = child, but the patient has age not stated
text: Offer testing for CKD using eGFRcreatinine and ACR to children and young people with any of the following risk factors: • previous episode of acute kidney injury • solitary functioning kidney.

[C10] APPLIES ONLY IF (a condition that cannot be checked from the facts): [NICE NG203 1.1.15] grade [2021], p.11: test with: creatinine-based eGFR (offer testing if unexplained proteinuria is an incidental finding on a reagent strip)
met: applies to everyone with CKD
text: If unexplained proteinuria is an incidental finding on a reagent strip, offer testing for CKD using eGFRcreatinine and ACR.
only if: unexplained proteinuria is an incidental finding on a reagent strip

[C11] APPLIES ONLY IF (a condition that cannot be checked from the facts): [NICE NG203 1.1.8] grade [2008], p.8: test with: creatinine-based eGFR (repeat within 2 weeks in an adult not previously tested; allow for ±5% serum creatinine variability)
met: age_group = adult ✓; eGFR < 60.0 mL/min/1.73m² ✓
text: Confirm an eGFR result of less than 60 ml/min/1.73 m² in an adult not previously tested by repeating the test within 2 weeks. Allow for biological and analytical variability of serum creatinine (±5%) when interpreting changes in eGFR.
only if: not previously tested

[C12] APPLIES ONLY IF (a condition that cannot be checked from the facts): [NICE NG203 1.1.24] grade [2021], p.14: avoid / do not use: creatinine-based eGFR (do not use age, gender, ethnicity, or obesity (without metabolic syndrome, diabetes, or hypertension) as risk factors indicating testing for CKD)
met: applies to everyone with CKD
text: Do not use any of the following as risk factors indicating testing for CKD in adults, children and young people: • age • gender • ethnicity • obesity in the absence of metabolic syndrome, diabetes or hypertension.
only if: the only reason for testing is age, gender, ethnicity or obesity alone

[C13] APPLIES ONLY IF (a condition that cannot be checked from the facts): [NICE NG203 1.3.4] grade [2008, amended 2014], p.21: test with: creatinine-based eGFR (repeat GFR within 2 weeks in adults with a new finding of reduced GFR to exclude acute deterioration (e.g. AKI or starting RAS antagonist))
met: age_group = adult ✓
text: Take the following steps to identify the rate of progression of CKD: • Obtain a minimum of 3 GFR estimations over a period of not less than 90 days. • In adults with a new finding of reduced GFR, repeat the GFR within 2 weeks to exclude causes of acute deterioration of GFR. For example, acute kidney injury or starting renin–angiotensin system antagonist therapy.
only if: new finding of reduced GFR

[C14] APPLIES ONLY IF (a condition that cannot be checked from the facts): [NICE NG203 1.1.21] grade [2021], p.13: test with: creatinine-based eGFR (offer testing for CKD in adults with multisystem diseases with potential kidney involvement (e.g. SLE) or incidental proteinuria)
met: age_group = adult ✓
text: Offer testing for CKD using eGFRcreatinine and ACR to adults with any of the following risk factors: • diabetes • hypertension • previous episode of acute kidney injury • cardiovascular disease (ischaemic heart disease, chronic heart failure, peripheral vascular disease or cerebral vascular disease) • structural renal tract disease, recurrent renal calculi or prostatic hypertrophy • multisystem diseases with potential kidney involvement, for example, systemic lupus erythematosus • gout • family
only if: multisystem diseases with potential kidney involvement or incidental proteinuria

[C15] WHY (guideline rationale): [NICE NG203 rationale, p.28] New evidence found a UK validation of the 4-variable Kidney Failure Risk Equation for adults, which can be used as one of the referral criteria (5-year risk of needing renal replacement therapy greater than 5%). The results of both the validation study and cost-effectiveness modelling undertaken for the guideline showed using this equation and threshold as a referral criteria (rather than an eGFR threshold) was likely to be both more sensitive and more specific than the criteria in the 2014 NICE guideline, meaning people who will progress to needing renal replacement therapy are identified earlier, and there are fewer unnecessary referrals to secondary care. The benefits of this approach ove

[C16] WHY (guideline rationale): [NICE NG203 rationale, p.29] If the 4-variable Kidney Failure Risk Equation can be built into laboratory computer systems, as part of how eGFR and ACR results are returned to GPs, there should be no difficulty in implementing the recommendations. Because the calculation requires both an eGFR and ACR value, it can only be produced if the GP requests both those measurements. These recommendations are intended to provide additional information to supplement eGFR and ACR values, rather than changing how often these values are requested by GPs. There may be particular difficulties for laboratories that store eGFR and ACR values on separate systems that cannot automatically communicate. In this situation, calculations may hav

[C17] WHY (guideline rationale): [NICE NG203 rationale, p.20] Most of the evidence showed that with eGFR decline, the risk of kidney disease progression and mortality increases, and this risk increases with the rate of eGFR decline. The committee agreed this is observed in clinical practice and any person presenting with an increase in eGFR decline would be monitored more frequently. The committee reviewed the recommendations and agreed that they are consistent with the evidence and clinical practice. They agreed to clarify monitoring by stating that repeat assessment is to be agreed with each person with or at risk of CKD. The committee agreed that the frequency of monitoring they recommended was a minimum level and that more frequent monitoring would

[C18] WHY (guideline rationale): [NICE NG203 rationale, p.10] For children and young people with CKD, there was no evidence for the accuracy of measuring albumin:creatinine ratio (ACR) compared with protein:creatinine ratio (PCR) to quantify proteinuria. The committee discussed the recommendations for adults and agreed that, overall, these fit well with current practice and can be recommended for children and young people as well. The committee discussed the eGFR threshold recommended for quantifying urinary albumin or urinary protein loss in adults without diabetes. They agreed that this threshold is not appropriate for children and young people because any reduction in GFR in this population would prompt measuring proteinuria. Therefore, for children

[C19] OTHER RETRIEVED GUIDELINE TEXT (not checked against this patient; use only as background): [NICE NG203 1.1.5, p.8] Clinical laboratories should report eGFR either as a whole number if it is 90 ml/ min/1.73 m² or less, or as 'greater than 90 ml/min/1.73 m²'.

[C20] OTHER RETRIEVED GUIDELINE TEXT (not checked against this patient; use only as background): [NICE NG203 1.1.8, p.8] Confirm an eGFR result of less than 60 ml/min/1.73 m² in an adult not previously tested by repeating the test within 2 weeks. Allow for biological and analytical variability of serum creatinine (±5%) when interpreting changes in eGFR.

REFERENCE:
Repeat the test within 2 weeks to confirm it, allowing for about ±5% biological and analytical variability of serum creatinine.

ANSWER:
[NICE NG203 1.1.8] recommends repeating the eGFR test within 2 weeks to confirm a result below 60 ml/min/1.73 m² in an adult who has never been tested before. If the patient has not been previously tested, this recommendation applies. If the patient has been previously tested, the recommendation from [NICE NG203 1.3.4] suggests obtaining a minimum of 3 GFR estimations over a period of not less than 90 days to identify the rate of CKD progression, but this is more comprehensive and may not be necessary for a single initial test result.

---

### R084
QUESTION:
A 79-year-old with CKD G5 (eGFR 11) tells you he does not want dialysis or a transplant. What does KDIGO 2024 advise?

CONTEXT (15 items):
[C1] APPLIES TO THIS CASE: [KDIGO 2024 PP3.2.1] grade n/a, p.41: refer for: multidisciplinary care (psychologists, renal dietitians or accredited nutrition providers, pharmacists, physical and occupational therapy, and smoking cessation programs where indicated and available)
met: applies to everyone with CKD
text: Encourage people with CKD to undertake physical activity compatible with cardiovascular health, tolerance, and level of frailty; achieve an optimal body mass index (BMI); and not to use tobacco products. Referral to providers and programs (e.g., psychologists, renal dietitians or accredited nutrition providers, pharmacists, physical and occupational therapy, and smoking cessation programs) should be offered where indicated and available.

[C2] APPLIES TO THIS CASE: [KDIGO 2024 PP5.3.1] grade n/a, p.52: refer for: multidisciplinary care (enable access to patient-centered multidisciplinary care team (dietary counseling, medication management, education, KRT modalities, transplant, dialysis access, ethical/psychological/social care))
met: applies to everyone with CKD
text: Enable access to a patient-centered multidisciplinary care team consisting of dietary counseling, medication management, education, and counseling about different KRT modalities, transplant options, dialysis access surgery, and ethical, psychological, and social care for people with CKD.

[C3] APPLIES TO THIS CASE: [KDIGO 2024 PP3.1.1] grade n/a, p.41: advise on: multidisciplinary care (comprehensive treatment strategy to reduce risks of progression of CKD and its associated complications)
met: applies to everyone with CKD
text: Treat people with CKD with a comprehensive treatment strategy to reduce risks of progression of CKD and its associated complications (Figure 17). Impact on CKD pathophysiology

[C4] WOULD APPLY DEPENDING ON UNKNOWN FACTS: [KDIGO 2024 PP2.2.1] grade n/a, p.41: refer for: referral to nephrology (5-year kidney failure risk 3–5% can be used, in addition to eGFR/ACR criteria)
met: applies to everyone with CKD
text: A 5-year kidney failure risk of 3%–5% can be used to determine need for nephrology referral in addition to criteria based on eGFR or urine ACR, and other clinical considerations.
applies only if: kfre_5yr ≥ 3.0 % (not known for this patient)

[C5] WOULD APPLY DEPENDING ON UNKNOWN FACTS: [KDIGO 2024 PP2.2.2] grade n/a, p.41: refer for: multidisciplinary care (2-year kidney failure risk >10% to determine timing of multidisciplinary care in addition to eGFR-based criteria and other clinical considerations)
met: applies to everyone with CKD
text: A 2-year kidney failure risk of >10% can be used to determine the timing of multidisciplinary care in addition to eGFR-based criteria and other clinical considerations.
applies only if: kfre_2yr > 10.0 % (not known for this patient)

[C6] DOES NOT APPLY TO THIS PATIENT (a stated fact rules it out): [KDIGO 2024 PP5.1.2] p.51: refer for: referral to nephrology (persistent hematuria)
does not apply because: requires age_group = child, but the patient has age not stated
text: Refer children and adolescents to specialist kidney care services in the following circumstances: • an ACR of 30 mg/g (3 mg/mmol) or a PCR of 200 mg/g (20 mg/mmol) or more, confirmed on a repeat first morning void sample, when well and not during menstruation, • persistent hematuria, • any sustained decrease in eGFR, • hypertension, • kidney outflow obstruction or anomalies of the kidney and urina

[C7] APPLIES ONLY IF (a condition that cannot be checked from the facts): [KDIGO 2024 PP5.5.2] grade n/a, p.53: advise on: multidisciplinary care (support comprehensive conservative management as an option for people choosing not to pursue KRT)
met: applies to everyone with CKD
text: Support comprehensive conservative management as an option for people who choose not to pursue KRT.
only if: chooses not to pursue KRT

[C8] APPLIES ONLY IF (a condition that cannot be checked from the facts): [KDIGO 2024 PP5.2.3.3] grade n/a, p.52: refer for: multidisciplinary care (enable availability of appropriate medical nutrition therapy ideally under renal dietitians or accredited nutrition providers)
met: applies to everyone with CKD
text: Enable availability of appropriate medical nutrition therapy for people with signs of malnutrition, ideally under the supervision of renal dietitians or accredited nutrition providers if not available.
only if: signs of malnutrition

[C9] APPLIES ONLY IF (a condition that cannot be checked from the facts): [KDIGO 2024 PP5.1.1] grade n/a, p.51: refer for: referral to nephrology (refer to specialist kidney care services in the circumstances listed in Figure 48)
met: age_group = adult ✓
text: Refer adults with CKD to specialist kidney care services in the circumstances listed in Figure 48. Circumstances category
only if: circumstances listed in Figure 48

[C10] WHY (guideline rationale): [KDIGO 2024 rationale, p.83] Although the relative benefits of medications such as SGLT2i may appear similar across subgroups, the actual benefit on specific outcomes is highest among people who have the higher absolute risks for that outcome.403 Risk prediction equations can be used to better identify these people and perform better than healthcare a Kidney failure replacement therapy risk among patients b Risk of 40% decline in eGFR among patients with eGFR >15 ml/min/1.73 m² (N=1,365,272) 20%–40%: dialysis access/transplant CKD G3aA1 G3bA1 G4A1 G5A1 G3aA2 G3bA2 G4A2 G5A2 G3aA3 G3bA3 G4A3 G5A3 stage CKD categories substantially overlapping multiple risk ranges Risk of eGFR 40% decline (%) 2-year risk of KFRE (%) with

[C11] WHY (guideline rationale): [KDIGO 2024 rationale, p.90] • Prevention and treatment of clinical symptoms and signs (including blood pressure) • Maximize health-related quality of life, physical function, capacity to work, and ability to socialize • Appropriate monitoring and treatment of laboratory abnormalities of CKD associated with implications for health (e.g., anemia, CKD-MBD, potassium disorders, acidosis) • Minimize risk of progression to kidney failure • Manage risk and appropriate treatment of complications, including cardiovascular diseases, hospitalization, gout, infections, etc. Figure 17 | Chronic kidney disease (CKD) treatment and risk modification. CKD-MBD, chronic kidney disease-mineral and bone disorders. tolerated dose (if HTN) r

[C12] WHY (guideline rationale): [KDIGO 2024 rationale, p.86] Pediatric considerations. Work from the CKiD group (2015) provides a risk calculator for disease progression, using age, sex, glomerular versus nonglomerular disease, eGFR, hypertension and laboratory parameters (calculator available at https://www. Figure 15 | Transition from an estimated glomerular filtration rate (eGFR)-based to a risk-based approach to chronic kidney disease care. KF, kidney failure.

[C13] WHY (guideline rationale): [KDIGO 2024 rationale, p.90] This chapter provides evidence-based guidelines to support holistic management of the risks associated with CKD (Figure 18). Previously published KDIGO clinical practice guidelines for the management of BP, diabetes, lipids, anemia, and CKD-MBD in CKD are available and support our statements.19–21,23,436 This chapter also describes certain laboratory abnormalities including bicarbonate, potassium, and uric acid, together with a summary of the observed ranges associated with different stages of CKD

[C14] OTHER RETRIEVED GUIDELINE TEXT (not checked against this patient; use only as background): [KDIGO 2024 R3.15.1.1, p.47] In adults aged ≥50 years with eGFR <60 ml/min per 1.73 m² but not treated with chronic dialysis or kidney transplantation (GFR categories G3a–G5), we recommend treatment with a statin or statin/ezetimibe combination (1A).

[C15] OTHER RETRIEVED GUIDELINE TEXT (not checked against this patient; use only as background): [KDIGO 2024 R3.15.1.2, p.47] In adults aged ≥50 years with CKD and eGFR ≥60 ml/min per 1.73 m² (GFR categories G1–G2), we recommend treatment with a statin (1B).

REFERENCE:
Make sure he has been informed about the options for kidney replacement therapy and comprehensive conservative care, and support comprehensive conservative management as an option since he chooses not to pursue KRT.

ANSWER:
KDIGO 2024 advises referring the patient to multidisciplinary care, including psychologists, renal dietitians or accredited nutrition providers, pharmacists, physical and occupational therapy, and smoking cessation programs where indicated and available [KDIGO 2024 PP3.2.1]. Additionally, the patient should be encouraged to undertake physical activity compatible with cardiovascular health, tolerance, and level of frailty, and achieve an optimal body mass index (BMI), and not use tobacco products [KDIGO 2024 PP3.1.1]. Since the patient does not want dialysis or a transplant, KDIGO 2024 also supports comprehensive conservative management as an option [KDIGO 2024 PP5.5.2]. If the patient has signs of malnutrition, appropriate medical nutrition therapy should be enabled, ideally under the supervision of renal dietitians or accredited nutrition providers [KDIGO 2024 PP5.2.3.3].

---

### R085
QUESTION:
An 86-year-old with CKD G4 and anaemia of CKD has several serious comorbidities. Should ESA treatment be given?

CONTEXT (6 items):
[C1] NICE NG203 1.8.4 | 1.8 Managing anaemia
ESAs need not be administered if the presence of comorbidities, or the prognosis, is likely to negate the benefits of correcting the anaemia.

[C2] NICE NG203 1.9.6 | 1.9 Assessing and optimising erythropoiesis in
Agree a treatment plan between the prescriber and the person with anaemia of CKD that ensures ESA therapy is clinically effective, consistent and safe. The plan should be person-centred and include: • continuity of medicine supply • flexibility of where the medicine is delivered and administered • the person's lifestyle and preferences • cost of medicine supply • desire for self-care if appropriate • regular review of the plan in light of changing needs.

[C3] NICE NG203 1.9.1 | 1.9 Assessing and optimising erythropoiesis in
Offer treatment with ESAs to adults, children and young people with anaemia of CKD who are likely to benefit in terms of quality of life and physical function.

[C4] NICE NG203 1.8.6 | 1.8 Managing anaemia
If a trial of ESA therapy is carried out, assess the effectiveness of the trial after an agreed interval. Agree with the person with anaemia of CKD (and their families and carers, if appropriate) whether or not to continue ESA therapy.

[C5] NICE NG203 1.9.4 | 1.9 Assessing and optimising erythropoiesis in
Discuss the choice of ESA with the person with anaemia of CKD when starting treatment and at subsequent review, taking into account: • the person's dialysis status • the route of administration • the local availability of ESAs • the lack of evidence comparing the efficacy of ESAs.

[C6] NICE NG203 1.8.1 | 1.8 Managing anaemia
ESA (erythropoietic stimulating agent) therapy should not be started in the presence of absolute iron deficiency without also managing the iron deficiency.

REFERENCE:
Comorbidities/prognosis clearly negate benefit: ESAs need not be administered (NICE 1.8.4). | Uncertain: Start a trial of anaemia correction with an ESA and assess its effectiveness after an agreed interval (NICE 1.8.5–1.8.6).

ANSWER:
Given the patient's comorbidities and the likely poor prognosis, ESA treatment need not be administered according to the guideline [NICE NG203 1.8.4]. However, a treatment plan should be agreed upon to ensure it is clinically effective, consistent, and safe [NICE NG203 1.9.6].
