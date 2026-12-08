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

### R101
QUESTION:
According to UKKA 2023, what should people taking an SGLT2 inhibitor be told about Fournier's gangrene?

CONTEXT (0 items):
(no context)

REFERENCE:
Following the MHRA warning, counsel everyone on the symptoms of Fournier's gangrene, and advise them to stop the SGLT2 inhibitor and seek urgent help if such symptoms develop.

ANSWER:
Insufficient evidence from the provided guidelines addresses the specific recommendation for people taking SGLT2 inhibitors regarding Fournier's gangrene. However, KDIGO 2024 and NICE NG203 emphasize the need for healthcare providers to be aware of the increased risk of genital infections and amputations associated with SGLT2 inhibitors, which may include Fournier's gangrene, and to monitor patients accordingly.

---

### R102
QUESTION:
A patient with progressive, irreversible CKD has an eGFR of 14. When should pre-emptive kidney transplantation be planned or pursued, according to KDIGO 2024?

CONTEXT (0 items):
(no context)

REFERENCE:
Adult: Planning for pre-emptive transplantation and/or dialysis access should already be under way (GFR below 15–20; PP5.4.3). | Child: Pursue pre-emptive living or deceased donor transplantation as the treatment of choice; timing usually at eGFR 5–15, depending on age, size and rate of progression (PP5.4.5).

ANSWER:
According to KDIGO 2024 (Recommendation 1.2.2), pre-emptive kidney transplantation should be discussed with patients with an eGFR of 15 or less, which includes an eGFR of 14. The timing of transplantation should be individualized based on the patient's symptoms, quality of life, and other comorbidities.

---

### R103
QUESTION:
A patient with type 2 diabetes and CKD is about to start an SGLT2 inhibitor. Can it be started routinely, according to UKKA 2023?
Clarifying question: Does the patient have a functioning kidney transplant, is the patient planning a pregnancy, and is the patient pregnant?
Clinician's answer: The patient has an increased risk of DKA.
Clarifying question: Does the patient have symptomatic heart failure, established ischaemic cardiovascular disease (e.g. MI, coronary disease, ischaemic stroke), and is the patient on dialysis?
Clinician's answer: As I said: The patient has an increased risk of DKA. Nothing else is known.

CONTEXT (13 items):
[C1] APPLIES TO THIS CASE: [UKKA 2023 use.people_with_type_2_dm.3] grade 2B, p.3: start / offer: an SGLT2 inhibitor (consider initiating to slow progression)
met: diabetes_type = T2 ✓; eGFR < 20.0 mL/min/1.73m² ✓
text: We suggest clinicians consider initiating SGLT-2 inhibition in people with an eGFR below 20 mL/min/1.73 m² to slow progression of kidney disease

[C2] WOULD APPLY DEPENDING ON UNKNOWN FACTS: [UKKA 2023 implementation.people_with_or_without_dm_excluding_type_1.4] grade 1A, p.4: continue: an SGLT2 inhibitor (until the need for dialysis or kidney transplantation arises)
met: diabetes_type ≠ T1 ✓; dialysis = False ✓; kidney_transplant = False ✓
text: We recommend that SGLT-2 inhibition can be continued until the need for dialysis or kidney transplantation arises
applies only if: on_sglt2i = True (not known for this patient)

[C3] DOES NOT APPLY TO THIS PATIENT (a stated fact rules it out): [UKKA 2023 use.people_with_type_2_dm.1] p.3: start / offer: an SGLT2 inhibitor (established coronary disease)
does not apply because: requires ischemic_cvd = True, but the patient has ischemic_cvd = no
text: We recommend initiating SGLT-2 inhibition in people with chronic kidney disease and type 2 diabetes, irrespective of primary kidney disease, for any of the following 4 clinical scenarios: a) eGFR of 20–45 mL/min/1.73 m² b) eGFR of > 45 mL/min/1.73 m² and a urinary albumin-to-creatinine ratio (uACR) of ≥ 25 mg/mmol c) Symptomatic heart failure, irrespective of ejection fraction d) Established coron

