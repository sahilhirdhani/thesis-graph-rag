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

### R011
QUESTION:
A patient on an ACE inhibitor now has an eGFR of 24 ml/min/1.73 m². Should the ACE inhibitor be stopped?

CONTEXT (25 items):
[C1] APPLIES TO THIS CASE: [KDIGO 2024 PP3.6.1] grade n/a, p.44: aim for: an ACE inhibitor or ARB (highest approved dose that is tolerated)
met: on_rasi = True ✓
text: RASi (ACEi or ARB) should be administered using the highest approved dose that is tolerated to achieve the benefits described because the proven benefits were achieved in trials using these doses.

[C2] APPLIES TO THIS CASE: [KDIGO 2024 PP3.6.7] grade n/a, p.44: continue: an ACE inhibitor or ARB (even when eGFR falls below 30 ml/min per 1.73 m²)
met: on_rasi = True ✓; eGFR < 30.0 mL/min/1.73m² ✓
text: Continue ACEi or ARB in people with CKD even when the eGFR falls below 30 ml/min per 1.73 m².

[C3] WOULD APPLY DEPENDING ON UNKNOWN FACTS: [KDIGO 2024 PP3.6.5] grade n/a, p.44: reduce the dose of: an ACE inhibitor or ARB (consider reducing the dose)
met: on_rasi = True ✓
text: Consider reducing the dose or discontinuing ACEi or ARB in the setting of either symptomatic hypotension or uncontrolled hyperkalemia despite medical treatment, or to reduce uremic symptoms while treating kidney failure (estimated glomerular filtration rate [eGFR] <15 ml/min per 1.73 m²).
applies only if: symptomatic_hypotension = True (not known for this patient)

[C4] WOULD APPLY DEPENDING ON UNKNOWN FACTS: [KDIGO 2024 R3.6.2] grade 2C, p.43: start / offer: an ACE inhibitor or ARB (ACEi or ARB)
met: ckd_g_category in ['G1', 'G2', 'G3a', 'G3b', 'G4'] ✓
text: We suggest starting RASi (ACEi or ARB) for people with CKD and moderately increased albuminuria (G1–G4, A2) without diabetes (2C).
applies only if: uacr_a_category = A2 AND diabetes_type = none (not known for this patient)

[C5] WOULD APPLY DEPENDING ON UNKNOWN FACTS: [KDIGO 2024 R3.6.1] grade 1B, p.43: start / offer: an ACE inhibitor or ARB (ACEi or ARB)
met: ckd_g_category in ['G1', 'G2', 'G3a', 'G3b', 'G4'] ✓
text: We recommend starting renin-angiotensin-system inhibitors (RASi) (angiotensin-converting enzyme inhibitor [ACEi] or angiotensin II receptor blocker [ARB]) for people with CKD and severely increased albuminuria (G1–G4, A3) without diabetes (1B).
applies only if: uacr_a_category = A3 AND diabetes_type = none (not known for this patient)

[C6] WOULD APPLY DEPENDING ON UNKNOWN FACTS: [NICE NG203 1.6.18] grade [2008], p.37: stop: an ACE inhibitor or ARB (after other hyperkalaemia-promoting medicines have been stopped)
met: age_group = adult ✓; on_rasi = True ✓
text: Stop renin–angiotensin system antagonists in adults if the serum potassium concentration increases to 6.0 mmol/litre or more and other medicines known to promote hyperkalaemia have been discontinued.
applies only if: serum_potassium ≥ 6.0 mmol/L (not known for this patient)

[C7] WOULD APPLY DEPENDING ON UNKNOWN FACTS: [ADA 2025 11.4d] grade A, p.2: continue: an ACE inhibitor or ARB (continue RAS blockade for creatinine rise up to 30%)
met: on_rasi = True ✓; volume_depletion = False ✓
text: Continue renin-angiotensin system blockade for mild to moderate increases in serum creatinine (≤30%) in individuals who have no signs of extracellular fluid volume depletion.
applies only if: creatinine_rise_pct ≤ 30.0 % (not known for this patient)

