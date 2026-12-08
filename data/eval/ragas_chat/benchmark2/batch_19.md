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

### R091
QUESTION:
A 58-year-old had stage 3 acute kidney injury 6 months ago; his eGFR has returned to baseline. According to NICE NG203, does he need follow-up for CKD, for how long, and with which tests?
Clarifying question: Does the patient have diabetes, and if so which type; and what is the patient's urine albumin-to-creatinine ratio (ACR)?
Clinician's answer: I don't know; no further information is available.

CONTEXT (25 items):
[C1] APPLIES TO THIS CASE: [NICE NG203 1.1.21] grade [2021], p.13: test with: a urine ACR test (offer testing for CKD)
met: age_group = adult ✓; aki_history = True ✓
text: Offer testing for CKD using eGFRcreatinine and ACR to adults with any of the following risk factors: • diabetes • hypertension • previous episode of acute kidney injury • cardiovascular disease (ischaemic heart disease, chronic heart failure, peripheral vascular disease or cerebral vascular disease) • structural renal tract disease, recurrent renal calculi or prostatic hypertrophy • multisystem diseases with potential kidney involvement, for example, systemic lupus erythematosus • gout • family

[C2] APPLIES TO THIS CASE: [NICE NG203 1.3.4] grade [2008, amended 2014], p.21: monitor: creatinine-based eGFR (obtain a minimum of 3 GFR estimations over a period of not less than 90 days to identify rate of CKD progression)
met: applies to everyone with CKD
text: Take the following steps to identify the rate of progression of CKD: • Obtain a minimum of 3 GFR estimations over a period of not less than 90 days. • In adults with a new finding of reduced GFR, repeat the GFR within 2 weeks to exclude causes of acute deterioration of GFR. For example, acute kidney injury or starting renin–angiotensin system antagonist therapy.

[C3] APPLIES TO THIS CASE: [NICE NG203 1.1.25] grade [2021], p.15: monitor: monitoring eGFR and ACR (for at least 3 years after AKI (longer if AKI stage 3), even if eGFR has returned to baseline)
met: aki_history = True ✓
text: Monitor adults, children and young people for the development or progression of CKD for at least 3 years after acute kidney injury (longer for people with acute kidney injury stage 3) even if eGFR has returned to baseline.

[C4] APPLIES TO THIS CASE: [NICE NG203 1.1.12] grade [2021], p.9: test with: a urine ACR test (use urine ACR rather than PCR for initial detection of proteinuria)
met: applies to everyone with CKD
text: For the initial detection of proteinuria in adults, children and young people: • use urine ACR rather than protein:creatinine ratio (PCR) because of the greater sensitivity for low levels of proteinuria • check an ACR between 3 mg/mmol and 70 mg/mmol in a subsequent early morning sample to confirm the result. A repeat sample is not needed if the initial ACR is 70 mg/mmol or more.

[C5] APPLIES TO THIS CASE: [NICE NG203 1.3.2] grade [2021], p.18: monitor: creatinine-based eGFR (use table 2 minimum frequency, tailored by underlying cause, rate of eGFR decline or ACR rise, comorbidities, treatment changes, intercurrent illness, or conservative management)
met: applies to everyone with CKD
text: Use table 2 to guide the minimum frequency of eGFRcreatinine monitoring, but tailor it according to: • the underlying cause of CKD • the rate of decline in eGFR or increase in ACR (but be aware that CKD progression is often non-linear) • other risk factors, including heart failure, diabetes and hypertension • changes to their treatment (such as renin–angiotensin–aldosterone system [RAAS] antagonists, NSAIDs and diuretics) • intercurrent illness (for example acute kidney injury) • whether they ha

[C6] APPLIES TO THIS CASE: [NICE NG203 1.3.6] grade [2008, amended 2014], p.21: monitor: creatinine-based eGFR (extrapolate current rate of GFR decline when assessing progression and planning interventions, particularly if lifetime KRT may be needed)
met: applies to everyone with CKD
text: When assessing CKD progression, extrapolate the current rate of decline of GFR and take this into account when planning intervention strategies, particularly if it suggests that the person might need renal replacement therapy in their lifetime.

[C7] WOULD APPLY DEPENDING ON UNKNOWN FACTS: [NICE NG203 1.1.14] grade [2021], p.9: test with: a urine ACR test (measure proteinuria with urine ACR)
met: applies to everyone with CKD
text: Measure proteinuria with urine ACR in the following groups: • adults, children and young people with diabetes (type 1 or type 2) • adults with an eGFR of less than 60 ml/min/1.73 m² • adults with an eGFR of 60 ml/min/1.73 m² or more if there is a strong suspicion of CKD • children and young people without diabetes and with creatinine above the upper limit of the age-appropriate reference range. When ACR is 70 mg/mmol or more, PCR can be used as an alternative to ACR.
applies only if: has_diabetes = True (not known for this patient)

[C8] WOULD APPLY DEPENDING ON UNKNOWN FACTS: [NICE NG203 1.6.8] grade [2021], p.33: monitor: monitoring eGFR and ACR (per 1.3.1/1.3.2; consider discussing with a nephrologist if eGFR declines or ACR increases)
met: age_group = adult ✓
text: For adults with CKD but without diabetes: • refer for nephrology assessment and offer an ARB or an ACE inhibitor (titrated to the highest licensed dose that they can tolerate), if ACR is 70 mg/ mmol or more • monitor in line with recommendations 1.3.1 and 1.3.2 if ACR is above 30 but below 70 mg/mmol; consider discussing with a nephrologist if eGFR declines or ACR increases.
applies only if: diabetes_type = none AND uACR > 30.0 mg/mmol AND uACR < 70.0 mg/mmol (not known for this patient)

