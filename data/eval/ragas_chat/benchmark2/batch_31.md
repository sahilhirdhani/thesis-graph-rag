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

### R151
QUESTION:
A 34-year-old woman with type 2 diabetes and CKD (eGFR 50, uACR 40 mg/mmol) is about to start an SGLT2 inhibitor. According to UKKA 2023, what counselling should she receive about genital infections and pregnancy?

CONTEXT (6 items):
[C1] ADA 2024 11.5b | Treatment
For people with type 2 diabetes and CKD, use of an SGLT2 inhibitor is recommended to reduce CKD progression and cardiovascular events in individuals with eGFR ≥20 mL/min/ 1.73 m² and urinary albumin ranging from normal to 200 mg/g creatinine.

[C2] ADA 2025 11.5a | Treatment
For people with type 2 diabetes and CKD, use of a sodium–glucose cotransporter 2 (SGLT2) inhibitor with demonstrated benefit is recommended to reduce CKD progression and cardiovascular events in individuals with eGFR ≥20 mL/min/1.73 m².

[C3] ADA 2024 11.5a | Treatment
For people with type 2 diabetes and CKD, use of a sodium–glucose cotransporter 2 (SGLT2) inhibitor is recommended to reduce CKD progression and cardiovascular events in individuals with eGFR ≥20 mL/min/ 1.73 m² and urinary albumin ≥200 mg/g creatinine.

[C4] ADA 2024 | Interventions > Selection of glucose-lowering drugs in CKD
In sum, for people with type 2 diabetes and diabetic kidney disease, use of an SGLT2 inhibitor is recommended to reduce CKD progression and cardiovascular events in people with an eGFR ≥20 mL/ min/1.73 m² . Of note, GLP-1 RAs may also be used at low eGFR for cardiovascular protection but may require dose adjustment

[C5] ADA 2025 | Interventions > Selection of glucose-lowering drugs in CKD
In sum, for people with type 2 diabetes and CKD, use of an SGLT2 inhibitor is recommended to reduce CKD progression and cardiovascular events in people with an eGFR ≥20 mL/min/ Of note, GLP-1 RAs may also be used at low eGFR for cardiovascular protection but may require dose adjustment

[C6] UKKA 2023 use.people_with_type_2_dm.1 | use: People with type 2 dm
We recommend initiating SGLT-2 inhibition in people with chronic kidney disease and type 2 diabetes, irrespective of primary kidney disease, for any of the following 4 clinical scenarios: a) eGFR of 20–45 mL/min/1.73 m² b) eGFR of > 45 mL/min/1.73 m² and a urinary albumin-to-creatinine ratio (uACR) of ≥ 25 mg/mmol c) Symptomatic heart failure, irrespective of ejection fraction d) Established coronary disease [Footnote a: excludes people with polycystic kidney disease, type 1 diabetes, or a kidney transplant] [Footnote b: urinary protein-to-creatinine ratio of 35 mg/mmol can be considered equivalent]

REFERENCE:
Before starting, counsel her on the risk of mycotic genital infections, on self-care and genital hygiene, and on the symptoms and how to seek help. As a woman of child-bearing potential, also counsel her before conception on the risks of SGLT2 inhibitors in pregnancy.

ANSWER:
The provided guidelines do not specifically address the counselling points about genital infections and pregnancy for a patient with type 2 diabetes and CKD who is starting an SGLT2 inhibitor. The guidelines focus on the indications for starting SGLT2 inhibitors in patients with type 2 diabetes and CKD but do not provide detailed advice on counselling regarding genital infections or pregnancy.

---

### R152
QUESTION:
An adult with CKD stage 4 has hyperphosphataemia despite dietary measures. Which phosphate binder should be offered first?

CONTEXT (0 items):
(no context)

REFERENCE:
Normal calcium and PTH: Offer calcium acetate (NICE 1.11.12). | Hypercalcaemia or low PTH (or calcium acetate not tolerated): Offer sevelamer carbonate instead (NICE 1.11.13).