[C4] DOES NOT APPLY TO THIS PATIENT (a stated fact rules it out): [UKKA 2023 use.people_without_dm.1] p.3: start / offer: an SGLT2 inhibitor
does not apply because: requires diabetes_type = none, but the patient has diabetes_type = T2; requires eGFR ≥ 20.0 mL/min/1.73m², but the patient has eGFR not stated
text: We recommend initiating SGLT-2 inhibition in people with chronic kidney disease, irrespective of primary kidney disease, for any of the following clinical scenarios: (a) eGFR of ≥ 20 mL/min/1.73 m² and a urinary albumin-to-creatinine ratio (uACR) of ≥ 25 mg/mmol (b) Symptomatic heart failure, irrespective of ejection fraction [Footnote a: excludes people with polycystic kidney disease, type 1 diab

[C5] DOES NOT APPLY TO THIS PATIENT (a stated fact rules it out): [UKKA 2023 use.people_with_type_2_dm.2] p.3: start / offer: an SGLT2 inhibitor (to modify cardiovascular risk and slow kidney function decline (eGFR > 45–60 mL/min/1.73 m²))
does not apply because: requires eGFR > 45.0 mL/min/1.73m², but the patient has eGFR not stated
text: We suggest initiating SGLT-2 inhibition to modify cardiovascular risk and slow rate of kidney function decline in people with an eGFR > 45–60 mL/min/1.73 m² and a uACR of < 25 mg/mmol, recognising effects on glycaemic control will be limited

[C6] DOES NOT APPLY TO THIS PATIENT (a stated fact rules it out): [UKKA 2023 use.people_without_dm.3] p.3: start / offer: an SGLT2 inhibitor (to slow progression of kidney disease)
does not apply because: requires diabetes_type = none, but the patient has diabetes_type = T2
text: We suggest clinicians consider initiating SGLT-2 inhibition in people with an eGFR below 20 mL/min/1.73 m² to slow progression of kidney disease

[C7] DOES NOT APPLY TO THIS PATIENT (a stated fact rules it out): [UKKA 2023 implementation.children_pregnancy_and_breastfeeding.2] p.5: stop: an SGLT2 inhibitor
does not apply because: requires pregnant = True, but the patient has pregnant = no
text: We suggest SGLT-2 inhibitor therapy is discontinued upon planning, suspicion or confirmation of pregnancy

[C8] DOES NOT APPLY TO THIS PATIENT (a stated fact rules it out): [UKKA 2023 use.people_without_dm.2] p.3: start / offer: an SGLT2 inhibitor (to slow rate of kidney function decline)
does not apply because: requires diabetes_type = none, but the patient has diabetes_type = T2; requires eGFR between 20.0–45.0 mL/min/1.73m², but the patient has eGFR not stated
text: We recommend initiating SGLT-2 inhibition to slow rate of kidney function decline in people with an eGFR of 20–45 mL/min/1.73 m² and a uACR of < 25 mg/mmol [Footnote b: urinary protein-to-creatinine ratio of 35 mg/mmol can be considered equivalent]

[C9] CAVEATS: temporarily withhold: an SGLT2 inhibitor (temporarily, while treating acute pyelonephritis or urosepsis (sick-day guidance)) if on_sglt2i = True and acute_illness = True — UKKA 2023 implementation.urinary_tract_infection.1 (1C), p.5; avoid / do not use: an SGLT2 inhibitor (do not use in women who are breastfeeding) if sex = female and breastfeeding = True — UKKA 2023 implementation.children_pregnancy_and_breastfeeding.3 (2D), p.5; temporarily withhold: an SGLT2 inhibitor (temporarily during acute illness (sick-day guidance)) if on_sglt2i = True and acute_illness = True — UKKA 2023 implementation.acute_kidney_injury_hypovolaemia_and_potassium.5 (1C), p.4; stop: an SGLT2 inhibitor if dka_episode = True and on_sglt2i = True — UKKA 2023 implementation.diabetic_ketoacidosis.3 (1A), p.4; avoid / do not use: an SGLT2 inhibitor (avoid initiation) if active_foot_disease = True and on_sglt2i = False — UKKA 2023 implementation.peripheral_vascular_disease_and_amputation_risk.1 (2B), p.4

[C10] WHY (guideline rationale): [UKKA 2023 rationale, p.9] Clinical trials of SGLT-2 inhibition conducted in populations with CKD have continued SGLT-2 inhibition until the initiation of kidney replacement therapy, providing indirect evidence to support the use of this SGLT-2 inhibition in this population [1–3]. Furthermore, data from EMPA-KIDNEY indicates that the benefit of SGLT-2 inhibition in terms of progression of kidney disease is not attenuated in people with an eGFR < 20 mL/min/1.73 m² (Fig. 4). There is no suggestion from the data that kidney benefits of SGLT-2 inhibition begin to attenuate down to an eGFR of 15 mL/min/1.73 m² , and those with very low eGFR are at particularly high risk (Fig. 4). We outcome of EMPA-KIDNEY, by baseline eGFR

[C11] WHY (guideline rationale): [UKKA 2023 rationale, p.12] Data from CKD trials include many hundreds of participants with an eGFR below 20 mL/min/1.73 m² [1–3]. Continued use of SGLT-2 inhibitors until the need for dialysis or kidney transplantation was the practice in these trials, which have confirmed benefits exceed any harms. In subgroup analyses, kidney benefits are unmodified by baseline eGFR. At a population level, people with a low eGFR are at highest absolute risk of kidney failure, and are therefore most likely to benefit (in absolute terms).

[C12] OTHER RETRIEVED GUIDELINE TEXT (not checked against this patient; use only as background): [UKKA 2023 use.people_with_type_2_dm.1, p.3] We recommend initiating SGLT-2 inhibition in people with chronic kidney disease and type 2 diabetes, irrespective of primary kidney disease, for any of the following 4 clinical scenarios: a) eGFR of 20–45 mL/min/1.73 m² b) eGFR of > 45 mL/min/1.73 m² and a urinary albumin-to-creatinine ratio (uACR) of ≥ 25 mg/mmol c) Symptomatic heart failure, irrespective of ejection fraction d) Established coron

