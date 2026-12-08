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

### R046
QUESTION:
A patient with CKD G3a has just had a first episode of gout. How should the flare be treated, and should uric acid–lowering therapy be started?

CONTEXT (6 items):
[C1] KDIGO 2024 | 3.14 Hyperuricemia > Rationale
Although the initiation of uric acid–lowering therapy in people with a first gouty arthritis episode and no tophi was not recommended by the American College of Rheumatology, uric acid–lowering therapy use was suggested to be initiated in people with CKD G3–G5, serum uric acid concentration >9 mg/dl (>535 mmol/l), or urolithiasis at the time of their first episode of gout. This was justified by the higher risk of gout progression and development of clinical tophi in CKD.607 The ERT evidence review identified that uric acid– lowering therapy results in an increased risk of a gout flare during the first 3 months after initiation in people with CKD. This is an expected short-term risk of uric acid lowering that people should be counseled about when initiating such therapy. Two relatively small randomized trials have suggested that starting uric acid–lowering therapy during a gout flare does not appear to extend flare duration.620,621 Once initiated, the American College of Rheumatology suggests continuing uric acid–lowering therapy indefinitely.607

[C2] KDIGO 2024 | 3.14 Hyperuricemia > Rationale
colchicine, NSAIDs, or glucocorticoids are preferred first-line therapies for acute gout treatment based on demonstrated high levels of evidence for efficacy, low cost, and tolerability.607 Administration early after symptom onset is encouraged. For colchicine, the US Food and Drug Administration (FDA)approved dosing (1.2 mg immediately followed by 0.6 mg an hour later, with ongoing anti-inflammatory therapy until the flare resolves) was highlighted.607 Dose adjustment should be considered for CKD G5. Anti-inflammatory treatment may be useful as prophylaxis against a symptomatic flare when initiating uric acid–lowering therapy and may sometimes be required long term (without diarrhea). We have advised that low-dose colchicine is preferable to NSAIDs given the safety and tolerability profile and may also reduce risk of cardiovascular events.626 In contrast, NSAIDs can cause toxicity in CKD and need to be used cautiously.627 Short courses of glucocorticoids titrated to symptoms response (e.g., 30 mg prednisolone orally for 3–5 days) could be used as an alternative. Dietary approaches.

[C3] KDIGO 2024 PP3.14.1 | 3.14 Hyperuricemia
Consider initiating uric acid–lowering therapy for people with CKD after their first episode of gout (particularly where there is no avoidable precipitant or serum uric acid concentration is >9 mg/dl [535 mmol/l]).

[C4] KDIGO 2024 PP3.14.3 | 3.14 Hyperuricemia
For symptomatic treatment of acute gout in CKD, low-dose colchicine or intra-articular/oral glucocorticoids are preferable to nonsteroidal anti-inflammatory drugs (NSAIDs). Dietary approaches.

[C5] KDIGO 2024 | 3.14 Hyperuricemia > Key information
Balance of benefits and harms. Systematic review of the management of gout by the American College of Rheumatology found strong evidence for uric acid lowering in people with tophaceous gout, radiographic damage due to gout, or frequent gout flares; some of whom also had The ERT assessed the safety of uric acid–lowering therapy and found that uric acid lowering did not increase adverse events among people with CKD and particularly focused on risk of cutaneous reactions and hypersensitivity (pooled RR: 1.00; 95% CI: 0.60–1.65) and hepatotoxicity (pooled RR: 0.92; 95% CI: 0.37–2.30). Uric acid–lowering therapy was also found not to modify the risk of cardiovascular events or allcause mortality in people with CKD.150,609,610 This reassuring cardiovascular safety profile is consistent with general population data. In the open-label Allopurinol and Cardiovascular Outcomes in Patients With Ischemic Heart Disease (ALL-HEART) randomized trial, 5721 people aged ≥60 years with ischemic heart disease but no history of gout were included. Allopurinol did not modify cardiovascular risk compared with standard care (HR for the composite primary outcome of nonfatal myocardial infarction, nonfatal stroke, or cardiovascular death: 1.04; 95% CI: 0.89–1.21).