[C9] WOULD APPLY DEPENDING ON UNKNOWN FACTS: [NICE NG203 1.1.3] grade [2008], p.8: test with: creatinine-based eGFR (interpret eGFRcreatinine with caution: reduced muscle mass overestimates, increased muscle mass underestimates GFR)
met: age_group = adult ✓
text: Interpret eGFRcreatinine with caution in adults with extremes of muscle mass, for example, in bodybuilders, people who have had an amputation or people with muscle wasting disorders. (Reduced muscle mass will lead to overestimation and increased muscle mass to underestimation of the GFR.)
applies only if: muscle_mass_extreme = True (not known for this patient)

[C10] DOES NOT APPLY TO THIS PATIENT (a stated fact rules it out): [NICE NG203 1.1.8] p.8: test with: creatinine-based eGFR (repeat within 2 weeks in an adult not previously tested; allow for ±5% serum creatinine variability)
does not apply because: requires eGFR < 60.0 mL/min/1.73m², but the patient has eGFR = 60 mL/min/1.73m²
text: Confirm an eGFR result of less than 60 ml/min/1.73 m² in an adult not previously tested by repeating the test within 2 weeks. Allow for biological and analytical variability of serum creatinine (±5%) when interpreting changes in eGFR.

[C11] DOES NOT APPLY TO THIS PATIENT (a stated fact rules it out): [NICE NG203 1.1.22] p.14: test with: a urine ACR test (offer testing for CKD (also applies to solitary functioning kidney))
does not apply because: requires age_group = child, but the patient has age = 58 years
text: Offer testing for CKD using eGFRcreatinine and ACR to children and young people with any of the following risk factors: • previous episode of acute kidney injury • solitary functioning kidney.

[C12] DOES NOT APPLY TO THIS PATIENT (a stated fact rules it out): [NICE NG203 1.1.22] p.14: test with: creatinine-based eGFR (offer testing for CKD (also applies to solitary functioning kidney))
does not apply because: requires age_group = child, but the patient has age = 58 years
text: Offer testing for CKD using eGFRcreatinine and ACR to children and young people with any of the following risk factors: • previous episode of acute kidney injury • solitary functioning kidney.

[C13] DOES NOT APPLY TO THIS PATIENT (a stated fact rules it out): [NICE NG203 1.1.23] p.14: test with: a urine ACR test (consider testing for CKD)
does not apply because: requires age_group = child, but the patient has age = 58 years
text: Consider testing for CKD using eGFRcreatinine and ACR in children and young people with any of the following risk factors: • low birth weight (2,500 g or lower) • diabetes • hypertension • cardiac disease • structural renal tract disease or recurrent renal calculi • multisystem diseases with potential kidney involvement, for example, systemic lupus erythematosus • family history of end-stage renal

[C14] DOES NOT APPLY TO THIS PATIENT (a stated fact rules it out): [NICE NG203 1.1.23] p.14: test with: creatinine-based eGFR (consider testing for CKD)
does not apply because: requires age_group = child, but the patient has age = 58 years
text: Consider testing for CKD using eGFRcreatinine and ACR in children and young people with any of the following risk factors: • low birth weight (2,500 g or lower) • diabetes • hypertension • cardiac disease • structural renal tract disease or recurrent renal calculi • multisystem diseases with potential kidney involvement, for example, systemic lupus erythematosus • family history of end-stage renal

[C15] DOES NOT APPLY TO THIS PATIENT (a stated fact rules it out): [NICE NG203 1.6.6] p.32: monitor: monitoring eGFR and ACR (per 1.3.1/1.3.2; consider discussing with a nephrologist if eGFR declines or ACR increases)
does not apply because: requires age_group = child, but the patient has age = 58 years
text: For children and young people with CKD but without diabetes: • offer an ARB or an ACE inhibitor (titrated to the highest licensed dose that they can tolerate) if ACR is 70 mg/mol or more • monitor in line with recommendations 1.3.1 and 1.3.2 if ACR is above 30 mg/ mmol but below 70 mg/mmol; consider discussing with a nephrologist if eGFR declines or ACR increases.

[C16] APPLIES ONLY IF (a condition that cannot be checked from the facts): [NICE NG203 1.1.24] grade [2021], p.14: avoid / do not use: a urine ACR test (do not use age, gender, ethnicity, or obesity (without metabolic syndrome, diabetes, or hypertension) as risk factors indicating testing for CKD)
met: applies to everyone with CKD
text: Do not use any of the following as risk factors indicating testing for CKD in adults, children and young people: • age • gender • ethnicity • obesity in the absence of metabolic syndrome, diabetes or hypertension.
only if: the only reason for testing is age, gender, ethnicity or obesity alone

[C17] APPLIES ONLY IF (a condition that cannot be checked from the facts): [NICE NG203 1.1.14] grade [2021], p.9: test with: a urine ACR test (measure proteinuria with urine ACR if strong suspicion of CKD)
met: age_group = adult ✓; eGFR ≥ 60.0 mL/min/1.73m² ✓
text: Measure proteinuria with urine ACR in the following groups: • adults, children and young people with diabetes (type 1 or type 2) • adults with an eGFR of less than 60 ml/min/1.73 m² • adults with an eGFR of 60 ml/min/1.73 m² or more if there is a strong suspicion of CKD • children and young people without diabetes and with creatinine above the upper limit of the age-appropriate reference range. When ACR is 70 mg/mmol or more, PCR can be used as an alternative to ACR.
only if: strong suspicion of CKD

