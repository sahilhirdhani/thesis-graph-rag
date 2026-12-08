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

### R156
QUESTION:
A 30-year-old with IgA nephropathy has eGFR 85 and ACR 60 mg/mmol. Can the general CKD kidney-failure risk equation be relied on for his prognosis, according to KDIGO 2024?

CONTEXT (0 items):
(no context)

REFERENCE:
Not reliably. Risk equations developed for CKD G3–G5 may not be valid in G1–G2 (his eGFR is 85), and for IgA nephropathy KDIGO advises using disease-specific, externally validated prediction equations.

ANSWER:
Insufficient evidence from the KDIGO 2024 guidelines specifically addresses the use of the CKD kidney-failure risk equation for individuals with IgA nephropathy. The guidelines primarily focus on general CKD management and do not provide detailed recommendations for specific subgroups such as those with IgA nephropathy.

---

### R157
QUESTION:
A 58-year-old had stage 3 acute kidney injury 6 months ago; his eGFR has returned to baseline. According to NICE NG203, does he need follow-up for CKD, for how long, and with which tests?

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
According to NICE NG203, the patient should be tested for CKD using a urine ACR test [NICE NG203 1.1.21 2021, p.13] due to his history of acute kidney injury. The patient should also have his creatinine-based eGFR monitored [NICE NG203 1.3.4 2008, amended 2014, p.21] to identify the rate of CKD progression. Monitoring should continue for at least 3 years after the acute kidney injury [NICE NG203 1.1.25 2021, p.15], even if his eGFR has returned to baseline. If the patient's ACR is 70 mg/mmol or more, he should be referred for nephrology assessment and offered an ARB or ACE inhibitor [NICE NG203 1.6.8 2021, p.33] if he does not have diabetes. If the ACR is between 30 and 70 mg/mmol, monitoring should be tailored according to the patient's risk factors [NICE NG203 1.3.2 2021, p.18].

---

### R158
QUESTION:
A 58-year-old had stage 3 acute kidney injury 6 months ago; his eGFR has returned to baseline. According to NICE NG203, does he need follow-up for CKD, for how long, and with which tests?

CONTEXT (6 items):
[C1] NICE NG203 1.1.25 | 1.1 Investigations for chronic kidney disease
Monitor adults, children and young people for the development or progression of CKD for at least 3 years after acute kidney injury (longer for people with acute kidney injury stage 3) even if eGFR has returned to baseline.

[C2] KDIGO 2024 | 2.2 Risk prediction in people with CKD > Special considerations
The Work Group recognizes that the progression of CKD can occur at all severities, and that in earlier stages of disease (G1–G3), large declines in eGFR can occur in 2- to 5-year time frames without reaching kidney failure (Figure 16424). Risk prediction models developed in populations with later stages of CKD are not accurate in CKD G1–G2, whereas alternative, accurate, externally validated risk prediction equations have been developed for predicting 40% decline in eGFR or kidney failure at all stages of CKD. For this Patient profile: 50-year-old male with diabetes, eGFR 80 ml/min per 1.73 m², urine ACR 1 g/g Kidney failure risk: 0.07% over 2 years, 0.23% over 5 years CKD progression risk: 10.4% over 3 years Risk (%) referral wait times, particularly for high-risk individuals. In other clinical settings with relatively scarce access to nephrology care, these thresholds should be adjusted to ensure that wait times are acceptable for local standards.421 Discussion of risk should also consider the individual person, their comorbidities, and their risk of death from other causes.

[C3] NICE NG203 1.5.5 | 1.5 Risk assessment, referral criteria and shared
Refer adults with CKD for specialist assessment (taking into account their wishes and comorbidities) if they have any of the following: • a 5-year risk of needing renal replacement therapy of greater than 5% (measured using the 4-variable Kidney Failure Risk Equation) • an ACR of 70 mg/mmol or more, unless known to be caused by diabetes and already appropriately treated (see recommendations 1.6.7 to 1.6.10) • an ACR of more than 30 mg/mmol (ACR category A3), together with haematuria • a sustained decrease in eGFR of 25% or more and a change in eGFR category within 12 months • a sustained decrease in eGFR of 15 ml/min/1.73 m² or more per year • hypertension that remains poorly controlled (above the person's individual target) despite the use of at least 4 antihypertensive medicines at therapeutic doses (see also NICE's guideline on hypertension in adults) • known or suspected rare or genetic causes of CKD • suspected renal artery stenosis.

[C4] NICE NG203 1.3.5 | 1.3 Frequency of monitoring
Be aware that adults with CKD are at increased risk of progression to end-stage renal disease if they have either of the following: • a sustained decrease in GFR of 25% or more over 12 months or • a sustained decrease in GFR of 15 ml/min/1.73 m² or more over 12 months.