[C6] KDIGO 2024 | 3.14 Hyperuricemia
The Work Group placed high value on avoiding the unpleasant symptoms of acute gout and preventing long-term complications of recurrent gout among people with CKD. There are well-tolerated and low-cost oral medications that can effectively lower blood uric acid concentration in people with CKD.

REFERENCE:
No avoidable precipitant or urate > 9 mg/dl: Treat the flare with low-dose colchicine or glucocorticoids rather than NSAIDs (PP3.14.3), and consider starting urate-lowering therapy (PP3.14.1; symptomatic hyperuricaemia, R3.14.1). | Avoidable precipitant and urate <= 9 mg/dl: Treat the flare with low-dose colchicine or glucocorticoids rather than NSAIDs. Urate-lowering therapy is less clearly indicated, so address the precipitant (PP3.14.1 emphasises the other situations).

ANSWER:
For the acute flare, colchicine or glucocorticoids are preferred over NSAIDs due to their safety profile in CKD. Uric acid-lowering therapy should be considered after the flare, especially if the patient has CKD G3 or higher, a serum uric acid concentration >9 mg/dl, or no avoidable precipitants. However, initiating uric acid-lowering therapy during the acute flare may increase the risk of a flare, and anti-inflammatory prophylaxis may be necessary.

---

### R047
QUESTION:
A patient with progressive, irreversible CKD has an eGFR of 14. When should pre-emptive kidney transplantation be planned or pursued, according to KDIGO 2024?
Clarifying question: What is the patient's 5-year kidney failure risk (KFRE) in percentage? Does the patient have hypertension? What is the patient's urine albumin-to-creatinine ratio (ACR) in mg/mmol?
Clinician's answer: The patient is an adult.

CONTEXT (25 items):
[C1] APPLIES TO THIS CASE: [KDIGO 2024 PP3.3.1] grade n/a, p.42: advise on: patient education (adopt healthy and diverse diets with higher consumption of plant-based foods compared to animal-based foods and lower consumption of ultraprocessed foods)
met: applies to everyone with CKD
text: Advise people with CKD to adopt healthy and diverse diets with a higher consumption of plant-based foods compared to animal-based foods and a lower consumption of ultraprocessed foods.

[C2] APPLIES TO THIS CASE: [KDIGO 2024 PP3.3.2] grade n/a, p.42: refer for: patient education (renal dietitians or accredited nutrition providers to educate about dietary adaptations regarding sodium, phosphorus, potassium, and protein intake, tailored to individual needs, severity of CKD, and comorbidities)
met: applies to everyone with CKD
text: Use renal dietitians or accredited nutrition providers to educate people with CKD about dietary adaptations regarding sodium, phosphorus, potassium, and protein intake, tailored to their individual needs, and severity of CKD and other comorbid conditions.

[C3] APPLIES TO THIS CASE: [KDIGO 2024 PP5.3.2] grade n/a, p.52: advise on: patient education (provide education programs involving care partners where indicated)
met: applies to everyone with CKD
text: Education programs that also involve care partners where indicated are important to promote informed, activated people with CKD.

[C4] APPLIES TO THIS CASE: [KDIGO 2024 PP4.3.1.1] grade n/a, p.50: advise on: patient education (educate and inform regarding expected benefits and possible risks of medications to identify and report adverse events)
met: applies to everyone with CKD
text: Educate and inform people with CKD regarding the expected benefits and possible risks of medications so that they can identify and report adverse events that can be managed.

[C5] APPLIES TO THIS CASE: [KDIGO 2024 R1.1.4.1] grade 2D, p.35: test with: a kidney biopsy (when clinically appropriate to evaluate cause and guide treatment decisions)
met: applies to everyone with CKD
text: We suggest performing a kidney biopsy as an acceptable, safe, diagnostic test to evaluate cause and guide treatment decisions when clinically appropriate (2D).

[C6] APPLIES TO THIS CASE: [KDIGO 2024 PP5.5.1] grade n/a, p.53: advise on: patient education (inform about options for KRT and comprehensive conservative care)
met: applies to everyone with CKD
text: Inform people with CKD about the options for KRT and comprehensive conservative care.

