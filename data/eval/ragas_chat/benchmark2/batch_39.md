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

### R191
QUESTION:
An adult's eGFR fell from 52 to 38 ml/min/1.73 m² over 10 months, confirmed on repeat testing. Per NICE NG203, is this accelerated progression, and what does it imply?
Clarifying question: Has the patient had an episode of acute kidney injury; does the patient have diabetes, and if so which type; and what is the patient's urine albumin-to-creatinine ratio (ACR)?
Clinician's answer: I don't know; no further information is available.

CONTEXT (6 items):
[C1] WOULD APPLY DEPENDING ON UNKNOWN FACTS: [NICE NG203 1.6.8] grade [2021], p.33: monitor: monitoring eGFR and ACR (per 1.3.1/1.3.2; consider discussing with a nephrologist if eGFR declines or ACR increases)
met: age_group = adult ✓
text: For adults with CKD but without diabetes: • refer for nephrology assessment and offer an ARB or an ACE inhibitor (titrated to the highest licensed dose that they can tolerate), if ACR is 70 mg/ mmol or more • monitor in line with recommendations 1.3.1 and 1.3.2 if ACR is above 30 but below 70 mg/mmol; consider discussing with a nephrologist if eGFR declines or ACR increases.
applies only if: diabetes_type = none AND uACR > 30.0 mg/mmol AND uACR < 70.0 mg/mmol (not known for this patient)

[C2] DOES NOT APPLY TO THIS PATIENT (a stated fact rules it out): [NICE NG203 1.6.6] p.32: monitor: monitoring eGFR and ACR (per 1.3.1/1.3.2; consider discussing with a nephrologist if eGFR declines or ACR increases)
does not apply because: requires age_group = child, but the patient has age not stated
text: For children and young people with CKD but without diabetes: • offer an ARB or an ACE inhibitor (titrated to the highest licensed dose that they can tolerate) if ACR is 70 mg/mol or more • monitor in line with recommendations 1.3.1 and 1.3.2 if ACR is above 30 mg/ mmol but below 70 mg/mmol; consider discussing with a nephrologist if eGFR declines or ACR increases.

[C3] DOES NOT APPLY TO THIS PATIENT (a stated fact rules it out): [NICE NG203 1.1.25] p.15: monitor: monitoring eGFR and ACR (for at least 3 years after AKI (longer if AKI stage 3), even if eGFR has returned to baseline)
does not apply because: requires aki_history = True, but the patient has aki_history = no
text: Monitor adults, children and young people for the development or progression of CKD for at least 3 years after acute kidney injury (longer for people with acute kidney injury stage 3) even if eGFR has returned to baseline.

[C4] WHY (guideline rationale): [NICE NG203 rationale, p.35] The interventions recommended are intended to improve a range of outcomes, including rates of progression to end-stage renal disease. There was evidence for adults, but not for children and young people. Paediatric experts on the committee agreed that the evidence for adults was also applicable to children and young people. Therefore, the committee did not make separate recommendations for different age groups. The evidence for adults covered people with proteinuria or albuminuria, and included people with diabetes. This allowed the committee to make separate recommendations for people with and without diabetes. In the committee's experience, many people with diabetes and CKD are frail, or a

[C5] OTHER RETRIEVED GUIDELINE TEXT (not checked against this patient; use only as background): [NICE NG203 1.1.8, p.8] Confirm an eGFR result of less than 60 ml/min/1.73 m² in an adult not previously tested by repeating the test within 2 weeks. Allow for biological and analytical variability of serum creatinine (±5%) when interpreting changes in eGFR.

[C6] OTHER RETRIEVED GUIDELINE TEXT (not checked against this patient; use only as background): [NICE NG203 1.1.5, p.8] Clinical laboratories should report eGFR either as a whole number if it is 90 ml/ min/1.73 m² or less, or as 'greater than 90 ml/min/1.73 m²'.

REFERENCE:
Yes. It is a sustained decrease of about 27% (more than 25%) with a change in GFR category (G3a to G3b) within 12 months, which meets NICE's definition of accelerated progression. Such a decline means an increased risk of progression to end-stage renal disease.