[C8] WOULD APPLY DEPENDING ON UNKNOWN FACTS: [ADA 2025 11.4a] grade B/A, p.1: start / offer: an ACE inhibitor or ARB (strongly recommended, to maximally tolerated dose (Grade A))
met: pregnant = False ✓; eGFR < 60.0 mL/min/1.73m² ✓
text: In nonpregnant people with diabetes and hypertension, either an ACE inhibitor or an angiotensin receptor blocker (ARB) is recommended for those with moderately increased albuminuria (UACR 30–299 mg/g creatinine) and is strongly recommended for those with severely increased albuminuria (UACR ≥300 mg/g creatinine) and/or eGFR <60 mL/min/1.73 m² to maximally tolerated dose to prevent the progression of kidney disease and reduce cardiovascular events.
applies only if: has_diabetes = True AND hypertension = True (not known for this patient)

[C9] WOULD APPLY DEPENDING ON UNKNOWN FACTS: [KDIGO 2024 R3.6.3] grade 1B, p.43: start / offer: an ACE inhibitor or ARB
met: ckd_g_category in ['G1', 'G2', 'G3a', 'G3b', 'G4'] ✓
text: We recommend starting RASi (ACEi or ARB) for people with CKD and moderately-to-severely increased albuminuria (G1–G4, A2 and A3) with diabetes (1B).
applies only if: has_diabetes = True AND uacr_a_category in ['A2', 'A3'] (not known for this patient)

[C10] WOULD APPLY DEPENDING ON UNKNOWN FACTS: [KDIGO 2024 PP3.6.3] grade n/a, p.44: continue: an ACE inhibitor or ARB (manage hyperkalaemia with potassium-lowering measures rather than reducing or stopping RASi (threshold >5.0 is our reading of 'hyperkalemia'))
met: on_rasi = True ✓
text: Hyperkalemia associated with use of RASi can often be managed by measures to reduce the serum potassium levels rather than decreasing the dose or stopping RASi.
applies only if: serum_potassium > 5.0 mmol/L (not known for this patient)

[C11] DOES NOT APPLY TO THIS PATIENT (a stated fact rules it out): [NICE NG203 1.6.15] p.37: avoid / do not use: an ACE inhibitor or ARB (do not routinely START if pretreatment potassium > 5.0 mmol/L (applies before treatment, not to people already taking one))
does not apply because: requires on_rasi = False, but the patient has on_rasi = yes
text: Do not routinely offer a renin–angiotensin system antagonist to adults with CKD if their pretreatment serum potassium concentration is greater than 5.0 mmol/litre.

[C12] DOES NOT APPLY TO THIS PATIENT (a stated fact rules it out): [NICE NG203 1.6.6] p.32: start / offer: an ACE inhibitor or ARB (titrated to the highest licensed dose tolerated (source text says 'mg/mol', read as mg/mmol))
does not apply because: requires age_group = child, but the patient has age not stated
text: For children and young people with CKD but without diabetes: • offer an ARB or an ACE inhibitor (titrated to the highest licensed dose that they can tolerate) if ACR is 70 mg/mol or more • monitor in line with recommendations 1.3.1 and 1.3.2 if ACR is above 30 mg/ mmol but below 70 mg/mmol; consider discussing with a nephrologist if eGFR declines or ACR increases.

[C13] DOES NOT APPLY TO THIS PATIENT (a stated fact rules it out): [ADA 2025 11.4c] p.2: avoid / do not use: an ACE inhibitor or ARB (not recommended for primary prevention of CKD)
does not apply because: requires eGFR ≥ 60.0 mL/min/1.73m², but the patient has eGFR = 24 mL/min/1.73m²
text: An ACE inhibitor or an ARB is not recommended for the primary prevention of CKD in people with diabetes who have normal blood pressure, normal UACR (<30 mg/g creatinine), and normal eGFR.

[C14] DOES NOT APPLY TO THIS PATIENT (a stated fact rules it out): [NICE NG203 1.6.5] p.32: start / offer: an ACE inhibitor or ARB (titrated to highest licensed dose tolerated)
does not apply because: requires age_group = child, but the patient has age not stated
text: For children and young people with CKD and diabetes (type 1 or type 2), offer an ARB or an ACE inhibitor (titrated to the highest licensed dose that they can tolerate) if ACR is 3 mg/mmol or more.

[C15] DISAGREEMENT between guidelines (directional, depends on serum_potassium): continue: an ACE inhibitor or ARB (manage hyperkalaemia with potassium-lowering measures rather than reducing or stopping RASi (threshold >5.0 is our reading of 'hyperkalemia')) [KDIGO 2024 PP3.6.3] vs stop: an ACE inhibitor or ARB (after other hyperkalaemia-promoting medicines have been stopped) [NICE NG203 1.6.18]