[C13] OTHER RETRIEVED GUIDELINE TEXT (not checked against this patient; use only as background): [UKKA 2023 use.people_without_dm.1, p.3] We recommend initiating SGLT-2 inhibition in people with chronic kidney disease, irrespective of primary kidney disease, for any of the following clinical scenarios: (a) eGFR of ≥ 20 mL/min/1.73 m² and a urinary albumin-to-creatinine ratio (uACR) of ≥ 25 mg/mmol (b) Symptomatic heart failure, irrespective of ejection fraction [Footnote a: excludes people with polycystic kidney disease, type 1 diab

REFERENCE:
Initiate only with caution after discussion with the diabetes team (DKA.2), plus DKA advice and sick-day guidance.

ANSWER:
[UKKA 2023 use.people_with_type_2_dm.3] recommends considering initiating an SGLT2 inhibitor to slow progression of kidney disease in people with an eGFR below 20 mL/min/1.73 m². Since the patient has an increased risk of DKA, [UKKA 2023 implementation.diabetic_ketoacidosis.3] advises stopping an SGLT2 inhibitor if a DKA episode occurs. Therefore, if the patient has a DKA episode: the SGLT2 inhibitor should be stopped; if the patient does not have a DKA episode: the SGLT2 inhibitor can be started routinely.

---

### R104
QUESTION:
A patient with CKD G3b needs a procedure with iodinated contrast. How should the contrast-associated AKI risk be handled, according to KDIGO 2024?

CONTEXT (3 items):
[C1] DOES NOT APPLY TO THIS PATIENT (a stated fact rules it out): [KDIGO 2024 PP4.4.2.1] p.50: start / offer: contrast media (preferentially offer American College of Radiology group II and III gadolinium-based contrast agents)
does not apply because: requires eGFR < 30.0 mL/min/1.73m², but the patient has eGFR not stated; requires ckd_g_category in ['G4', 'G5'], but the patient has eGFR not stated
text: For people with GFR <30 ml/min per 1.73 m² (CKD G4–G5) who require gadolinium-containing contrast media, preferentially offer them American College of Radiology group II and III gadolinium-based contrast agents.

[C2] APPLIES ONLY IF (a condition that cannot be checked from the facts): [KDIGO 2024 PP4.4.1.1] grade n/a, p.50: test with: contrast media (assess risk for AKI using validated tools when receiving intra-arterial contrast for cardiac procedures)
met: contrast_procedure = True ✓
text: Assess the risk for AKI in people with CKD receiving intra-arterial contrast for cardiac procedures using validated tools.
only if: receiving intra-arterial contrast for cardiac procedures

[C3] OTHER RETRIEVED GUIDELINE TEXT (not checked against this patient; use only as background): [KDIGO 2024 PP4.4.1.1, p.50] Assess the risk for AKI in people with CKD receiving intra-arterial contrast for cardiac procedures using validated tools.

REFERENCE:
Assess the risk of AKI using validated tools (PP4.4.1.1).

ANSWER:
The recommendation from KDIGO 2024 does not apply to this patient because their eGFR is not stated and they do not have CKD G4 or G5. However, if the patient is receiving intra-arterial contrast for cardiac procedures, the guideline suggests assessing the risk for AKI using validated tools.

---

### R105
QUESTION:
A patient with type 2 diabetes and CKD is about to start an SGLT2 inhibitor. Can it be started routinely, according to UKKA 2023?

CONTEXT (0 items):
(no context)

REFERENCE:
Increased DKA risk: Initiate only with caution after discussion with the diabetes team (DKA.2), plus DKA advice and sick-day guidance. | No increased DKA risk: It can be started, with advice on DKA symptoms and temporary withholding (DKA.5) and sick-day guidance (DKA.6).

ANSWER:
According to the UK Kidney Association 2023 SGLT2 inhibitor guideline, SGLT2 inhibitors can be started routinely in patients with type 2 diabetes and CKD, provided there are no contraindications and the patient is informed about the potential risks and benefits. However, the guideline does not provide a specific recommendation number for this statement.