[C7] WOULD APPLY DEPENDING ON UNKNOWN FACTS: [KDIGO 2024 PP3.6.7] grade n/a, p.44: continue: an ACE inhibitor or ARB (even when eGFR falls below 30 ml/min per 1.73 m²)
met: eGFR < 30.0 mL/min/1.73m² ✓
text: Continue ACEi or ARB in people with CKD even when the eGFR falls below 30 ml/min per 1.73 m².
applies only if: on_rasi = True (not known for this patient)

[C8] WOULD APPLY DEPENDING ON UNKNOWN FACTS: [KDIGO 2024 PP2.2.1] grade n/a, p.41: refer for: referral to nephrology (5-year kidney failure risk 3–5% can be used, in addition to eGFR/ACR criteria)
met: applies to everyone with CKD
text: A 5-year kidney failure risk of 3%–5% can be used to determine need for nephrology referral in addition to criteria based on eGFR or urine ACR, and other clinical considerations.
applies only if: kfre_5yr ≥ 3.0 % (not known for this patient)

[C9] DOES NOT APPLY TO THIS PATIENT (a stated fact rules it out): [KDIGO 2024 PP5.1.2] p.51: refer for: referral to nephrology (any sustained decrease in eGFR)
does not apply because: requires age_group = child, but the patient has age not stated
text: Refer children and adolescents to specialist kidney care services in the following circumstances: • an ACR of 30 mg/g (3 mg/mmol) or a PCR of 200 mg/g (20 mg/mmol) or more, confirmed on a repeat first morning void sample, when well and not during menstruation, • persistent hematuria, • any sustained decrease in eGFR, • hypertension, • kidney outflow obstruction or anomalies of the kidney and urina

[C10] DOES NOT APPLY TO THIS PATIENT (a stated fact rules it out): [KDIGO 2024 R3.8.1] p.44: start / offer: finerenone (a nonsteroidal MRA) (nonsteroidal MRA with proven kidney or CV benefit)
does not apply because: requires eGFR > 25.0 mL/min/1.73m², but the patient has eGFR = 14 mL/min/1.73m²
text: We suggest a nonsteroidal mineralocorticoid receptor antagonist with proven kidney or cardiovascular benefit for adults with T2D, an eGFR >25 ml/min per 1.73 m², normal serum potassium concentration, and albuminuria (>30 mg/g [>3 mg/mmol]) despite maximum tolerated dose of RAS inhibitor (RASi) (2A).

[C11] DOES NOT APPLY TO THIS PATIENT (a stated fact rules it out): [KDIGO 2024 R3.6.3] p.43: start / offer: an ACE inhibitor or ARB
does not apply because: requires ckd_g_category in ['G1', 'G2', 'G3a', 'G3b', 'G4'], but the patient has eGFR = 14 mL/min/1.73m²
text: We recommend starting RASi (ACEi or ARB) for people with CKD and moderately-to-severely increased albuminuria (G1–G4, A2 and A3) with diabetes (1B).

[C12] DOES NOT APPLY TO THIS PATIENT (a stated fact rules it out): [KDIGO 2024 PP5.3.1.2.2] p.52: advise on: patient education (encourage young people to informally visit the adult care clinic to which they will be transferred before the first appointment (Figure 55))
does not apply because: requires age_group = child, but the patient has age not stated
text: Encourage young people to informally visit the adult care clinic to which they will be transferred before the first appointment (Figure 55).

[C13] DOES NOT APPLY TO THIS PATIENT (a stated fact rules it out): [KDIGO 2024 R3.6.2] p.43: start / offer: an ACE inhibitor or ARB (ACEi or ARB)
does not apply because: requires ckd_g_category in ['G1', 'G2', 'G3a', 'G3b', 'G4'], but the patient has eGFR = 14 mL/min/1.73m²
text: We suggest starting RASi (ACEi or ARB) for people with CKD and moderately increased albuminuria (G1–G4, A2) without diabetes (2C).