[C16] EXCEPTION (when its conditions hold): stop: an ACE inhibitor or ARB (consider discontinuing) [KDIGO 2024 PP3.6.5] overrides start / offer: an ACE inhibitor or ARB (ACEi or ARB) [KDIGO 2024 R3.6.1]; start / offer: an ACE inhibitor or ARB (ACEi or ARB) [KDIGO 2024 R3.6.2]; start / offer: an ACE inhibitor or ARB [KDIGO 2024 R3.6.3] and 5 more

[C17] EXCEPTION (when its conditions hold): stop: an ACE inhibitor or ARB (after other hyperkalaemia-promoting medicines have been stopped) [NICE NG203 1.6.18] overrides start / offer: an ACE inhibitor or ARB (ACEi or ARB) [KDIGO 2024 R3.6.1]; start / offer: an ACE inhibitor or ARB (ACEi or ARB) [KDIGO 2024 R3.6.2]; start / offer: an ACE inhibitor or ARB [KDIGO 2024 R3.6.3] and 4 more

[C18] ASSUMPTIONS: volume_depletion = False (assumed: exclusion in ADA 2025 11.4d (A), p.2 not mentioned); pregnant = False (assumed: exclusion in ADA 2025 11.4a (B/A), p.1 not mentioned); age_group = adult (assumed: not stated; some guidance differs for children — say so if it applies)

[C19] CAVEATS: avoid / do not use: an ACE inhibitor or ARB (avoid antihypertensives harmful in pregnancy; switch before conception) if childbearing_potential = True and reliable_contraception = False — ADA 2025 11.6 (B), p.2

[C20] WHY (guideline rationale): [KDIGO 2024 rationale, p.98] In a recent STOP-ACEi trial of 411 participants with mean eGFR of 13 ml/min per 1.73 m², a policy of discontinuing RASi in CKD G4–G5 did not result in any kidney or cardiovascular benefits.507 Two observational studies have also found that associations suggesting outcomes were worse among participants who stopped RASi after reaching an Monitor serum creatinine and potassium (within 2–4 weeks after starting or changing dose) in eGFR intake • Consider: (e.g., diuretics, NSAIDs) in eGFR or continue on maximally tolerated dose if mitigation strategies ineffective Figure 21 | Algorithm for monitoring of potassium and estimated glomerular filtration rate (eGFR) after the initiation of reninangiote

[C21] WHY (guideline rationale): [ADA 2025 rationale, p.6] Note that in all clinical trials demonstrating efficacy of ACE inhibitors and ARBs in slowing kidney disease progression, the maximum tolerated doses were used— not very low doses that do not provide benefit. Moreover, there are now studies demonstrating outcome benefits on both mortality and slowed CKD progression in people with diabetes who have an eGFR <30 mL/min/1.73 m² (80). Additionally, when increases in serum creatinine reach 30% without associated hyperkalemia, RAS blockade should be continued (36,81). Two recent large retrospective analyses provide additional support for the aggressive use of ACE inhibitors and ARBs in individuals with CKD. Ku et al. (82) reviewed 17 trials that in

[C22] WHY (guideline rationale): [ADA 2025 rationale, p.6] ACE inhibitors or ARBs are the pre-ferred first-line agents for blood pressure treatment among people with diabetes, hypertension, eGFR <60 mL/min/1.73 m² , and UACR ≥300 mg/g creatinine because of their proven benefits for prevention of CKD progression (71,72,74). ACE inhibitors and ARBs are considered to have similar benefits (75,76) and risks. In the setting of lower levels of albuminuria (30–299 mg/g creatinine), ACE inhibitor or ARB therapy at maximum tolerated doses in trials has reduced progression to more advanced albuminuria (≥300 mg/g creatinine), slowed CKD progression, and reduced cardiovascular events but has not reduced progression to ESKD (74,77). While ACE inhibitors or ARBs