ANSWER:
The eGFR decline from 52 to 38 ml/min/1.73 m² over 10 months does not meet the criteria for accelerated progression according to the NICE NG203 guideline, as it does not specify a threshold for accelerated decline. However, if the patient's urine albumin-to-creatinine ratio (uACR) is above 30 mg/mmol but below 70 mg/mmol, monitoring and considering an ARB or ACE inhibitor would be recommended [NICE NG203 1.6.8]. If the uACR is 70 mg/mmol or more, an ARB or ACE inhibitor should be offered [NICE NG203 1.6.8]. Given the current information, the patient should be monitored for further changes in eGFR and ACR, and a nephrologist should be considered if there are any further declines or increases in ACR [NICE NG203 1.6.8].

---

### R192
QUESTION:
A patient with CKD has an eGFR 25% lower than on the previous test. Does this need evaluation, according to KDIGO 2024?

CONTEXT (0 items):
(no context)

REFERENCE:
No new haemodynamically active therapy: Yes: a change of more than 20% exceeds expected variability and warrants evaluation (PP2.1.3). | Recently started RASi or SGLT2i: A 25% fall is within the expected range after starting such therapy (evaluation is warranted above 30%, PP2.1.4), so it does not by itself warrant evaluation.

ANSWER:
According to KDIGO 2024 (Recommendation 2.2.1), a change in eGFR of 25% or more from the previous measurement should be evaluated, as it may indicate a decline in kidney function that requires further investigation.

---

### R193
QUESTION:
A patient with CKD needs a gadolinium-enhanced MRI. Is there a preferred type of gadolinium agent, according to KDIGO 2024?

CONTEXT (0 items):
(no context)

REFERENCE:
eGFR < 30: Preferentially use American College of Radiology group II or III gadolinium-based contrast agents (PP4.4.2.1). | eGFR >= 30: KDIGO states no specific agent preference above GFR 30.

ANSWER:
Insufficient evidence from the KDIGO 2024 guidelines to recommend a preferred type of gadolinium agent for patients with CKD undergoing MRI. The guidelines do not provide specific recommendations on this matter.

---

### R194
QUESTION:
According to ADA 2025, how often should UACR and eGFR be monitored in people with established CKD?

CONTEXT (6 items):
[C1] ADA 2024 11.1b | Screening
In people with established chronic kidney disease (CKD), urinary albumin (e.g., spot UACR) and eGFR should be monitored 1–4 times per year depending on the stage of the kidney disease (Fig. 11.1).

[C2] ADA 2025 11.1b | Screening
In people with established chronic kidney disease (CKD), monitor urinary albumin (e.g., spot UACR) and eGFR 1–4 times per year depending on the stage of the kidney disease (Fig. 11.1).

[C3] ADA 2025 | Surveillance
Both albuminuria and eGFR should be monitored annually to enable timely diagnosis of CKD, monitor progression of CKD, detect superimposed kidney diseases including AKI, assess risk of CKD complications, dose medications appropriately, and determine whether nephrology referral is needed. Among people with existing kidney disease, albuminuria and eGFR may change due to progression of CKD, development of a separate superimposed cause of kidney disease, AKI, or other effects of medications, as noted above. Serum potassium should also be monitored in individuals treated with diuretics because these medications can cause hypokalemia, which is associated with cardiovascular risk and mortality (38–40). Individuals with eGFR <60 mL/min/1.73 m² receiving ACE inhibitors, ARBs, or MRAs should have serum potassium measured periodically. Additionally, people with this lower range of eGFR should have their medication dosing verified, their exposure to nephrotoxins (e.g., nonsteroidal anti-inflammatory drugs and iodinated contrast) should be minimized, and they should be evaluated for potential CKD complications (Table 11.2). There is a clear need for annual quantitative assessment of UACR. This is especially true after a diagnosis of albuminuria, institution of ACE inhibitors or ARB therapy to maximum tolerated doses, and achievement of blood pressure goals. Early changes in kidney function may be detected by increases in albuminuria before changes in eGFR (41), and this also significantly affects cardiovascular risk.