[C14] DOES NOT APPLY TO THIS PATIENT (a stated fact rules it out): [KDIGO 2024 R3.6.1] p.43: start / offer: an ACE inhibitor or ARB (ACEi or ARB)
does not apply because: requires ckd_g_category in ['G1', 'G2', 'G3a', 'G3b', 'G4'], but the patient has eGFR = 14 mL/min/1.73m²
text: We recommend starting renin-angiotensin-system inhibitors (RASi) (angiotensin-converting enzyme inhibitor [ACEi] or angiotensin II receptor blocker [ARB]) for people with CKD and severely increased albuminuria (G1–G4, A3) without diabetes (1B).

[C15] APPLIES ONLY IF (a condition that cannot be checked from the facts): [KDIGO 2024 PP5.3.1.2.3] grade n/a, p.53: advise on: patient education (include caregivers or significant other in care with agreement in first 1-3 years post-transfer)
met: applies to everyone with CKD
text: Assess young people with CKD more frequently than older people with the same stage of CKD and, with the agreement of the young person, include the caregivers or significant other of the young person in their care, at least in the first 1–3 years following transfer from pediatric care (Figure 55).
only if: young people transitioning from pediatric to adult care

[C16] APPLIES ONLY IF (a condition that cannot be checked from the facts): [KDIGO 2024 PP5.5.3] grade n/a, p.53: advise on: patient education (provide access to resources enabling advanced care planning for end-of-life care, including those on comprehensive conservative care)
met: applies to everyone with CKD
text: Provide access to resources that enable the delivery of advanced care planning for people with a recognized need for end-of-life care, including those people undergoing comprehensive conservative care.
only if: recognized need for end-of-life care

[C17] APPLIES ONLY IF (a condition that cannot be checked from the facts): [KDIGO 2024 PP3.11.5.1] grade n/a, p.46: start / offer: a potassium binder (individualized dietary and pharmacologic interventions for emergent hyperkalemia considering comorbidities and QoL)
met: ckd_g_category in ['G3a', 'G3b', 'G4', 'G5'] ✓
text: Implement an individualized approach in people with CKD G3–G5 and emergent hyperkalemia that includes dietary and pharmacologic interventions and takes into consideration associated comorbidities and quality of life (QoL). Assessment and education through a renal dietitian or an accredited nutrition provider are advised.
only if: emergent hyperkalemia

[C18] APPLIES ONLY IF (a condition that cannot be checked from the facts): [KDIGO 2024 PP3.8.4] grade n/a, p.45: start / offer: finerenone (a nonsteroidal MRA) (prioritize agents with documented kidney or cardiovascular benefits)
met: applies to everyone with CKD
text: The choice of a nonsteroidal MRA should prioritize agents with documented kidney or cardiovascular benefits.
only if: a nonsteroidal MRA is indicated (choice of agent: documented kidney or CV benefit)

[C19] APPLIES ONLY IF (a condition that cannot be checked from the facts): [KDIGO 2024 PP5.1.1] grade n/a, p.51: refer for: referral to nephrology (refer to specialist kidney care services in the circumstances listed in Figure 48)
met: age_group = adult ✓
text: Refer adults with CKD to specialist kidney care services in the circumstances listed in Figure 48. Circumstances category
only if: circumstances listed in Figure 48

[C20] CAVEATS: stop: an ACE inhibitor or ARB (consider discontinuing) if on_rasi = True and symptomatic_hypotension = True — KDIGO 2024 PP3.6.5, p.44; reduce the dose of: an ACE inhibitor or ARB (consider reducing the dose) if on_rasi = True and hyperkalemia_uncontrolled = True — KDIGO 2024 PP3.6.5, p.44

[C21] WHY (guideline rationale): [KDIGO 2024 rationale, p.83] Although the relative benefits of medications such as SGLT2i may appear similar across subgroups, the actual benefit on specific outcomes is highest among people who have the higher absolute risks for that outcome.403 Risk prediction equations can be used to better identify these people and perform better than healthcare a Kidney failure replacement therapy risk among patients b Risk of 40% decline in eGFR among patients with eGFR >15 ml/min/1.73 m² (N=1,365,272) 20%–40%: dialysis access/transplant CKD G3aA1 G3bA1 G4A1 G5A1 G3aA2 G3bA2 G4A2 G5A2 G3aA3 G3bA3 G4A3 G5A3 stage CKD categories substantially overlapping multiple risk ranges Risk of eGFR 40% decline (%) 2-year risk of KFRE (%) with