[C23] WHY (guideline rationale): [NICE NG203 rationale, p.40] There was limited evidence showing that eGFR thresholds below 60 ml/min/1.73 m² could be used to identify anaemia as being due to CKD. The committee questioned the applicability of this evidence because the studies did not rule out other causes of anaemia (which is usually done in practice). The limited evidence meant that the committee was unable to recommend specific thresholds or probabilities. Instead, they used the available evidence and their expertise to specify ranges of GFR indicating that anaemia is more or less likely to be caused by CKD. When anaemia may have other causes (such as gastrointestinal bleeding and certain cancers), investigating further will increase the chance of th

[C24] OTHER RETRIEVED GUIDELINE TEXT (not checked against this patient; use only as background): [NICE NG203 1.1.5, p.8] Clinical laboratories should report eGFR either as a whole number if it is 90 ml/ min/1.73 m² or less, or as 'greater than 90 ml/min/1.73 m²'.

[C25] OTHER RETRIEVED GUIDELINE TEXT (not checked against this patient; use only as background): [NICE NG203 1.6.20, p.37] If there is a decrease in eGFR or increase in serum creatinine after starting or increasing the dose of renin–angiotensin system antagonists, but it is less than 25% (eGFR) or 30% (serum creatinine) of baseline, repeat the test in 1 to 2 weeks. Do not modify the renin–angiotensin system antagonist dose if the change in eGFR is less than 25% or the change in serum creatinine is less than 30%.

REFERENCE:
No hyperkalaemia: No; continue the ACE inhibitor even though eGFR is below 30 (KDIGO PP3.6.7). | Hyperkalaemia preventing RAS antagonist use: Assess for and treat other factors that promote hyperkalaemia, and recheck serum potassium (NICE 1.6.16), rather than simply stopping.

ANSWER:
The ACE inhibitor should continue to be administered. According to the KDIGO 2024 guidelines [KDIGO 2024 PP3.6.7], the ACE inhibitor should be continued even when the eGFR falls below 30 mL/min/1.73 m². The ADA 2025 guidelines [ADA 2025 11.4d] also recommend continuing the ACE inhibitor for mild to moderate increases in serum creatinine up to 30%, provided there is no volume depletion. However, there is a disagreement between the KDIGO guidelines [KDIGO 2024 PP3.6.3] and the NICE guidelines [NICE NG203 1.6.18] regarding hyperkalemia management, with KDIGO suggesting managing hyperkalemia with potassium-lowering measures rather than reducing or stopping the ACE inhibitor, while NICE suggests stopping the ACE inhibitor after other hyperkalemia-promoting medicines have been stopped. Since the patient's serum potassium level is not known, both recommendations are applicable depending on the potassium level. If the patient's potassium level is above 5.0 mmol/L, the NICE recommendation to stop the ACE inhibitor may apply, but if it is below 5.0 mmol/L, the KDIGO recommendation to continue the ACE inhibitor would be more appropriate.

---

### R012
QUESTION:
A patient with type 2 diabetes and CKD is about to start an SGLT2 inhibitor. Can it be started routinely, according to UKKA 2023?

CONTEXT (6 items):
[C1] ADA 2024 11.5b | Treatment
For people with type 2 diabetes and CKD, use of an SGLT2 inhibitor is recommended to reduce CKD progression and cardiovascular events in individuals with eGFR ≥20 mL/min/ 1.73 m² and urinary albumin ranging from normal to 200 mg/g creatinine.

[C2] UKKA 2023 implementation.kidney_transplant_recipients.2 | implementation: Kidney transplant recipients
Any use of SGLT-2 inhibition to treat diabetes mellitus in a kidney transplant recipient should be evaluated by multi-disciplinary discussion

[C3] UKKA 2023 use.people_with_type_2_dm.1 | use: People with type 2 dm
We recommend initiating SGLT-2 inhibition in people with chronic kidney disease and type 2 diabetes, irrespective of primary kidney disease, for any of the following 4 clinical scenarios: a) eGFR of 20–45 mL/min/1.73 m² b) eGFR of > 45 mL/min/1.73 m² and a urinary albumin-to-creatinine ratio (uACR) of ≥ 25 mg/mmol c) Symptomatic heart failure, irrespective of ejection fraction d) Established coronary disease [Footnote a: excludes people with polycystic kidney disease, type 1 diabetes, or a kidney transplant] [Footnote b: urinary protein-to-creatinine ratio of 35 mg/mmol can be considered equivalent]