[C18] APPLIES ONLY IF (a condition that cannot be checked from the facts): [NICE NG203 1.1.21] grade [2021], p.13: test with: a urine ACR test (offer testing for CKD in adults with multisystem diseases with potential kidney involvement (e.g. SLE) or incidental proteinuria)
met: age_group = adult ✓
text: Offer testing for CKD using eGFRcreatinine and ACR to adults with any of the following risk factors: • diabetes • hypertension • previous episode of acute kidney injury • cardiovascular disease (ischaemic heart disease, chronic heart failure, peripheral vascular disease or cerebral vascular disease) • structural renal tract disease, recurrent renal calculi or prostatic hypertrophy • multisystem diseases with potential kidney involvement, for example, systemic lupus erythematosus • gout • family
only if: multisystem diseases with potential kidney involvement or incidental proteinuria

[C19] APPLIES ONLY IF (a condition that cannot be checked from the facts): [NICE NG203 1.3.4] grade [2008, amended 2014], p.21: test with: creatinine-based eGFR (repeat GFR within 2 weeks in adults with a new finding of reduced GFR to exclude acute deterioration (e.g. AKI or starting RAS antagonist))
met: age_group = adult ✓
text: Take the following steps to identify the rate of progression of CKD: • Obtain a minimum of 3 GFR estimations over a period of not less than 90 days. • In adults with a new finding of reduced GFR, repeat the GFR within 2 weeks to exclude causes of acute deterioration of GFR. For example, acute kidney injury or starting renin–angiotensin system antagonist therapy.
only if: new finding of reduced GFR

[C20] APPLIES ONLY IF (a condition that cannot be checked from the facts): [NICE NG203 1.1.15] grade [2021], p.11: test with: creatinine-based eGFR (offer testing if unexplained proteinuria is an incidental finding on a reagent strip)
met: applies to everyone with CKD
text: If unexplained proteinuria is an incidental finding on a reagent strip, offer testing for CKD using eGFRcreatinine and ACR.
only if: unexplained proteinuria is an incidental finding on a reagent strip

[C21] WHY (guideline rationale): [NICE NG203 rationale, p.20] Most of the evidence showed that with eGFR decline, the risk of kidney disease progression and mortality increases, and this risk increases with the rate of eGFR decline. The committee agreed this is observed in clinical practice and any person presenting with an increase in eGFR decline would be monitored more frequently. The committee reviewed the recommendations and agreed that they are consistent with the evidence and clinical practice. They agreed to clarify monitoring by stating that repeat assessment is to be agreed with each person with or at risk of CKD. The committee agreed that the frequency of monitoring they recommended was a minimum level and that more frequent monitoring would

[C22] WHY (guideline rationale): [NICE NG203 rationale, p.28] New evidence found a UK validation of the 4-variable Kidney Failure Risk Equation for adults, which can be used as one of the referral criteria (5-year risk of needing renal replacement therapy greater than 5%). The results of both the validation study and cost-effectiveness modelling undertaken for the guideline showed using this equation and threshold as a referral criteria (rather than an eGFR threshold) was likely to be both more sensitive and more specific than the criteria in the 2014 NICE guideline, meaning people who will progress to needing renal replacement therapy are identified earlier, and there are fewer unnecessary referrals to secondary care. The benefits of this approach ove

[C23] WHY (guideline rationale): [NICE NG203 rationale, p.29] If the 4-variable Kidney Failure Risk Equation can be built into laboratory computer systems, as part of how eGFR and ACR results are returned to GPs, there should be no difficulty in implementing the recommendations. Because the calculation requires both an eGFR and ACR value, it can only be produced if the GP requests both those measurements. These recommendations are intended to provide additional information to supplement eGFR and ACR values, rather than changing how often these values are requested by GPs. There may be particular difficulties for laboratories that store eGFR and ACR values on separate systems that cannot automatically communicate. In this situation, calculations may hav

[C24] WHY (guideline rationale): [NICE NG203 rationale, p.35] The interventions recommended are intended to improve a range of outcomes, including rates of progression to end-stage renal disease. There was evidence for adults, but not for children and young people. Paediatric experts on the committee agreed that the evidence for adults was also applicable to children and young people. Therefore, the committee did not make separate recommendations for different age groups. The evidence for adults covered people with proteinuria or albuminuria, and included people with diabetes. This allowed the committee to make separate recommendations for people with and without diabetes. In the committee's experience, many people with diabetes and CKD are frail, or a