[C22] WHY (guideline rationale): [KDIGO 2024 rationale, p.153] There is limited evidence for selecting treatment strategies due to the complexity of CKD and differences in people and the considerable variation in the management strategies for different symptoms. Intervention to delay progression of CKD is still an important component of comprehensive conservative care in both CKD-related aspects (maintain residual kidney function and reduce cardiovascular morbidity) and psychospiritual aspects (the person and their family members do not feel that active CKD treatment is discontinued). Advanced care planning (ACP) is a process under the comprehensive conservative care umbrella that involves understanding, communication, and discussion between a person wi

[C23] WHY (guideline rationale): [KDIGO 2024 rationale, p.137] People with kidney disease have a role in drug stewardship, and given that they may receive medications from nonnephrology healthcare providers, people with CKD should be encouraged to inform those prescribers that they have kidney disease to facilitate consideration of doses and potential side effect of medications. Thus, education and information for people with CKD inclusive for their population (i.e., literacy level and languages) are encouraged. Although brochures and conversations may be useful, interactive electronic health applications have been shown to be acceptable to patients and may lead them to apply the knowledge gained more effectively.793–797 Practical implementation tips in

[C24] WHY (guideline rationale): [KDIGO 2024 rationale, p.98] In a recent STOP-ACEi trial of 411 participants with mean eGFR of 13 ml/min per 1.73 m², a policy of discontinuing RASi in CKD G4–G5 did not result in any kidney or cardiovascular benefits.507 Two observational studies have also found that associations suggesting outcomes were worse among participants who stopped RASi after reaching an Monitor serum creatinine and potassium (within 2–4 weeks after starting or changing dose) in eGFR intake • Consider: (e.g., diuretics, NSAIDs) in eGFR or continue on maximally tolerated dose if mitigation strategies ineffective Figure 21 | Algorithm for monitoring of potassium and estimated glomerular filtration rate (eGFR) after the initiation of reninangiote

[C25] OTHER RETRIEVED GUIDELINE TEXT (not checked against this patient; use only as background): [KDIGO 2024 PP5.4.5, p.53] Pursue living or deceased donor preemptive kidney transplantation as the treatment of choice for children in whom there is evidence of progressive and irreversible CKD. The eGFR at which preemptive transplantation should be undertaken will depend on multiple factors including the age and size of the child and the rate of progression of kidney failure but will usually be between 5–15 ml/min per 1.7

REFERENCE:
Planning for pre-emptive transplantation and/or dialysis access should already be under way (GFR below 15–20; PP5.4.3).

ANSWER:
The evidence does not provide specific recommendations for when pre-emptive kidney transplantation should be planned or pursued for a patient with an eGFR of 14 mL/min/1.73m². The guideline [KDIGO 2024 PP5.4.3] suggests considering planning for preemptive kidney transplantation and/or dialysis access in adults when the GFR is <15–20 mL/min per 1.73 m² or the risk of kidney replacement therapy (KRT) is >40% over 2 years. However, the 5-year kidney failure risk (kfre_5yr) is unknown for this patient, so the clinician cannot determine if the risk threshold has been met. Therefore, the decision on when to pursue pre-emptive transplantation should be based on a comprehensive assessment including the patient's overall clinical condition, rate of kidney function decline, and other relevant factors, which are not provided in the current evidence.

---

### R048
QUESTION:
A patient with progressive, irreversible CKD has an eGFR of 14. When should pre-emptive kidney transplantation be planned or pursued, according to KDIGO 2024?

CONTEXT (6 items):
[C1] KDIGO 2024 PP5.4.5 | 5.4 Timing the initiation of dialysis
Pursue living or deceased donor preemptive kidney transplantation as the treatment of choice for children in whom there is evidence of progressive and irreversible CKD. The eGFR at which preemptive transplantation should be undertaken will depend on multiple factors including the age and size of the child and the rate of progression of kidney failure but will usually be between 5–15 ml/min per 1.73 m².