[C4] ADA 2024 | Surveillance
Both albuminuria and eGFR should be monitored annually to enable timely diagnosis of CKD, monitor progression of CKD, detect superimposed kidney diseases including AKI, assess risk of CKD complications, dose medications appropriately, and determine whether nephrology referral is needed. Among people with existing kidney disease, albuminuria and eGFR may change due to progression of CKD, development of a separate superimposed cause of kidney disease, AKI, or other effects of medications, as noted above. Serum potassium should also be monitored in individuals treated with diuretics because these medications can cause hypokalemia, which is associated with cardiovascular risk and mortality (38–40). Individuals with eGFR <60 mL/min/1.73 m² receiving ACE inhibitors, ARBs, or MRAs should have serum potassium measured periodically. Additionally, people with this lower range of eGFR should have their medication dosing verified, their exposure to nephrotoxins (e.g., nonsteroidal anti-inflammatory drugs and iodinated contrast) should be minimized, and they should be evaluated for potential CKD complications (Table There is a clear need for annual quantitative assessment of urinary albumin excretion. This is especially true after a diagnosis of albuminuria, institution of ACE inhibitors or ARB therapy to maximum tolerated doses, and achievement of blood pressure targets. Early changes in kidney function may be detected by increases in albuminuria before changes in eGFR (41), and this also significantly affects cardiovascular risk.

[C5] ADA 2025 | Assessment of albuminuria and eGFR
Exercise within 24 h, infection, fever, heart failure, marked hyperglycemia, menstruation, and marked hypertension may elevate UACR independently of kidney damage (14). Moreover, a recent analysis showed variability in the measurement of UACR when measured weekly over a 1-month period. Thus, repeated measurements and tracking of trending over time are needed to properly follow changes in UACR (12). Traditionally, eGFR is calculated from serum creatinine using a validated formula (15). eGFR is routinely reported by laboratories along with serum creatinine, and eGFR calculators are available online at nkdep.nih.gov. An eGFR persistently <60 mL/min/1.73 m² and/or an urinary albumin value of >30 mg/g creatinine is considered abnormal, though optimal thresholds for clinical diagnosis are debated in older adults over age 70 years (1,16). Historically, a correction factor for muscle mass was included in a modified equation for African American people; however, race is a social and not a biologic construct, making it problematic to apply race to clinical algorithms. Hence, the Chronic Kidney Disease Epidemiology Collaboration (CKD-EPI) creatinine equation was refit without the race variable and should be used for everyone (17,18). Additionally, increased use of cystatin C (another marker of eGFR) is suggested in combination with serum creatinine because combining filtration markers (creatinine and cystatin C) is more accurate and would support better clinical decisions than either marker alone.

[C6] ADA 2025 | Referral to a nephrologist
Health care professionals should consider referral to a nephrologist if the individual with diabetes has continuously rising UACR levels and/or continuously declining eGFR, if there is uncertainty about the etiology of kidney disease, for difficult management issues (anemia, secondary hyperparathyroidism, significant increases in albuminuria despite good blood pressure management, metabolic bone disease, resistant hypertension, or electrolyte disturbances), or when there is advanced kidney disease (eGFR <30 mL/min/1.73 m² ) requiring discussion of renal replacement therapy for ESKD (1). The threshold for referral may vary depending on the frequency with which a health care professional encounters people with diabetes and kidney disease. Consultation with a nephrologist when stage 4 CKD develops (eGFR <30 mL/min/1.73 m² ) has been found to reduce cost, improve quality of care, and delay dialysis (128). However, other specialists and health care professionals should also educate people with diabetes about the progressive nature of CKD, the kidney preservation benefits of proactive treatment of blood pressure and blood glucose, and the potential need for renal replacement therapy.

REFERENCE:
1 to 4 times per year, depending on the stage of the kidney disease.

ANSWER:
According to the ADA 2025 guidelines, UACR and eGFR should be monitored 1–4 times per year in people with established chronic kidney disease (CKD), depending on the stage of the kidney disease. This monitoring is important to enable timely diagnosis, monitor progression, detect superimposed kidney diseases, assess risk of complications, and determine the need for nephrology referral.

---

### R195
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
Normal calcium and PTH: Offer calcium acetate (NICE 1.11.12). | Hypercalcaemia or low PTH (or calcium acetate not tolerated): Offer sevelamer carbonate instead (NICE 1.11.13).

ANSWER:
[NICE NG203 1.11.12] recommends starting calcium acetate for adults with CKD stage 4 or 5 and hyperphosphataemia. [NICE NG203 1.11.15] suggests considering lanthanum carbonate if other phosphate binders cannot be used, but this does not apply to this patient as the patient's age is not stated. If the patient has problems taking calcium acetate, [NICE NG203 1.11.8] suggests switching to the next recommended phosphate binder. If the patient is already taking the maximum dose of a calcium-based phosphate binder and remains hyperphosphataemic, [NICE NG203 1.11.16] recommends considering combining a calcium-based phosphate binder with a non-calcium-based phosphate binder.