[C5] NICE NG203 1.1.8 | 1.1 Investigations for chronic kidney disease
Confirm an eGFR result of less than 60 ml/min/1.73 m² in an adult not previously tested by repeating the test within 2 weeks. Allow for biological and analytical variability of serum creatinine (±5%) when interpreting changes in eGFR.

[C6] KDIGO 2024 PP2.1.3 | 2.1 Overview on monitoring for progression of CKD based upon GFR and ACR categories
For people with CKD, a change in eGFR of >20% on a subsequent test exceeds the expected variability and warrants evaluation.

REFERENCE:
Yes. Monitor for development or progression of CKD for at least 3 years after AKI, and longer because it was stage 3 AKI, even though eGFR has recovered. Previous AKI is a risk factor for which NICE offers CKD testing with eGFRcreatinine and ACR.

ANSWER:
Insufficient evidence is provided to determine the specific follow-up requirements for the patient. According to [NICE NG203 1.1.25], the patient should be monitored for at least 3 years after acute kidney injury stage 3. However, the guidelines do not specify the exact tests or frequency of follow-up for a patient whose eGFR has returned to baseline.

---

### R159
QUESTION:
A 45-year-old with CKD has haemoglobin 105 g/L and an eGFR of 70 ml/min/1.73 m². Should anaemia of CKD be assumed, and should erythropoietin levels be measured, according to NICE NG203?

CONTEXT (6 items):
[C1] NICE NG203 1.7.2 | 1.7 Diagnosing and assessing anaemia
In adults, children and young people with anaemia (see recommendation 1.7.3): • If eGFR is above 60 ml/min/1.73 m², investigate other causes of anaemia as it is unlikely to be caused by CKD. • If eGFR is between 30 and 60 ml/min/1.73 m²: － investigate other causes of anaemia, but － use clinical judgement to decide how extensive this investigation should be, because the anaemia may be caused by CKD. • If eGFR is below 30 ml/min/1.73 m², think about other causes of anaemia but note that anaemia is often caused by CKD.

[C2] NICE NG203 | 1.7 Diagnosing and assessing anaemia > Why the committee made the 2021 recommendation
There was limited evidence showing that eGFR thresholds below 60 ml/min/1.73 m² could be used to identify anaemia as being due to CKD. The committee questioned the applicability of this evidence because the studies did not rule out other causes of anaemia (which is usually done in practice). The limited evidence meant that the committee was unable to recommend specific thresholds or probabilities. Instead, they used the available evidence and their expertise to specify ranges of GFR indicating that anaemia is more or less likely to be caused by CKD. When anaemia may have other causes (such as gastrointestinal bleeding and certain cancers), investigating further will increase the chance of the real cause being identified and treated. Clinical judgement is needed on how extensively to look for other causes when eGFR is between 30 and 60 ml/min/1.73 m². Healthcare professionals will need to balance the risks of: • putting people through extensive and unnecessary investigations when their anaemia is caused by CKD • missing the real cause of their anaemia by assuming it is caused by CKD. The committee agreed that when eGFR is below 30 ml/min/1.73 m², anaemia is more likely to be caused by CKD. However, healthcare professionals should still use their clinical judgement and think about people's circumstances when deciding whether further assessment is needed.

[C3] NICE NG203 1.7.1 | 1.7 Diagnosing and assessing anaemia
Consider investigating and managing anaemia in adults, children and young people with CKD if: • their haemoglobin (Hb) level falls to 110 g/litre or less (or 105 g/litre or less if younger than 2 years) or • they develop symptoms attributable to anaemia (such as tiredness, shortness of breath, lethargy and palpitations).

[C4] NICE NG203 | 1.7 Diagnosing and assessing anaemia > Why the committee made the 2021 recommendation
Only 1 study included people with diabetes, and no studies included children and young people. However, the recommendations still apply to these populations, because other causes of anaemia would be ruled out before attributing the anaemia to CKD. The committee noted a need for further research on the diagnostic test accuracy of different eGFR thresholds, particularly for eGFR thresholds of 30 and 60 ml/min/ 1.73 m². They highlighted that in clinical practice, an eGFR threshold of 45 ml/min/ 1.73 m² can also trigger investigation into anaemia due to CKD, but limited evidence was identified for the diagnostic accuracy of this threshold. The committee made a recommendation for research on the diagnostic accuracy of these specific eGFR thresholds for determining the likelihood of anaemia being CKD related. Full details of the evidence and the committee's discussion are in evidence review I: eGFR threshold for the investigation of anaemia due to CKD.