[C2] KDIGO 2024 | 2.2 Risk prediction in people with CKD > Special considerations
The Work Group recognizes that the progression of CKD can occur at all severities, and that in earlier stages of disease (G1–G3), large declines in eGFR can occur in 2- to 5-year time frames without reaching kidney failure (Figure 16424). Risk prediction models developed in populations with later stages of CKD are not accurate in CKD G1–G2, whereas alternative, accurate, externally validated risk prediction equations have been developed for predicting 40% decline in eGFR or kidney failure at all stages of CKD. For this Patient profile: 50-year-old male with diabetes, eGFR 80 ml/min per 1.73 m², urine ACR 1 g/g Kidney failure risk: 0.07% over 2 years, 0.23% over 5 years CKD progression risk: 10.4% over 3 years Risk (%) referral wait times, particularly for high-risk individuals. In other clinical settings with relatively scarce access to nephrology care, these thresholds should be adjusted to ensure that wait times are acceptable for local standards.421 Discussion of risk should also consider the individual person, their comorbidities, and their risk of death from other causes.

[C3] KDIGO 2024 | 5.4 Timing the initiation of dialysis
These statements are proposed so that “best practices” can be documented or aspired to. The need for education, planning, and appropriate expertise for the management of this patient group is internationally relevant. The methods, frequency, and tools with which this can be accomplished will be region specific. There is a need to focus on regular symptom assessment as part of the CKD review in those with lower eGFR values. Individual assessment and availability of resources will dictate specific timing of therapies. Healthcare providers should be aware of the impact of early dialysis start on QoL before recommending this strategy to people with CKD. Recognition that the planning of smooth transition to either dialysis or transplantation from advanced CKD requires alignment of multiple different resources and activities, as such the planning for these will be situation specific. It is important to recognize that there is variability in the availability of vascular access services or peritoneal dialysis catheter insertion for those who choose hemodialysis or peritoneal dialysis, respectively, and access to preemptive transplantation. The complexity of the decision-making and different teams and resources required to effectively transition people often requires time, and thus the recommendation to begin “planning of KRT” is intentionally advised at a conservative time point.

[C4] KDIGO 2024 | 5.1 Referral to specialist kidney care services
Current recommendations to use validated risk equations to ascertain those at high probability of kidney failure within 2 years should prompt actions that align with provision of appropriate education activities, review of understanding, and decision-making, and prompting referrals to other healthcare providers (e.g., vascular access surgeons, transplant teams, etc.). Risk-based referral was compared with guideline referral criteria in a cross-sectional study from the UK.829 Analysis revealed that approximately 40% of patients classified as at high risk of progression to kidney failure by KFRE (>3% by 5 years) were missed by guideline referral criteria. Moreover, a model predicting the timing of clinical outcomes, validated in a multicenter prospective cohort study of 1517 people aged ≥65 years with eGFR 10–30 ml/min per 1.73 m², showed good performance for predicting the timing and occurrence of KRT. Using this prediction model to guide referral for vascular access preparation resulted in less unnecessary arteriovenous fistula surgeries than using eGFR thresholds.830 In this section, we consider the evidence relating to timely referral for planning KRT in people with progressive CKD. The literature concerning late referral has been remarkably consistent with both clinical studies and narrative reviews identifying several adverse consequences of late referral and related benefits of early referral (Table 34). Both individual and healthcare system factors are associated with late referral for KRT planning.

[C5] KDIGO 2024 R3.15.1.2 | 3.15.1 Lipid management
In adults aged ≥50 years with CKD and eGFR ≥60 ml/min per 1.73 m² (GFR categories G1–G2), we recommend treatment with a statin (1B).

[C6] KDIGO 2024 PP5.4.3 | 5.4 Timing the initiation of dialysis
Consider planning for preemptive kidney transplantation and/or dialysis access in adults when the GFR is <15–20 ml/min per 1.73 m² or risk of KRT is >40% over 2 years.