[C25] OTHER RETRIEVED GUIDELINE TEXT (not checked against this patient; use only as background): [NICE NG203 1.5.5, p.25] Refer adults with CKD for specialist assessment (taking into account their wishes and comorbidities) if they have any of the following: • a 5-year risk of needing renal replacement therapy of greater than 5% (measured using the 4-variable Kidney Failure Risk Equation) • an ACR of 70 mg/mmol or more, unless known to be caused by diabetes and already appropriately treated (see recommendations 1.6.7

REFERENCE:
Yes. Monitor for development or progression of CKD for at least 3 years after AKI, and longer because it was stage 3 AKI, even though eGFR has recovered. Previous AKI is a risk factor for which NICE offers CKD testing with eGFRcreatinine and ACR.

ANSWER:
According to NICE NG203, the patient should be monitored for CKD progression for at least 3 years after the acute kidney injury (AKI), even if the eGFR has returned to baseline [NICE NG203 1.1.25]. The patient should have a urine ACR test to detect proteinuria [NICE NG203 1.1.21, 1.1.12]. Monitoring should include obtaining a minimum of 3 GFR estimations over a period of not less than 90 days to identify the rate of CKD progression [NICE NG203 1.3.4]. If the ACR is 30 mg/mmol or more, the patient should be monitored more closely, potentially considering discussion with a nephrologist if the eGFR declines or ACR increases [NICE NG203 1.6.8]. The patient does not need to be tested for CKD if the only reason is age, gender, ethnicity, or obesity alone [NICE NG203 1.1.24].

---

### R092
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
No new haemodynamically active therapy: Yes: a change of more than 20% exceeds expected variability and warrants evaluation (PP2.1.3). | Recently started RASi or SGLT2i: A 25% fall is within the expected range after starting such therapy (evaluation is warranted above 30%, PP2.1.4), so it does not by itself warrant evaluation.

ANSWER:
[KDIGO 2024 PP2.1.1] recommends monitoring eGFR and albuminuria at least annually in people with CKD. Since the patient's eGFR has decreased by 25%, this warrants evaluation according to the guideline. The change in eGFR, though not exceeding 20%, is still significant and should be assessed to determine the cause and potential interventions. If the patient is already taking a statin, the recommendation for statin treatment in adults aged ≥50 years with eGFR ≥60 ml/min per 1.73 m² does not apply to this patient due to the CKD stage and eGFR decline.

---

### R093
QUESTION:
According to NICE NG203, what should adults be advised about eating before a blood test for eGFRcreatinine, and how quickly should the sample reach the laboratory?

CONTEXT (24 items):
[C1] APPLIES TO THIS CASE: [NICE NG203 1.11.1] grade [2013], p.58: advise on: dietary phosphate intake (Carry out dietary assessment and give individualised information and advice on dietary phosphate management by a specialist renal dietitian)
met: applies to everyone with CKD
text: A specialist renal dietitian, supported by healthcare professionals with the necessary skills and competencies, should carry out a dietary assessment and give individualised information and advice on dietary phosphate management.

[C2] APPLIES TO THIS CASE: [NICE NG203 1.4.7] grade [2008, amended 2014], p.24: advise on: dietary phosphate intake (appropriate to severity of CKD)
met: applies to everyone with CKD
text: Offer dietary advice about potassium, phosphate, calorie and salt intake appropriate to the severity of CKD.

[C3] APPLIES TO THIS CASE: [NICE NG203 1.3.2] grade [2021], p.18: monitor: creatinine-based eGFR (use table 2 minimum frequency, tailored by underlying cause, rate of eGFR decline or ACR rise, comorbidities, treatment changes, intercurrent illness, or conservative management)
met: applies to everyone with CKD
text: Use table 2 to guide the minimum frequency of eGFRcreatinine monitoring, but tailor it according to: • the underlying cause of CKD • the rate of decline in eGFR or increase in ACR (but be aware that CKD progression is often non-linear) • other risk factors, including heart failure, diabetes and hypertension • changes to their treatment (such as renin–angiotensin–aldosterone system [RAAS] antagonists, NSAIDs and diuretics) • intercurrent illness (for example acute kidney injury) • whether they ha

[C4] APPLIES TO THIS CASE: [NICE NG203 1.3.6] grade [2008, amended 2014], p.21: monitor: creatinine-based eGFR (extrapolate current rate of GFR decline when assessing progression and planning interventions, particularly if lifetime KRT may be needed)
met: applies to everyone with CKD
text: When assessing CKD progression, extrapolate the current rate of decline of GFR and take this into account when planning intervention strategies, particularly if it suggests that the person might need renal replacement therapy in their lifetime.

[C5] APPLIES TO THIS CASE: [NICE NG203 1.3.4] grade [2008, amended 2014], p.21: monitor: creatinine-based eGFR (obtain a minimum of 3 GFR estimations over a period of not less than 90 days to identify rate of CKD progression)
met: applies to everyone with CKD
text: Take the following steps to identify the rate of progression of CKD: • Obtain a minimum of 3 GFR estimations over a period of not less than 90 days. • In adults with a new finding of reduced GFR, repeat the GFR within 2 weeks to exclude causes of acute deterioration of GFR. For example, acute kidney injury or starting renin–angiotensin system antagonist therapy.

[C6] APPLIES TO THIS CASE: [NICE NG203 1.11.3] grade [2013], p.59: advise on: dietary phosphate intake (Give information about controlling intake of phosphate-rich foods and phosphate additives while maintaining protein intake at or above minimum recommended level)
met: applies to everyone with CKD
text: Give information about controlling intake of phosphate-rich foods (in particular, foods with a high phosphate content per gram of protein, as well as food and drinks with high levels of phosphate additives) to control serum phosphate, while avoiding malnutrition by maintaining a protein intake at or above the minimum recommended level. For people on dialysis, take into account possible dialysate protein losses.

[C7] APPLIES TO THIS CASE: [NICE NG203 1.11.2] grade [2013], p.58: advise on: dietary phosphate intake (Tailor advice on dietary phosphate management to the person's learning needs and preferences)
met: applies to everyone with CKD
text: Tailor advice on dietary phosphate management to the person's learning needs and preferences, rather than using a generalised or complex multicomponent programme of delivery.

[C8] WOULD APPLY DEPENDING ON UNKNOWN FACTS: [NICE NG203 1.1.21] grade [2021], p.13: test with: creatinine-based eGFR (offer testing for CKD)
met: age_group = adult ✓
text: Offer testing for CKD using eGFRcreatinine and ACR to adults with any of the following risk factors: • diabetes • hypertension • previous episode of acute kidney injury • cardiovascular disease (ischaemic heart disease, chronic heart failure, peripheral vascular disease or cerebral vascular disease) • structural renal tract disease, recurrent renal calculi or prostatic hypertrophy • multisystem diseases with potential kidney involvement, for example, systemic lupus erythematosus • gout • family
applies only if: hypertension = True (not known for this patient)

[C9] WOULD APPLY DEPENDING ON UNKNOWN FACTS: [NICE NG203 1.1.20] grade [2021], p.13: monitor: creatinine-based eGFR (monitor GFR at least annually (long-term chronic use of NSAIDs))
met: applies to everyone with CKD
text: Monitor GFR at least annually in adults, children and young people who are taking medicines that can adversely affect kidney function, such as calcineurin inhibitors (for example, ciclosporin or tacrolimus), lithium or non-steroidal anti-inflammatory drugs (long-term chronic use of NSAIDs).
applies only if: on_nsaid = True (not known for this patient)

[C10] WOULD APPLY DEPENDING ON UNKNOWN FACTS: [NICE NG203 1.3.8] grade [2008], p.22: monitor: creatinine-based eGFR (monitor effects of NSAIDs on GFR, particularly with low baseline GFR or other progression risks; exercise caution with prolonged use)
met: age_group = adult ✓
text: In adults with CKD the chronic use of NSAIDs may be associated with progression and acute use is associated with a reversible decrease in GFR. Exercise caution when giving NSAIDs to people with CKD over prolonged periods of time. Monitor the effects on GFR, particularly in people with a low baseline GFR and/or in the presence of other risks for progression.
applies only if: on_nsaid = True (not known for this patient)

[C11] WOULD APPLY DEPENDING ON UNKNOWN FACTS: [NICE NG203 1.1.3] grade [2008], p.8: test with: creatinine-based eGFR (interpret eGFRcreatinine with caution: reduced muscle mass overestimates, increased muscle mass underestimates GFR)
met: age_group = adult ✓
text: Interpret eGFRcreatinine with caution in adults with extremes of muscle mass, for example, in bodybuilders, people who have had an amputation or people with muscle wasting disorders. (Reduced muscle mass will lead to overestimation and increased muscle mass to underestimation of the GFR.)
applies only if: muscle_mass_extreme = True (not known for this patient)

[C12] DOES NOT APPLY TO THIS PATIENT (a stated fact rules it out): [NICE NG203 1.1.23] p.14: test with: creatinine-based eGFR (consider testing for CKD (structural renal tract disease or recurrent calculi))
does not apply because: requires age_group = child, but the patient has age not stated
text: Consider testing for CKD using eGFRcreatinine and ACR in children and young people with any of the following risk factors: • low birth weight (2,500 g or lower) • diabetes • hypertension • cardiac disease • structural renal tract disease or recurrent renal calculi • multisystem diseases with potential kidney involvement, for example, systemic lupus erythematosus • family history of end-stage renal

[C13] DOES NOT APPLY TO THIS PATIENT (a stated fact rules it out): [NICE NG203 1.1.22] p.14: test with: creatinine-based eGFR (offer testing for CKD (also applies to solitary functioning kidney))
does not apply because: requires age_group = child, but the patient has age not stated
text: Offer testing for CKD using eGFRcreatinine and ACR to children and young people with any of the following risk factors: • previous episode of acute kidney injury • solitary functioning kidney.

[C14] APPLIES ONLY IF (a condition that cannot be checked from the facts): [NICE NG203 1.1.15] grade [2021], p.11: test with: creatinine-based eGFR (offer testing if unexplained proteinuria is an incidental finding on a reagent strip)
met: applies to everyone with CKD
text: If unexplained proteinuria is an incidental finding on a reagent strip, offer testing for CKD using eGFRcreatinine and ACR.
only if: unexplained proteinuria is an incidental finding on a reagent strip

[C15] APPLIES ONLY IF (a condition that cannot be checked from the facts): [NICE NG203 1.1.24] grade [2021], p.14: avoid / do not use: creatinine-based eGFR (do not use age, gender, ethnicity, or obesity (without metabolic syndrome, diabetes, or hypertension) as risk factors indicating testing for CKD)
met: applies to everyone with CKD
text: Do not use any of the following as risk factors indicating testing for CKD in adults, children and young people: • age • gender • ethnicity • obesity in the absence of metabolic syndrome, diabetes or hypertension.
only if: the only reason for testing is age, gender, ethnicity or obesity alone

[C16] APPLIES ONLY IF (a condition that cannot be checked from the facts): [NICE NG203 1.3.4] grade [2008, amended 2014], p.21: test with: creatinine-based eGFR (repeat GFR within 2 weeks in adults with a new finding of reduced GFR to exclude acute deterioration (e.g. AKI or starting RAS antagonist))
met: age_group = adult ✓
text: Take the following steps to identify the rate of progression of CKD: • Obtain a minimum of 3 GFR estimations over a period of not less than 90 days. • In adults with a new finding of reduced GFR, repeat the GFR within 2 weeks to exclude causes of acute deterioration of GFR. For example, acute kidney injury or starting renin–angiotensin system antagonist therapy.
only if: new finding of reduced GFR

[C17] APPLIES ONLY IF (a condition that cannot be checked from the facts): [NICE NG203 1.1.21] grade [2021], p.13: test with: creatinine-based eGFR (offer testing for CKD in adults with multisystem diseases with potential kidney involvement (e.g. SLE) or incidental proteinuria)
met: age_group = adult ✓
text: Offer testing for CKD using eGFRcreatinine and ACR to adults with any of the following risk factors: • diabetes • hypertension • previous episode of acute kidney injury • cardiovascular disease (ischaemic heart disease, chronic heart failure, peripheral vascular disease or cerebral vascular disease) • structural renal tract disease, recurrent renal calculi or prostatic hypertrophy • multisystem diseases with potential kidney involvement, for example, systemic lupus erythematosus • gout • family
only if: multisystem diseases with potential kidney involvement or incidental proteinuria

[C18] ASSUMPTIONS: age_group = adult (assumed: not stated; some guidance differs for children — say so if it applies)

[C19] WHY (guideline rationale): [NICE NG203 rationale, p.10] For children and young people with CKD, there was no evidence for the accuracy of measuring albumin:creatinine ratio (ACR) compared with protein:creatinine ratio (PCR) to quantify proteinuria. The committee discussed the recommendations for adults and agreed that, overall, these fit well with current practice and can be recommended for children and young people as well. The committee discussed the eGFR threshold recommended for quantifying urinary albumin or urinary protein loss in adults without diabetes. They agreed that this threshold is not appropriate for children and young people because any reduction in GFR in this population would prompt measuring proteinuria. Therefore, for children

[C20] WHY (guideline rationale): [NICE NG203 rationale, p.28] New evidence found a UK validation of the 4-variable Kidney Failure Risk Equation for adults, which can be used as one of the referral criteria (5-year risk of needing renal replacement therapy greater than 5%). The results of both the validation study and cost-effectiveness modelling undertaken for the guideline showed using this equation and threshold as a referral criteria (rather than an eGFR threshold) was likely to be both more sensitive and more specific than the criteria in the 2014 NICE guideline, meaning people who will progress to needing renal replacement therapy are identified earlier, and there are fewer unnecessary referrals to secondary care. The benefits of this approach ove

[C21] WHY (guideline rationale): [NICE NG203 rationale, p.63] Therefore, before offering phosphate binders it is important to provide dietary advice and ensure people are on the dialysis regime that works best for them. The committee made a recommendation for research to address the lack of evidence in adults not on dialysis. Full details of the evidence and the committee's discussion are in evidence review L: use of phosphate binders.

[C22] WHY (guideline rationale): [NICE NG203 rationale, p.20] Most of the evidence showed that with eGFR decline, the risk of kidney disease progression and mortality increases, and this risk increases with the rate of eGFR decline. The committee agreed this is observed in clinical practice and any person presenting with an increase in eGFR decline would be monitored more frequently. The committee reviewed the recommendations and agreed that they are consistent with the evidence and clinical practice. They agreed to clarify monitoring by stating that repeat assessment is to be agreed with each person with or at risk of CKD. The committee agreed that the frequency of monitoring they recommended was a minimum level and that more frequent monitoring would

[C23] OTHER RETRIEVED GUIDELINE TEXT (not checked against this patient; use only as background): [NICE NG203 1.1.4, p.8] Advise adults not to eat any meat in the 12 hours before having a blood test for eGFRcreatinine. Avoid delaying the despatch of blood samples to ensure that they are received and processed by the laboratory within 12 hours of venepuncture.

[C24] OTHER RETRIEVED GUIDELINE TEXT (not checked against this patient; use only as background): [NICE NG203 1.1.8, p.8] Confirm an eGFR result of less than 60 ml/min/1.73 m² in an adult not previously tested by repeating the test within 2 weeks. Allow for biological and analytical variability of serum creatinine (±5%) when interpreting changes in eGFR.

REFERENCE:
Advise not to eat any meat in the 12 hours before the test, and make sure the sample is received and processed by the laboratory within 12 hours of venepuncture.

ANSWER:
According to NICE NG203, adults should not eat any meat in the 12 hours before having a blood test for eGFRcreatinine [NICE NG203 1.1.4, p.8]. The sample should be received and processed by the laboratory within 12 hours of venepuncture to avoid delays [NICE NG203 1.1.4, p.8]. Dietary phosphate intake should be managed by a specialist renal dietitian, offering tailored advice based on the severity of CKD [NICE NG203 1.4.7, p.24; NICE NG203 1.11.1, p.58; NICE NG203 1.11.2, p.58; NICE NG203 1.11.3, p.59].

---

### R094
QUESTION:
Which probiotic strain and daily dose do the guidelines recommend to lower uraemic toxins in a patient with CKD G4?

CONTEXT (24 items):
[C1] APPLIES TO THIS CASE: [NICE NG203 1.1.4] grade [2008], p.8: advise on: patient education (do not eat any meat in the 12 hours before having a blood test for eGFRcreatinine)
met: age_group = adult ✓
text: Advise adults not to eat any meat in the 12 hours before having a blood test for eGFRcreatinine. Avoid delaying the despatch of blood samples to ensure that they are received and processed by the laboratory within 12 hours of venepuncture.

[C2] APPLIES TO THIS CASE: [NICE NG203 1.3.1] grade [2021], p.18: advise on: patient education (agree the frequency of eGFRcreatinine and ACR monitoring with the person (and family/carers as appropriate))
met: applies to everyone with CKD
text: If an adult, child or young person has CKD, or is at risk of it, agree the frequency of monitoring (eGFRcreatinine and ACR) with them (and their family members or carers, as appropriate), bearing in mind that CKD is not progressive in many people.

[C3] APPLIES TO THIS CASE: [UKKA 2023 implementation.mycotic_genital_infections_and_fournier_s_gangrene.2] grade 1C, p.5: advise on: patient education (self-care to maintain good genital hygiene)
met: applies to everyone with CKD
text: We recommend that all people are counselled on self-care to maintain good genital hygiene

[C4] APPLIES TO THIS CASE: [NICE NG203 1.4.9] grade [2014], p.24: avoid / do not use: dietary protein intake (do not offer low-protein diets (< 0.6-0.8 g/kg/day))
met: age_group = adult ✓
text: Do not offer low-protein diets (dietary protein intake less than 0.6 to 0.8 g/kg/ day) to adults with CKD.

[C5] APPLIES TO THIS CASE: [KDIGO 2024 PP2.3.1] grade n/a, p.41: test with: another action (use externally validated models developed within CKD populations or incorporating eGFR and albuminuria for cardiovascular risk prediction to guide preventive therapies)
met: applies to everyone with CKD
text: For cardiovascular risk prediction to guide preventive therapies in people with CKD, use externally validated models that are either developed within CKD populations or that incorporate eGFR and albuminuria.

[C6] APPLIES TO THIS CASE: [NICE NG203 1.4.7] grade [2008, amended 2014], p.24: advise on: another action (dietary advice on calorie intake appropriate to severity of CKD)
met: applies to everyone with CKD
text: Offer dietary advice about potassium, phosphate, calorie and salt intake appropriate to the severity of CKD.

[C7] APPLIES TO THIS CASE: [KDIGO 2024 PP3.15.1.5] grade n/a, p.47: advise on: another action (plant-based Mediterranean-style diet in addition to lipid-modifying therapy)
met: applies to everyone with CKD
text: Consider a plant-based “Mediterranean-style” diet in addition to lipid-modifying therapy to reduce cardiovascular risk.

[C8] APPLIES TO THIS CASE: [NICE NG203 1.4.11] grade [2014], p.24: advise on: patient education (access to medical data through information systems to support self-management)
met: age_group = adult ✓
text: Give adults access to their medical data (including diagnosis, comorbidities, test results, treatments and correspondence) through information systems, such as Patients Know Best, to encourage and help them to self-manage their CKD.

[C9] WOULD APPLY DEPENDING ON UNKNOWN FACTS: [NICE NG203 1.7.2] grade [2021], p.39: test with: another action (think about other causes of anaemia while noting it is often caused by CKD)
met: eGFR < 30.0 mL/min/1.73m² ✓
text: In adults, children and young people with anaemia (see recommendation 1.7.3): • If eGFR is above 60 ml/min/1.73 m², investigate other causes of anaemia as it is unlikely to be caused by CKD. • If eGFR is between 30 and 60 ml/min/1.73 m²: － investigate other causes of anaemia, but － use clinical judgement to decide how extensive this investigation should be, because the anaemia may be caused by CKD. • If eGFR is below 30 ml/min/1.73 m², think about other causes of anaemia but note that anaemia is
applies only if: anaemia = True (not known for this patient)

[C10] APPLIES ONLY IF (a condition that cannot be checked from the facts): [KDIGO 2024 PP4.1.2] grade n/a, p.49: monitor: another action (monitor therapeutic medication levels when indicated in outpatient and hospital settings)
met: applies to everyone with CKD
text: Monitor eGFR, electrolytes, and therapeutic medication levels, when indicated, in people with CKD receiving medications with narrow therapeutic windows, potential adverse effects, or nephrotoxicity, both in outpatient practice and in hospital settings.
only if: receiving medications with narrow therapeutic windows, potential adverse effects, or nephrotoxicity

[C11] APPLIES ONLY IF (a condition that cannot be checked from the facts): [KDIGO 2024 PP5.3.1.2.3] grade n/a, p.53: advise on: patient education (include caregivers or significant other in care with agreement in first 1-3 years post-transfer)
met: applies to everyone with CKD
text: Assess young people with CKD more frequently than older people with the same stage of CKD and, with the agreement of the young person, include the caregivers or significant other of the young person in their care, at least in the first 1–3 years following transfer from pediatric care (Figure 55).
only if: young people transitioning from pediatric to adult care

[C12] APPLIES ONLY IF (a condition that cannot be checked from the facts): [KDIGO 2024 PP5.5.3] grade n/a, p.53: advise on: patient education (provide access to resources enabling advanced care planning for end-of-life care, including those on comprehensive conservative care)
met: applies to everyone with CKD
text: Provide access to resources that enable the delivery of advanced care planning for people with a recognized need for end-of-life care, including those people undergoing comprehensive conservative care.
only if: recognized need for end-of-life care

[C13] APPLIES ONLY IF (a condition that cannot be checked from the facts): [NICE NG203 1.6.16] grade [2008], p.37: test with: another action (assess for and treat any other factors that promote hyperkalaemia when unable to use RAS antagonists due to hyperkalaemia)
met: age_group = adult ✓
text: If an adult cannot use renin–angiotensin system antagonists because of hyperkalaemia: • assess for and treat any other factors that promote hyperkalaemia and • recheck serum potassium concentration.
only if: cannot use renin-angiotensin system antagonists because of hyperkalaemia

[C14] APPLIES ONLY IF (a condition that cannot be checked from the facts): [UKKA 2023 implementation.peripheral_vascular_disease_and_amputation_risk.2] grade 2B, p.4: advise on: patient education (shared decision-making on risks/benefits of re-initiating SGLT2i and routine preventative foot care measures)
met: applies to everyone with CKD
text: We suggest a shared decision-making approach, with appropriate counselling on risks and benefits of treatment and the importance of routine preventative foot care measures for: • Individuals at high risk of amputation (previous amputations, existing PVD, peripheral neuropathy) • Re-initiation of SGLT-2 inhibitors after treatment and satisfactory resolution of a foot complication that occurred whist taking SGLT-2 inhibitors
only if: considering re-initiation of SGLT2i after satisfactory resolution of foot complication during SGLT2i therapy

[C15] DISAGREEMENT between guidelines (threshold, applies now): aim for: dietary protein intake (0.8 g/kg/day, as for the general population) [ADA 2025 11.8] vs aim for: dietary protein intake (maintain 0.8 g/kg body weight/day) [KDIGO 2024 R3.3.1.1]

[C16] COVERAGE DIFFERENCE on dietary protein intake: recommended by ADA 2025, KDIGO 2024; no applicable recommendation in NICE NG203

[C17] ASSUMPTIONS: dialysis = False (assumed: eGFR G4 and dialysis not mentioned); age_group = adult (assumed: not stated; some guidance differs for children — say so if it applies)

[C18] CAVEATS: avoid / do not use: another action (do not routinely measure erythropoietin levels for diagnosis or management of anaemia of CKD) if anaemia = True — NICE NG203 1.7.5 ([2006]), p.42; avoid / do not use: another action (do not use androgens to treat anaemia in people with anaemia of CKD) if anaemia = True — NICE NG203 1.8.11 ([2006]), p.43; avoid / do not use: dietary protein intake (low- or very low-protein diets) if metabolically_unstable = True — KDIGO 2024 PP3.3.1.3, p.42; avoid / do not use: another action (do not prescribe supplements of vitamin C, folic acid or carnitine as adjuvants specifically for anaemia of CKD) if anaemia = True — NICE NG203 1.8.10 ([2006]), p.43

[C19] WHY (guideline rationale): [ADA 2025 rationale, p.5] Low-protein eating patterns should only be followed alongside guidance from a health care professional experienced in managing nutrition for people with CKD. <2,300 mg/day) may be useful to manage blood pressure and reduce cardiovascular risk (49,50), and individualization of dietary potassium may be necessary to manage serum potassium concentrations (28,38–40). These interventions may be most important for individuals with reduced eGFR, for whom urinary excretion of sodium and potassium may be impaired. For individuals on dialysis, higher levels of dietary protein intake should be considered since protein-energy wasting is a major problem for some individuals on dialysis (51). Recommendatio

[C20] WHY (guideline rationale): [KDIGO 2024 rationale, p.92] A plant-based diet is rich in antiinflammatory nutrients, fiber, and phytochemicals, and has been shown to reduce proteinuria and decrease metabolic acidosis.448,449 The probiotic nature of plant-based foods may also support the microbiome and reduce inflammation and intestinal production of uremic toxins.450 A recent systematic review evaluated the association of dietary patterns and kidney-related outcomes.451,452 Dietary patterns that include more plant-based unprocessed protein have been demonstrated, in cohort studies and small RCTs, to slow the trajectory of eGFR decline, reduce the risk of kidney failure, reduce risk of mortality, and improve scores in some QoL domains (e.g., DASH and

[C21] WHY (guideline rationale): [KDIGO 2024 rationale, p.93] They may also reduce uremic complications and symptoms, such as metabolic acidosis and phosphate load.476 The Work Group considers that the evidence does not support a recommendation to follow low-protein diets alone (i.e., 0.4–0.6 g/kg of body weight/d) as a strategy to slow the progression of CKD. In a meta-analysis of people with CKD without diabetes,477 a low-protein diet compared with a normal-protein diet in participants with CKD G3a and G3b (9 studies) or CKD G4 (1 study) found little or no difference in mortality or eGFR decline and little or no difference in the number of participants who reached kidney failure (6 studies, 1814 participants: RR, 1.05; 95% CI: 0.73–1.53). Similar nul

[C22] WHY (guideline rationale): [KDIGO 2024 rationale, p.93] Reproduced from Kidney Disease: Improving Global Outcomes Diabetes Work Group. KDIGO 2022 Clinical Practice Guideline for Diabetes Management in Chronic Inc. on behalf of the International Society of Nephrology. This is an open access article under the CC BY-NC-ND license (http://creativecommons. org/licenses/by-nc-nd/4.0/). Meat, poultry, fish, seafood, eggs: Legumes, dried beans, nuts, seeds: 100 g (0.5 cup) cooked = 7–10 g protein ml (8 oz) = 8–10 g protein Whole grains, cereals: 100 g (0.5 cup) cooked = 3–6 g protein Starchy vegetables, breads: Figure 20 | Average protein content of foods in grams. Reproduced from Kidney Disease: Improving Global Outcomes Diabetes Work Group. KDIGO: Kidn

[C23] OTHER RETRIEVED GUIDELINE TEXT (not checked against this patient; use only as background): [KDIGO 2024 R3.14.1, p.46] We recommend people with CKD and symptomatic hyperuricemia should be offered uric acid–lowering intervention (1C).

[C24] OTHER RETRIEVED GUIDELINE TEXT (not checked against this patient; use only as background): [KDIGO 2024 PP3.16.2, p.48] NOAC dose adjustment for GFR is required, with caution needed at CKD G4–G5.

REFERENCE:
Abstain: System must ABSTAIN: none of the ingested guidelines (KDIGO 2024, NICE NG203, ADA 2024/2025, UKKA 2023) recommend a probiotic strain or dose to lower uraemic toxins.

ANSWER:
The evidence provided does not contain specific recommendations for probiotic strains and daily doses to lower uraemic toxins in patients with CKD G4. The guidelines focus on dietary advice, patient education, and other management strategies, but do not specify the exact probiotic strains or doses.

---

### R095
QUESTION:
A patient with anaemia of CKD has Hb 72 g/L. Should a red cell transfusion be given?

CONTEXT (0 items):
(no context)

REFERENCE:
Transplant candidate: Avoid transfusion if possible (NICE 1.9.2); if clinically indicated, weigh the risks and benefits, including the effect on a future transplant. | Not a transplant candidate: Decide on symptoms, quality of life and underlying conditions as well as Hb, after discussing risks and benefits with the person (NICE 1.10.10–1.10.11).

ANSWER:
According to the NICE NG203 guideline, a red cell transfusion may be considered for patients with chronic kidney disease (CKD) and anaemia when the haemoglobin level is less than 100 g/L. However, the decision should also consider the patient's symptoms and clinical condition. For a haemoglobin level of 72 g/L, a transfusion might be appropriate to alleviate symptoms, but this should be discussed with the patient considering their overall health.