[C5] NICE NG203 1.7.5 | 1.7 Diagnosing and assessing anaemia
Do not routinely measure erythropoietin levels for the diagnosis or management of anaemia in people with anaemia of CKD.

[C6] NICE NG203 1.9.11 | 1.9 Assessing and optimising erythropoiesis in
Do not routinely correct Hb to normal levels with ESAs in adults, children and young people with anaemia of CKD. • Typically maintain the aspirational Hb range between 100 and 120 g/litre for adults, young people and children aged 2 years and over, and between 95 and 115 g/litre for children under 2 years, reflecting the lower normal range in that age group. • To keep the Hb level within the aspirational range, do not wait until Hb levels are outside the aspirational range before adjusting treatment (for example, take action when Hb levels are within 5 g/litre of the range's limits). Follow the MHRA safety advice on recombinant human erythropoietins, particularly the advice to avoid Hb levels above 120 g/litre because of the increased risk of death and serious adverse cardiovascular events in people with CKD. People should have close monitoring to ensure that the lowest approved dose of ESA is used to provide adequate control of the anaemia symptoms.

REFERENCE:
No. With eGFR above 60 the anaemia is unlikely to be caused by CKD, so investigate other causes. Do not routinely measure erythropoietin levels for diagnosing or managing anaemia of CKD.

ANSWER:
Insufficient evidence is provided to definitively state whether anaemia of CKD should be assumed in this patient with an eGFR of 70 ml/min/1.73 m². The guideline suggests that at this eGFR level, other causes of anaemia should be investigated, but it does not provide a clear threshold for assuming CKD-related anaemia. Additionally, the guideline does not recommend measuring erythropoietin levels for the diagnosis or management of anaemia in people with CKD, but this may be context-dependent and not all causes of anaemia have been ruled out. More research is needed to establish specific eGFR thresholds for attributing anaemia to CKD.

---

### R160
QUESTION:
An 86-year-old with CKD G4 and anaemia of CKD has several serious comorbidities. Should ESA treatment be given?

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

[C12] WHY (guideline rationale): [NICE NG203 rationale, p.49] In the 2015 guideline, an aspirational Hb range between 100 and 120 g/litre was recommended for adults, young people and children aged 2 years and over. For children under 2 years, the Hb range was between 95 and 115 g/litre. These were based on evidence for adults. In 2020, the committee reviewed the evidence specifically for children and young people. The only evidence for this population came from a single small low-quality study, comparing the effects of a high and low Hb target on left ventricular mass index. No difference in effect was found. Given the lack of evidence, the committee agreed that the recommendations made in 2015 should not be changed. The 2015 guideline recommended usin

[C13] WHY (guideline rationale): [NICE NG203 rationale, p.49] Full details of the evidence and the committee's discussion are in evidence review J: aspirational haemoglobin target range for children and young people with CKD.

[C14] OTHER RETRIEVED GUIDELINE TEXT (not checked against this patient; use only as background): [NICE NG203 1.8.4, p.42] ESAs need not be administered if the presence of comorbidities, or the prognosis, is likely to negate the benefits of correcting the anaemia.

[C15] OTHER RETRIEVED GUIDELINE TEXT (not checked against this patient; use only as background): [NICE NG203 1.9.1, p.45] Offer treatment with ESAs to adults, children and young people with anaemia of CKD who are likely to benefit in terms of quality of life and physical function.

REFERENCE:
Comorbidities/prognosis clearly negate benefit: ESAs need not be administered (NICE 1.8.4). | Uncertain: Start a trial of anaemia correction with an ESA and assess its effectiveness after an agreed interval (NICE 1.8.5–1.8.6).

ANSWER:
Given the patient's comorbidities and CKD stage G4, the decision to start ESA treatment should consider the potential benefits and risks. [NICE NG203 1.8.4] advises against starting ESAs if comorbidities or prognosis are likely to negate the benefits. However, [NICE NG203 1.9.1] suggests offering ESAs if the patient is likely to benefit in terms of quality of life and physical function. If the patient's comorbidities or prognosis are uncertain, [NICE NG203 1.8.5] recommends starting a trial of anaemia correction. The route of administration should be agreed between the patient and prescriber, considering factors such as pain, frequency, and cost. [NICE NG203 1.9.9] emphasizes adjusting the ESA dose to maintain a rate of Hb increase between 10 and 20 g/litre/month. If the patient has absolute iron deficiency, ESA should not be started without managing the iron deficiency first. If the patient's haemoglobin level is above 115 g/L, the ESA dose should be reduced.