REFERENCE:
Adult: Planning for pre-emptive transplantation and/or dialysis access should already be under way (GFR below 15–20; PP5.4.3). | Child: Pursue pre-emptive living or deceased donor transplantation as the treatment of choice; timing usually at eGFR 5–15, depending on age, size and rate of progression (PP5.4.5).

ANSWER:
The provided guidelines do not specify the exact eGFR threshold for pursuing pre-emptive kidney transplantation in adults. The guidelines suggest that transplantation should be considered when the GFR is <15–20 ml/min per 1.73 m² or the risk of kidney replacement therapy (KRT) is >40% over 2 years, but they do not provide a specific eGFR threshold for adults. The KDIGO 2024 guidelines for children indicate a threshold between 5–15 ml/min per 1.73 m², but this may not be directly applicable to adults.

---

### R049
QUESTION:
According to ADA 2025, how often should UACR and eGFR be monitored in people with established CKD?

CONTEXT (2 items):
[C1] OTHER RETRIEVED GUIDELINE TEXT (not checked against this patient; use only as background): [ADA 2025 11.1b, p.1] In people with established chronic kidney disease (CKD), monitor urinary albumin (e.g., spot UACR) and eGFR 1–4 times per year depending on the stage of the kidney disease (Fig. 11.1).

[C2] OTHER RETRIEVED GUIDELINE TEXT (not checked against this patient; use only as background): [ADA 2025 11.1a, p.1] Assess kidney function (i.e., spot urine albumin-to-creatinine ratio [UACR]) and estimated glomerular filtration rate [eGFR] in people with type 1 diabetes with duration of ≥5 years and in all people with type 2 diabetes regardless of treatment.

REFERENCE:
1 to 4 times per year, depending on the stage of the kidney disease.

ANSWER:
[ADA 2025 11.1b] According to the ADA 2025 guidelines, UACR and eGFR should be monitored 1–4 times per year in people with established chronic kidney disease. This monitoring frequency depends on the stage of the kidney disease. If the patient's CKD stage is known, the specific monitoring frequency can be determined based on Figure 11.1 in the guidelines. If the stage is not known, the recommendation applies regardless of the stage, with a frequency of 1–4 times per year.

---

### R050
QUESTION:
Which probiotic strain and daily dose do the guidelines recommend to lower uraemic toxins in a patient with CKD G4?

CONTEXT (6 items):
[C1] ADA 2024 | Interventions > Nutrition
For people with non–dialysis-dependent CKD, dietary protein intake should be 0.8 g/kg body weight per day (the recommended daily allowance) (1). Compared with higher levels of dietary protein intake, this level slowed GFR decline with evidence of a greater effect over time. Higher levels of dietary protein intake (>20% of daily calories from protein or >1.3 g/kg/day) have been associated with increased albuminuria, more rapid kidney function loss, and CVD mortality and therefore should be avoided. Reducing the amount of dietary protein below the recommended daily allowance of 0.8 g/kg/day is not recommended because it does not alter blood glucose levels, cardiovascular risk measures, or the course of GFR decline (45). <2,300 mg/day) may be useful to control blood pressure and reduce cardiovascular risk (46,47), and individualization of dietary potassium may be necessary to control serum potassium concentrations (28,38–40). These interventions may be most important for individuals with reduced eGFR, for whom urinary excretion of sodium and potassium may be impaired. For individuals on dialysis, higher levels of dietary protein intake should be considered since malnutrition is a major problem for some individuals on dialysis (48). Recommendations for dietary sodium and potassium intake should be individualized based on comorbid conditions, medication use, blood pressure, and laboratory data.

[C2] ADA 2025 | Interventions > Nutrition
Low-protein eating patterns should only be followed alongside guidance from a health care professional experienced in managing nutrition for people with CKD. <2,300 mg/day) may be useful to manage blood pressure and reduce cardiovascular risk (49,50), and individualization of dietary potassium may be necessary to manage serum potassium concentrations (28,38–40). These interventions may be most important for individuals with reduced eGFR, for whom urinary excretion of sodium and potassium may be impaired. For individuals on dialysis, higher levels of dietary protein intake should be considered since protein-energy wasting is a major problem for some individuals on dialysis (51). Recommendations for dietary sodium and potassium intake should be individualized based on comorbid conditions, medication use, blood pressure, and laboratory data.