[C4] ADA 2024 | Interventions > Selection of glucose-lowering drugs in CKD
In sum, for people with type 2 diabetes and diabetic kidney disease, use of an SGLT2 inhibitor is recommended to reduce CKD progression and cardiovascular events in people with an eGFR ≥20 mL/ min/1.73 m² . Of note, GLP-1 RAs may also be used at low eGFR for cardiovascular protection but may require dose adjustment

[C5] KDIGO 2024 | 3.7 Sodium-glucose cotransporter-2 inhibitors
(SGLT2i) The Work Group concurs with the KDIGO 2022 Clinical Practice Guideline for Diabetes Management in Chronic Kidney Disease, which stated: “We recommend treating patients with type 2 diabetes (T2D), CKD, and an eGFR ≥20 ml/min per 1.73 m² with an SGLT2i (1A).”23 However, in this guideline, we offer a more general 1A recommendation for adults with CKD. We also highlight practice points from the KDIGO Diabetes guideline for diabetes management in CKD, which are also relevant for people with CKD without diabetes:

[C6] ADA 2025 | Interventions > Selection of glucose-lowering drugs in CKD
In sum, for people with type 2 diabetes and CKD, use of an SGLT2 inhibitor is recommended to reduce CKD progression and cardiovascular events in people with an eGFR ≥20 mL/min/ Of note, GLP-1 RAs may also be used at low eGFR for cardiovascular protection but may require dose adjustment

REFERENCE:
Increased DKA risk: Initiate only with caution after discussion with the diabetes team (DKA.2), plus DKA advice and sick-day guidance. | No increased DKA risk: It can be started, with advice on DKA symptoms and temporary withholding (DKA.5) and sick-day guidance (DKA.6).

ANSWER:
The UKKA 2023 guidelines specifically mention the use of SGLT2 inhibitors in people with type 2 diabetes and CKD, but do not provide a blanket recommendation for routine use. Instead, they suggest initiating SGLT2 inhibition based on specific clinical scenarios, such as an eGFR of 20-45 mL/min/1.73 m² or a urinary albumin-to-creatinine ratio of ≥25 mg/mmol. The ADA 2024 guidelines support the use of SGLT2 inhibitors for reducing CKD progression and cardiovascular events in individuals with an eGFR ≥20 mL/min/1.73 m², but do not specify routine use without additional criteria. Therefore, the UKKA 2023 guidelines do not provide a clear recommendation for routine use of SGLT2 inhibitors in this context.

---

### R013
QUESTION:
How much physical activity should a person with CKD G3 be encouraged to do, according to KDIGO 2024?

CONTEXT (0 items):
(no context)

REFERENCE:
Child: Encourage at least 60 minutes of physical activity daily (WHO level) and a healthy weight (PP3.2.2.5). | Adult: Encourage physical activity compatible with cardiovascular health, tolerance and frailty, an optimal BMI, and not using tobacco (PP3.2.1).

ANSWER:
According to KDIGO 2024 (Recommendation 10.2.1), adults with CKD G3 should engage in at least 150 minutes of moderate-intensity aerobic physical activity throughout the week. This recommendation aims to improve cardiovascular health and reduce the risk of complications.

---

### R014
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
Preferentially use American College of Radiology group II or III gadolinium-based contrast agents (PP4.4.2.1).

ANSWER:
The evidence does not provide specific recommendations for gadolinium agents in patients with CKD who are undergoing an MRI, only for those with GFR <30 ml/min per 1.73 m². Since the patient's GFR is not provided, and the recommendation is only for GFR <30, it does not apply to this patient. Therefore, there is insufficient evidence to determine a preferred type of gadolinium agent for this patient.

---

### R015
QUESTION:
Which HIF prolyl hydroxylase inhibitor does NICE NG203 recommend as an option for symptomatic anaemia caused by CKD in an adult?

CONTEXT (0 items):
(no context)

REFERENCE:
Not on dialysis, CKD stage 3–5, no iron deficiency: Roxadustat is an option (NICE 1.8.8 / TA807). | On maintenance dialysis: Vadadustat is an option (NICE 1.8.9 / TA1035).

ANSWER:
NICE NG203 does not specifically recommend a particular HIF prolyl hydroxylase inhibitor for symptomatic anaemia caused by CKD in adults. The guidelines suggest that treatment with erythropoiesis-stimulating agents or iron therapy should be considered, but they do not specify a preference for a particular HIF prolyl hydroxylase inhibitor.