ANSWER:
For an adult with CKD stage 4 experiencing hyperphosphataemia despite dietary measures, the KDIGO 2024 guideline (12.3.2) recommends starting with calcium-based phosphate binders as first-line therapy. However, if calcium intake is limited or hypercalcaemia is a concern, sevelamer or lanthanum can be considered as alternative first-line options.

---

### R153
QUESTION:
Is a creatinine-based eGFR adequate for dosing a renally cleared drug in a patient with CKD G3a?

CONTEXT (0 items):
(no context)

REFERENCE:
Ordinary drug, eGFRcr reliable: Yes, a validated creatinine-based eGFR is appropriate for dosing (PP4.2.2). | Narrow therapeutic range or eGFRcr unreliable: Use an equation combining creatinine and cystatin C, or measured GFR (PP4.2.3).

ANSWER:
According to the NICE NG203 guideline, a creatinine-based eGFR can be used for dosing renally cleared drugs in patients with CKD G3a. However, the KDIGO 2024 guideline recommends using a more accurate eGFR equation, such as the CKD-EPI equation, for more precise dosing adjustments.

---

### R154
QUESTION:
An adult with CKD has persistent invisible haematuria. What follow-up does NICE NG203 recommend?

CONTEXT (6 items):
[C1] NICE NG203 1.1.18 | 1.1 Investigations for chronic kidney disease
Persistent invisible haematuria, with or without proteinuria, should prompt investigation for urinary tract malignancy in appropriate age groups (see NICE's guideline on suspected cancer: recognition and referral).

[C2] NICE NG203 1.1.19 | 1.1 Investigations for chronic kidney disease
Persistent invisible haematuria in the absence of proteinuria should be followed up annually with repeat testing for haematuria (see recommendations 1.1.17 and 1.1.18), proteinuria or albuminuria, GFR and blood pressure monitoring as long as the haematuria persists.

[C3] NICE NG203 1.1.17 | 1.1 Investigations for chronic kidney disease
When there is the need to differentiate persistent invisible haematuria in the absence of proteinuria from transient haematuria, regard 2 out of 3 positive reagent strip tests as confirmation of persistent invisible haematuria.

[C4] NICE NG203 1.2.5 | 1.2 Classification of CKD in adults
Offer a renal ultrasound scan to all adults with CKD who: • have accelerated progression of CKD (see recommendation 1.3.3) • have visible or persistent invisible haematuria • have symptoms of urinary tract obstruction • have a family history of polycystic kidney disease and are older than 20 • have a GFR of less than 30 ml/min/1.73 m² (GFR category G4 or G5) • are considered by a nephrologist to need a renal biopsy.

[C5] NICE NG203 1.1.16 | 1.1 Investigations for chronic kidney disease
Use reagent strips to test for haematuria in adults, children and young people (see recommendation 1.1.14 for people who should be tested for haematuria): • Evaluate further for results of 1+ or higher. • Do not use urine microscopy to confirm a positive result.

[C6] NICE NG203 1.2.2 | 1.2 Classification of CKD in adults
Do not determine management of CKD solely by age.

REFERENCE:
No proteinuria: Investigate for urinary tract malignancy if in an appropriate age group, and follow up annually with repeat haematuria, ACR, GFR and BP testing while the haematuria persists (1.1.18–1.1.19). | With proteinuria: Investigate for urinary tract malignancy in appropriate age groups (1.1.18); the annual haematuria-only follow-up pathway does not apply.

ANSWER:
According to NICE NG203, an adult with CKD who has persistent invisible haematuria should be followed up annually with repeat testing for haematuria, proteinuria or albuminuria, GFR, and blood pressure monitoring as long as the haematuria persists. Additionally, a renal ultrasound scan should be offered to this patient due to the presence of haematuria.

---

### R155
QUESTION:
An adult with CKD G2 is starting a new long-term medicine. Does kidney function need closer monitoring because of it?

CONTEXT (12 items):
[C1] APPLIES TO THIS CASE: [ADA 2025 11.1b] grade B, p.1: monitor: monitoring eGFR and ACR (UACR and eGFR 1–4 times per year depending on CKD stage (Fig. 11.1))
met: applies to everyone with CKD
text: In people with established chronic kidney disease (CKD), monitor urinary albumin (e.g., spot UACR) and eGFR 1–4 times per year depending on the stage of the kidney disease (Fig. 11.1).

[C2] APPLIES TO THIS CASE: [KDIGO 2024 PP2.1.1] grade n/a, p.40: monitor: monitoring eGFR and ACR (assess albuminuria and GFR at least annually)
met: age_group = adult ✓
text: Assess albuminuria in adults, or albuminuria/proteinuria in children, and GFR at least annually in people with CKD.

[C3] WOULD APPLY DEPENDING ON UNKNOWN FACTS: [NICE NG203 1.6.8] grade [2021], p.33: monitor: monitoring eGFR and ACR (per 1.3.1/1.3.2; consider discussing with a nephrologist if eGFR declines or ACR increases)
met: age_group = adult ✓
text: For adults with CKD but without diabetes: • refer for nephrology assessment and offer an ARB or an ACE inhibitor (titrated to the highest licensed dose that they can tolerate), if ACR is 70 mg/ mmol or more • monitor in line with recommendations 1.3.1 and 1.3.2 if ACR is above 30 but below 70 mg/mmol; consider discussing with a nephrologist if eGFR declines or ACR increases.
applies only if: diabetes_type = none AND uACR > 30.0 mg/mmol AND uACR < 70.0 mg/mmol (not known for this patient)

[C4] WOULD APPLY DEPENDING ON UNKNOWN FACTS: [NICE NG203 1.1.25] grade [2021], p.15: monitor: monitoring eGFR and ACR (for at least 3 years after AKI (longer if AKI stage 3), even if eGFR has returned to baseline)
met: applies to everyone with CKD
text: Monitor adults, children and young people for the development or progression of CKD for at least 3 years after acute kidney injury (longer for people with acute kidney injury stage 3) even if eGFR has returned to baseline.
applies only if: aki_history = True (not known for this patient)

[C5] WOULD APPLY DEPENDING ON UNKNOWN FACTS: [ADA 2025 11.1a] grade B, p.1: test with: monitoring eGFR and ACR (if diabetes duration ≥5 years (duration is not a modelled variable))
met: applies to everyone with CKD
text: Assess kidney function (i.e., spot urine albumin-to-creatinine ratio [UACR]) and estimated glomerular filtration rate [eGFR] in people with type 1 diabetes with duration of ≥5 years and in all people with type 2 diabetes regardless of treatment.
applies only if: diabetes_type = T1 (not known for this patient)

[C6] DOES NOT APPLY TO THIS PATIENT (a stated fact rules it out): [NICE NG203 1.6.6] p.32: monitor: monitoring eGFR and ACR (per 1.3.1/1.3.2; consider discussing with a nephrologist if eGFR declines or ACR increases)
does not apply because: requires age_group = child, but the patient has age not stated
text: For children and young people with CKD but without diabetes: • offer an ARB or an ACE inhibitor (titrated to the highest licensed dose that they can tolerate) if ACR is 70 mg/mol or more • monitor in line with recommendations 1.3.1 and 1.3.2 if ACR is above 30 mg/ mmol but below 70 mg/mmol; consider discussing with a nephrologist if eGFR declines or ACR increases.

[C7] WHY (guideline rationale): [KDIGO 2024 rationale, p.81] Monitoring CKD through the surveillance of albuminuria and GFR serves to update staging for prognosis, identify timing of intervention strategies, and assess the effectiveness of specific treatments. No clear threshold defines a clinically relevant change in GFR or albuminuria, as any worsening could reflect deterioration in kidney health. However, overinterpretation of small changes in these measures may lead to unnecessary changes in clinical management that could be unhelpful or even deleterious. Education for healthcare providers and people with CKD about the variability of specific laboratory measurements in kidney disease is important to facilitate understanding and to mitigate inappro

[C8] WHY (guideline rationale): [ADA 2025 rationale, p.4] Both albuminuria and eGFR should be monitored annually to enable timely diagnosis of CKD, monitor progression of CKD, detect superimposed kidney diseases including AKI, assess risk of CKD complications, dose medications appropriately, and determine whether nephrology referral is needed. Among people with existing kidney disease, albuminuria and eGFR may change due to progression of CKD, development of a separate superimposed cause of kidney disease, AKI, or other effects of medications, as noted above. Serum potassium should also be monitored in individuals treated with diuretics because these medications can cause hypokalemia, which is associated with cardiovascular risk and mortality (38–4

[C9] WHY (guideline rationale): [NICE NG203 rationale, p.15] For children and young people, the evidence showed that acute kidney injury and solitary functioning kidney were clinically significant risk factors for developing CKD. The committee highlighted that solitary functioning kidney was not due to kidney donation but to nephrectomy secondary to congenital anomalies of the kidney and urinary tract or to a lack of a kidney at birth or a non-functioning kidney. The committee highlighted that there were other important risk factors for developing CKD in children and young people, but that no evidence was found for these. Based on their clinical knowledge and experience, they added 'gout' as a risk factor for adults and 'low birth weight' as a risk fa

[C10] WHY (guideline rationale): [NICE NG203 rationale, p.35] The interventions recommended are intended to improve a range of outcomes, including rates of progression to end-stage renal disease. There was evidence for adults, but not for children and young people. Paediatric experts on the committee agreed that the evidence for adults was also applicable to children and young people. Therefore, the committee did not make separate recommendations for different age groups. The evidence for adults covered people with proteinuria or albuminuria, and included people with diabetes. This allowed the committee to make separate recommendations for people with and without diabetes. In the committee's experience, many people with diabetes and CKD are frail, or a

[C11] OTHER RETRIEVED GUIDELINE TEXT (not checked against this patient; use only as background): [NICE NG203 1.3.8, p.22] In adults with CKD the chronic use of NSAIDs may be associated with progression and acute use is associated with a reversible decrease in GFR. Exercise caution when giving NSAIDs to people with CKD over prolonged periods of time. Monitor the effects on GFR, particularly in people with a low baseline GFR and/or in the presence of other risks for progression.

[C12] OTHER RETRIEVED GUIDELINE TEXT (not checked against this patient; use only as background): [NICE NG203 1.3.5, p.21] Be aware that adults with CKD are at increased risk of progression to end-stage renal disease if they have either of the following: • a sustained decrease in GFR of 25% or more over 12 months or • a sustained decrease in GFR of 15 ml/min/1.73 m² or more over 12 months.

REFERENCE:
Calcineurin inhibitor, lithium or long-term NSAID: Yes: monitor GFR at least annually (NICE 1.1.20), with electrolytes and drug levels where indicated (KDIGO PP4.1.2). | Medicine without nephrotoxicity or a narrow therapeutic window: No extra monitoring is required because of the medicine; continue routine CKD monitoring.

ANSWER:
[ADA 2025 11.1b] and [KDIGO 2024 PP2.1.1] both recommend monitoring eGFR and ACR at least annually for adults with CKD. Since the patient has CKD G2, monitoring should be performed 1–4 times per year depending on the stage of the kidney disease. [NICE NG203 1.6.8] and [NICE NG203 1.1.25] would apply depending on unknown facts, but they do not apply to this patient as the necessary conditions are not met. [NICE NG203 1.6.6] does not apply because the patient is not a child. The rationale for these guidelines emphasizes the importance of monitoring to assess the progression of CKD and the effectiveness of treatments.