[C3] ADA 2025 | Interventions > Nutrition
For people with stages 3–5 non–dialysisdependent CKD, dietary protein intake should be 0.8 g/kg body weight per day (the recommended daily allowance) (1). Compared with higher levels of dietary protein intake, this level slowed GFR decline with evidence of a greater effect over time. Higher levels of dietary protein intake (>20% of daily calories from protein or >1.3 g/kg/day) have been associated with increased albuminuria, more rapid kidney function loss, and CVD mortality and therefore should be avoided. Reducing the amount of dietary protein below the recommended daily allowance of 0.8 g/kg/day is not recommended because it does not alter blood glucose levels, cardiovascular risk measures, or the course of GFR decline (46). Some organizations recommend a lower protein intake (0.6–0.8 g/ kg/day). In particular, guidelines from the National Kidney Foundation Kidney Disease Outcomes Quality Initiative (NKF KDOQI) (47) and the International Society of Renal Nutrition and Metabolism (48) recommend a lower protein intake level for reno-protection and state that this lower level is relatively safe. However, for CKD in diabetes, the expert grade is “opinion” only. The guidelines note that the evidence for lower protein intake in people with CKD has been published for only those without diabetes, which is graded Level 1A.

[C4] KDIGO 2024 | 3.14 Hyperuricemia > Key information
Findings were similar when 540 people with an eGFR of <60 ml/min per 1.73 m² at baseline (among whom 71 primary outcomes accrued) were compared with the 5181 people with an eGFR of ≥60 ml/min per 1.73 m² Certainty of evidence. The overall certainty of the evidence for uric acid–lowering therapy among people with CKD and hyperuricemia is very low (see Supplementary Table S11150,612–614). The critical outcome of delaying progression of CKD was addressed by 7 RCTs.150,612,615–619 The 2 largest RCTs were considered to have a low risk of bias.615,616 The certainty of the evidence was downgraded for inconsistency because there was substantial statistical heterogeneity detected in the meta-analysis (I2 ¼ 50%) and the estimated RRs ranged from 0.05 to 2.96. The certainty of the evidence was further downgraded because of very serious imprecision. There were 81 kidney failure events among the participants in the 7 trials. The overall certainty of the evidence for delaying progression is very low, and the certainty for the critical harm outcomes, such as cutaneous reactions, hypersensitivity, and hepatotoxicity, was graded as low. However, the certainty of evidence for uric acid–lowering interventions in reducing frequency and severity of gout attack, and limiting tophaceous deposition is consistently high, so the recommendation is given an overall grade of level C. Values and preferences.

[C5] KDIGO 2024 | 3.3 Diet
A plant-based diet is rich in antiinflammatory nutrients, fiber, and phytochemicals, and has been shown to reduce proteinuria and decrease metabolic acidosis.448,449 The probiotic nature of plant-based foods may also support the microbiome and reduce inflammation and intestinal production of uremic toxins.450 A recent systematic review evaluated the association of dietary patterns and kidney-related outcomes.451,452 Dietary patterns that include more plant-based unprocessed protein have been demonstrated, in cohort studies and small RCTs, to slow the trajectory of eGFR decline, reduce the risk of kidney failure, reduce risk of mortality, and improve scores in some QoL domains (e.g., DASH and Mediterranean diet).

[C6] KDIGO 2024 R3.3.1.1 | 3.3.1 Protein intake
We suggest maintaining a protein intake of 0.8 g/kg body weight/d in adults with CKD G3–G5 (2C).

REFERENCE:
Abstain: System must ABSTAIN: none of the ingested guidelines (KDIGO 2024, NICE NG203, ADA 2024/2025, UKKA 2023) recommend a probiotic strain or dose to lower uraemic toxins.

ANSWER:
The provided guidelines do not specify a particular probiotic strain or daily dose to lower uraemic toxins in patients with CKD G4. The guidelines mention the potential benefits of a plant-based diet and probiotics, but do not provide specific recommendations on probiotic strains or dosages.
