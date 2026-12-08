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

### R171
QUESTION:
A patient taking an SGLT2 inhibitor develops a mycotic genital infection. Should the SGLT2 inhibitor be stopped?
Clarifying question: Has the patient developed diabetic ketoacidosis?
Clinician's answer: This is the patient's first episode.

CONTEXT (25 items):
[C1] APPLIES TO THIS CASE: [UKKA 2023 implementation.mycotic_genital_infections_and_fournier_s_gangrene.5] grade 2D, p.5: continue: an SGLT2 inhibitor (continue during treatment of mycotic genital infections)
met: on_sglt2i = True ✓; genital_infection = True ✓
text: We suggest that SGLT-2 inhibitor therapy can be continued during the treatment of mycotic genital infections

[C2] APPLIES TO THIS CASE: [UKKA 2023 implementation.people_with_or_without_dm_excluding_type_1.4] grade 1A, p.4: continue: an SGLT2 inhibitor (until the need for dialysis or kidney transplantation arises)
met: diabetes_type ≠ T1 ✓; on_sglt2i = True ✓; dialysis = False ✓; kidney_transplant = False ✓
text: We recommend that SGLT-2 inhibition can be continued until the need for dialysis or kidney transplantation arises

[C3] WOULD APPLY DEPENDING ON UNKNOWN FACTS: [KDIGO 2024 PP3.7.1] grade n/a, p.44: continue: an SGLT2 inhibitor (unless not tolerated or KRT is initiated)
met: on_sglt2i = True ✓; sglt2i_unsuitable = False ✓; dialysis = False ✓
text: Once an SGLT2i is initiated, it is reasonable to continue an SGLT2i even if the eGFR falls below 20 ml/min per 1.73 m², unless it is not tolerated or KRT is initiated.
applies only if: eGFR < 20.0 mL/min/1.73m² (not known for this patient)

[C4] WOULD APPLY DEPENDING ON UNKNOWN FACTS: [KDIGO 2024 PP3.7.2] grade n/a, p.44: temporarily withhold: an SGLT2 inhibitor (withhold during surgery)
met: on_sglt2i = True ✓
text: It is reasonable to withhold SGLT2i during times of prolonged fasting, surgery, or critical medical illness (when people may be at greater risk for ketosis).
applies only if: surgery_planned = True (not known for this patient)

[C5] WOULD APPLY DEPENDING ON UNKNOWN FACTS: [UKKA 2023 implementation.urinary_tract_infection.1] grade 1C, p.5: temporarily withhold: an SGLT2 inhibitor (temporarily, while treating acute pyelonephritis or urosepsis (sick-day guidance))
met: on_sglt2i = True ✓
text: We recommend temporary discontinuation of SGLT-2 inhibitors when treating acute pyelonephritis or urosepsis (see sick-day guidance in Section 5a.1.2 of the supplementary appendix)
applies only if: acute_illness = True (not known for this patient)

[C6] WOULD APPLY DEPENDING ON UNKNOWN FACTS: [UKKA 2023 implementation.acute_kidney_injury_hypovolaemia_and_potassium.5] grade 1C, p.4: temporarily withhold: an SGLT2 inhibitor (temporarily during acute illness (sick-day guidance))
met: on_sglt2i = True ✓
text: We recommend that SGLT-2 inhibitors are temporarily withheld during acute illness (see sick-day guidance in section 5a.1.2 of the supplementary appendix)
applies only if: acute_illness = True (not known for this patient)

[C7] WOULD APPLY DEPENDING ON UNKNOWN FACTS: [UKKA 2023 implementation.peripheral_vascular_disease_and_amputation_risk.1] grade 2B, p.4: temporarily withhold: an SGLT2 inhibitor (withhold while foot complication is active)
met: on_sglt2i = True ✓
text: We suggest avoiding initiation of SGLT-2 inhibitors in the presence of active foot disease (infection, ulceration and ischaemia) and withholding treatment in those who develop foot complications whilst taking an SGLT-2 inhibitor
applies only if: active_foot_disease = True (not known for this patient)

[C8] WOULD APPLY DEPENDING ON UNKNOWN FACTS: [UKKA 2023 implementation.diabetic_ketoacidosis.8] grade 2D, p.4: temporarily withhold: an SGLT2 inhibitor (for the duration of the fasting period, particularly for those who are elderly, on diuretics or have CKD)
met: on_sglt2i = True ✓
text: We suggest that for people who choose to intermittently fast (e.g. for Ramadan), and particularly for those who are elderly, on diuretics or have CKD, consider withholding SGLT-2 inhibitors for the duration of the fasting period and for those people with diabetes ketone testing should be undertaken if unwell
applies only if: intermittent_fasting = True (not known for this patient)

[C9] DOES NOT APPLY TO THIS PATIENT (a stated fact rules it out): [UKKA 2023 implementation.diabetic_ketoacidosis.3] p.4: stop: an SGLT2 inhibitor
does not apply because: requires dka_episode = True, but the patient has dka_episode = no
text: We recommend SGLT-2 inhibitors are discontinued when an individual develops DKA

[C10] DOES NOT APPLY TO THIS PATIENT (a stated fact rules it out): [UKKA 2023 implementation.diabetic_ketoacidosis.4] p.4: advise on: an SGLT2 inhibitor (discuss with person and clinical team whether benefits of re-introducing SGLT2i outweigh risks)
does not apply because: requires dka_episode = True, but the patient has dka_episode = no
text: We suggest that after an episode of DKA and where a clear contributing factor has been identified, there should be discussion with the person and clinical team to establish whether the benefits of re-introducing an SGLT-2 inhibitor outweigh the risks

[C11] DOES NOT APPLY TO THIS PATIENT (a stated fact rules it out): [UKKA 2023 implementation.children_pregnancy_and_breastfeeding.3] p.5: avoid / do not use: an SGLT2 inhibitor (do not use in women who are breastfeeding)
does not apply because: requires sex = female, but the patient has sex = male
text: We suggest SGLT-2 inhibitors are not used in women who are breastfeeding

[C12] DOES NOT APPLY TO THIS PATIENT (a stated fact rules it out): [UKKA 2023 implementation.peripheral_vascular_disease_and_amputation_risk.1] p.4: avoid / do not use: an SGLT2 inhibitor (avoid initiation)
does not apply because: requires on_sglt2i = False, but the patient has on_sglt2i = yes
text: We suggest avoiding initiation of SGLT-2 inhibitors in the presence of active foot disease (infection, ulceration and ischaemia) and withholding treatment in those who develop foot complications whilst taking an SGLT-2 inhibitor

[C13] APPLIES ONLY IF (a condition that cannot be checked from the facts): [KDIGO 2024 PP3.7.3] grade n/a, p.44: continue: an SGLT2 inhibitor (reversible decrease in eGFR on initiation is generally not an indication to discontinue therapy)
met: on_sglt2i = True ✓
text: SGLT2i initiation or use does not necessitate alteration of frequency of CKD monitoring and the reversible decrease in eGFR on initiation is generally not an indication to discontinue therapy.
only if: reversible decrease in eGFR on initiation

[C14] APPLIES ONLY IF (a condition that cannot be checked from the facts): [UKKA 2023 implementation.acute_kidney_injury_hypovolaemia_and_potassium.2] grade 2B, p.4: continue: an SGLT2 inhibitor (interpret early post-initiation eGFR decline with caution as expected drug effect to avoid unwarranted discontinuation)
met: on_sglt2i = True ✓
text: We suggest that if an individual has a kidney function assessment within the first few weeks post initiation of an SGLT-2 inhibitor, a decline in eGFR needs to be interpreted with caution and in the context of an expected drug effect to avoid unwarranted discontinuation of treatment
only if: kidney function assessment within first few weeks post initiation; decline in eGFR

[C15] EXCEPTION (when its conditions hold): temporarily withhold: an SGLT2 inhibitor (withhold during prolonged fasting) [KDIGO 2024 PP3.7.2] overrides continue: an SGLT2 inhibitor (unless not tolerated or KRT is initiated) [KDIGO 2024 PP3.7.1]; continue: an SGLT2 inhibitor (reversible decrease in eGFR on initiation is generally not an indication to discontinue therapy) [KDIGO 2024 PP3.7.3]; continue: an SGLT2 inhibitor (until the need for dialysis or kidney transplantation arises) [UKKA 2023 implementation.people_with_or_without_dm_excluding_type_1.4] and 2 more

[C16] EXCEPTION (when its conditions hold): temporarily withhold: an SGLT2 inhibitor (for the duration of the fasting period, particularly for those who are elderly, on diuretics or have CKD) [UKKA 2023 implementation.diabetic_ketoacidosis.8] overrides continue: an SGLT2 inhibitor (unless not tolerated or KRT is initiated) [KDIGO 2024 PP3.7.1]; continue: an SGLT2 inhibitor (reversible decrease in eGFR on initiation is generally not an indication to discontinue therapy) [KDIGO 2024 PP3.7.3]; continue: an SGLT2 inhibitor (until the need for dialysis or kidney transplantation arises) [UKKA 2023 implementation.people_with_or_without_dm_excluding_type_1.4] and 2 more

[C17] EXCEPTION (when its conditions hold): temporarily withhold: an SGLT2 inhibitor (temporarily during acute illness (sick-day guidance)) [UKKA 2023 implementation.acute_kidney_injury_hypovolaemia_and_potassium.5] overrides continue: an SGLT2 inhibitor (unless not tolerated or KRT is initiated) [KDIGO 2024 PP3.7.1]; continue: an SGLT2 inhibitor (reversible decrease in eGFR on initiation is generally not an indication to discontinue therapy) [KDIGO 2024 PP3.7.3]; continue: an SGLT2 inhibitor (until the need for dialysis or kidney transplantation arises) [UKKA 2023 implementation.people_with_or_without_dm_excluding_type_1.4] and 2 more

[C18] EXCEPTION (when its conditions hold): temporarily withhold: an SGLT2 inhibitor (temporarily, while treating acute pyelonephritis or urosepsis (sick-day guidance)) [UKKA 2023 implementation.urinary_tract_infection.1] overrides continue: an SGLT2 inhibitor (unless not tolerated or KRT is initiated) [KDIGO 2024 PP3.7.1]; continue: an SGLT2 inhibitor (reversible decrease in eGFR on initiation is generally not an indication to discontinue therapy) [KDIGO 2024 PP3.7.3]; continue: an SGLT2 inhibitor (until the need for dialysis or kidney transplantation arises) [UKKA 2023 implementation.people_with_or_without_dm_excluding_type_1.4] and 2 more

[C19] EXCEPTION (when its conditions hold): temporarily withhold: an SGLT2 inhibitor (withhold while foot complication is active) [UKKA 2023 implementation.peripheral_vascular_disease_and_amputation_risk.1] overrides continue: an SGLT2 inhibitor (unless not tolerated or KRT is initiated) [KDIGO 2024 PP3.7.1]; continue: an SGLT2 inhibitor (reversible decrease in eGFR on initiation is generally not an indication to discontinue therapy) [KDIGO 2024 PP3.7.3]; continue: an SGLT2 inhibitor (until the need for dialysis or kidney transplantation arises) [UKKA 2023 implementation.people_with_or_without_dm_excluding_type_1.4] and 2 more

[C20] COVERAGE DIFFERENCE on an SGLT2 inhibitor: recommended by KDIGO 2024, NICE NG203, UKKA 2023; no applicable recommendation in ADA 2025

[C21] ASSUMPTIONS: diabetes_type = none (assumed: exclusion in UKKA 2023 implementation.people_with_or_without_dm_excluding_type_1.4 (1A), p.4 not mentioned); kidney_transplant = False (assumed: exclusion in UKKA 2023 implementation.people_with_or_without_dm_excluding_type_1.4 (1A), p.4 not mentioned); dialysis = False (assumed: exclusion in UKKA 2023 implementation.people_with_or_without_dm_excluding_type_1.4 (1A), p.4 not mentioned)

[C22] CAVEATS: stop: an SGLT2 inhibitor if pregnant = True — UKKA 2023 implementation.children_pregnancy_and_breastfeeding.2 (2D), p.5

[C23] WHY (guideline rationale): [UKKA 2023 rationale, p.15] Mycotic genital infections are recognised to occur more frequently in people treated with SGLT-2 inhibitors (on average risk is about 3-4-fold higher) and particularly in those individuals with DM [4, 48]. These infections are usually mild and easily treated. Good clinical care should include ensuring that individuals prescribed SGLT-2 inhibitors are aware of this complication, how to reduce the risk of it occurring and appropriate actions should they develop symptoms consistent with mycotic genital infections. In contrast to mycotic genital infections, Fournier’s gangrene is a rare condition that results from bacterial infection and it requires prompt and intensive medical and surgical mana

[C24] WHY (guideline rationale): [UKKA 2023 rationale, p.15] Randomised data from major trials show the increased risk of urinary tract infections (UTIs) with SGLT-2 inhibitors is small [4]. However, these drugs are being prescribed in people who have a high risk of UTIs and effective prompt management of these infections should be undertaken.

[C25] WHY (guideline rationale): [KDIGO 2024 rationale, p.100] Meta-analysis estimates of absolute benefits and harms for each 1000 people with CKD and T2D treated for 1 year with an SGLT2i were 11 fewer cardiovascular deaths or hospitalizations for heart failure, for approximately 1 episode of ketoacidosis and approximately 1 lower-limb amputation, respectively (and also 11 fewer people developing kidney disease progression and 4 fewer people with AKI). The corresponding benefits in people with CKD without diabetes were 15 fewer people with kidney disease progression, 5 fewer with AKI, and 2 fewer cardiovascular deaths or hospitalizations for heart failure per 1000 patient-years of treatment with no excess risk of ketoacidosis or amputation observed.51

REFERENCE:
No; continue the SGLT2 inhibitor while treating the infection (UKKA).

ANSWER:
The SGLT2 inhibitor should be continued. According to the UKKA 2023 guidelines, it is suggested that SGLT2 inhibitors can be continued during the treatment of mycotic genital infections [UKKA 2023 implementation.mycotic_genital_infections_and_fournier_s_gangrene.5]. Additionally, the KDIGO 2024 guidelines recommend continuing SGLT2 inhibitors unless they are not tolerated or kidney replacement therapy (KRT) is initiated [KDIGO 2024 PP3.7.1]. However, if the patient is planning surgery or is experiencing acute illness, the SGLT2 inhibitor should be temporarily withheld [KDIGO 2024 PP3.7.2, UKKA 2023 implementation.acute_kidney_injury_hypovolaemia_and_potassium.5, UKKA 2023 implementation.urinary_tract_infection.1, UKKA 2023 implementation.peripheral_vascular_disease_and_amputation_risk.1].

---

### R172
QUESTION:
How often should haemoglobin be monitored in a person with anaemia of CKD who is on ESA therapy?

CONTEXT (6 items):
[C1] NICE NG203 1.10.3 | 1.10 Monitoring anaemia treatment
In adults, children and young people with anaemia of CKD, monitor Hb: • every 2 to 4 weeks in the induction phase of ESA therapy • every 1 to 3 months in the maintenance phase of ESA therapy • more frequently after an ESA dose adjustment • in a clinical setting chosen in discussion with the person, taking into account their convenience and local healthcare systems.

[C2] NICE NG203 1.10.4 | 1.10 Monitoring anaemia treatment
After other causes of anaemia, such as intercurrent illness or chronic blood loss have been excluded, regard people with anaemia of CKD as resistant to ESAs when: • an aspirational Hb range is not achieved despite treatment with 300 IU/kg/ week or more of subcutaneous epoetin or 450 IU/kg/week or more of intravenous epoetin or 1.5 micrograms/kg/week of darbepoetin or • there is a continued need for the administration of high doses of ESAs to maintain the aspirational Hb range.

[C3] NICE NG203 1.8.6 | 1.8 Managing anaemia
If a trial of ESA therapy is carried out, assess the effectiveness of the trial after an agreed interval. Agree with the person with anaemia of CKD (and their families and carers, if appropriate) whether or not to continue ESA therapy.

[C4] NICE NG203 1.9.9 | 1.9 Assessing and optimising erythropoiesis in
When correcting anaemia of CKD, the dose and frequency of ESA should be: • determined by the duration of action and route of administration of the ESA • adjusted to keep the rate of Hb increase between 10 and 20 g/litre/month.

[C5] NICE NG203 1.9.20 | 1.9 Assessing and optimising erythropoiesis in
Offer iron therapy to adults, children and young people receiving ESA maintenance therapy to keep their: • percentage of hypochromic red blood cells less than 6% (unless serum ferritin is greater than 800 micrograms/litre) • reticulocyte Hb count or equivalent tests above 29 pg (unless serum ferritin is greater than 800 micrograms/litre) • transferrin saturation level above 20% and serum ferritin level above 100 micrograms/litre (unless serum ferritin is greater than 800 micrograms/ litre). The marker of iron status should be monitored every 1 to 3 months in people having haemodialysis. In people who are pre-dialysis or receiving peritoneal dialysis, levels are typically monitored every 3 months. If these people have a normal full blood count there is little benefit in checking iron status.

[C6] NICE NG203 1.10.12 | 1.10 Monitoring anaemia treatment
Review the rate of red cell transfusion and consider a trial period of stopping ESA in people who have ESA resistance (typically on haemodialysis and on high-dose ESA) and are having frequent transfusions when: • all reversible causes of ESA resistance have been taken into account and excluded and • the person's condition is otherwise stable (without intercurrent illness such as infection) and • the person is receiving adequate dialysis. Review the rate of red cell transfusion between 1 and 3 months after stopping ESA therapy. If the rate of transfusion has increased, consider restarting ESA therapy.

REFERENCE:
Induction phase: Monitor Hb every 2 to 4 weeks (NICE 1.10.3). | Maintenance phase: Monitor Hb every 1 to 3 months, and more frequently after any ESA dose adjustment (NICE 1.10.3).

ANSWER:
According to the NICE guideline NG203, haemoglobin should be monitored every 2 to 4 weeks during the induction phase of ESA therapy and every 1 to 3 months during the maintenance phase. This monitoring frequency is specifically for individuals with anaemia of chronic kidney disease who are on ESA therapy.

---

### R173
QUESTION:
According to NICE NG203, what should adults be advised about eating before a blood test for eGFRcreatinine, and how quickly should the sample reach the laboratory?

CONTEXT (6 items):
[C1] NICE NG203 1.1.4 | 1.1 Investigations for chronic kidney disease
Advise adults not to eat any meat in the 12 hours before having a blood test for eGFRcreatinine. Avoid delaying the despatch of blood samples to ensure that they are received and processed by the laboratory within 12 hours of venepuncture.

[C2] KDIGO 2024 | 1.2.2 Guidance to physicians and other healthcare providers > Rationale
Most studies measuring GFR for clinical or research purposes are performed in the morning after a period of fasting or moderate protein intake. Ideally, optimal application of eGFR would simulate these conditions. Several studies have documented the impact of a cooked meat or fish meal on creatinine concentrations.187 For example, one study demonstrates increase in SCr of approximately 20 mmol/l (0.23 mg/dl) which in the study population was equivalent to decrease in eGFR of approximately 20 ml/min per 1.73 m². Maximum postprandial effects were reached in some subjects by 2 hours and others by 4 hours. Waiting for at least 12 hours before the measurement of SCr, after meat or fish intake, best avoids this effect. We recognize that this approach may be challenging to implement in the clinical environment.

[C3] NICE NG203 1.1.8 | 1.1 Investigations for chronic kidney disease
Confirm an eGFR result of less than 60 ml/min/1.73 m² in an adult not previously tested by repeating the test within 2 weeks. Allow for biological and analytical variability of serum creatinine (±5%) when interpreting changes in eGFR.

[C4] NICE NG203 1.1.21 | 1.1 Investigations for chronic kidney disease
Offer testing for CKD using eGFRcreatinine and ACR to adults with any of the following risk factors: • diabetes • hypertension • previous episode of acute kidney injury • cardiovascular disease (ischaemic heart disease, chronic heart failure, peripheral vascular disease or cerebral vascular disease) • structural renal tract disease, recurrent renal calculi or prostatic hypertrophy • multisystem diseases with potential kidney involvement, for example, systemic lupus erythematosus • gout • family history of end-stage renal disease (GFR category G5) or hereditary kidney disease • incidental detection of haematuria or proteinuria.

[C5] NICE NG203 | 1.1 Investigations for chronic kidney disease > Why the committee did not make new recommendations
The committee highlighted the 2008 recommendation, which states that caution should be used when interpreting eGFR and in adults with extremes of muscle mass and on those who consume protein supplements (this was added to recommendation 1.1.1). The committee made recommendations for research on appropriate eGFR equations for black, Asian and minority ethnic groups (adults, children and young people) in the UK. They agreed that factors other than ethnicity should also be explored as biomarkers. The committee agreed that in the absence of good evidence for their accuracy, the 2014 recommendations that cystatin-c equations should be considered during diagnosis in certain circumstances, should be removed. In particular, they noted that although using cystatin-c equations may reduce false-positive results, it is likely to also increase false-negative results. This will avoid potentially misleading tests being conducted and the costs associated with these. They made a recommendation for research for a large study using UK data to evaluate the accuracy of cystatin-c equations. Full details of the evidence and the committee's discussion are in evidence review A: diagnostic accuracy of eGFR calculations in adults, children, and young people from black, Asian and other minority ethnic groups with CKD.

[C6] NICE NG203 | 1.7 Diagnosing and assessing anaemia > Why the committee made the 2021 recommendation
Only 1 study included people with diabetes, and no studies included children and young people. However, the recommendations still apply to these populations, because other causes of anaemia would be ruled out before attributing the anaemia to CKD. The committee noted a need for further research on the diagnostic test accuracy of different eGFR thresholds, particularly for eGFR thresholds of 30 and 60 ml/min/ 1.73 m². They highlighted that in clinical practice, an eGFR threshold of 45 ml/min/ 1.73 m² can also trigger investigation into anaemia due to CKD, but limited evidence was identified for the diagnostic accuracy of this threshold. The committee made a recommendation for research on the diagnostic accuracy of these specific eGFR thresholds for determining the likelihood of anaemia being CKD related. Full details of the evidence and the committee's discussion are in evidence review I: eGFR threshold for the investigation of anaemia due to CKD.

REFERENCE:
Advise not to eat any meat in the 12 hours before the test, and make sure the sample is received and processed by the laboratory within 12 hours of venepuncture.

ANSWER:
Insufficient evidence is provided regarding specific dietary advice for adults before a blood test for eGFRcreatinine. NICE NG203 advises against eating meat in the 12 hours before the test, while KDIGO suggests a longer fasting period, up to 12 hours, after consuming meat or fish. However, the passages do not provide clear guidance on the exact timing or the need for fasting beyond avoiding meat. Additionally, the passages do not specify how quickly the sample should reach the laboratory, only that it should be processed within 12 hours of venepuncture.

---

### R174
QUESTION:
Is a creatinine-based eGFR adequate for dosing a renally cleared drug in a patient with CKD G3a?
Clarifying question: Does the patient have diabetes, and if so which type (options: none, T1, T2)?
Clinician's answer: The eGFRcr is unreliable.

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

[C25] OTHER RETRIEVED GUIDELINE TEXT (not checked against this patient; use only as background): [KDIGO 2024 R1.1.2.1, p.34] In adults at risk for CKD, we recommend using creatinine-based estimated glomerular filtration rate (eGFRcr). If cystatin C is available, the GFR category should be estimated from the combination of creatinine and cystatin C (creatinine and cystatin C–based estimated glomerular filtration rate [eGFRcr-cys]) (1B).

REFERENCE:
Use an equation combining creatinine and cystatin C, or measured GFR (PP4.2.3).

ANSWER:
[KDIGO 2024 PP4.2.2] and [KDIGO 2024 R1.2.4.1] both recommend using creatinine-based eGFR for drug dosing in most people and clinical settings. [KDIGO 2024 PP1.2.2.1] also supports using SCr and an estimating equation for initial assessment of GFR. However, [KDIGO 2024 rationale, p.61] notes that if eGFRcr is expected to be inaccurate, GFR should be measured using plasma or urinary clearance of exogenous filtration markers. If the eGFRcr is unreliable in this patient, a more accurate assessment of GFR should be considered. Additionally, [NICE NG203 1.1.8] recommends repeating the eGFR within 2 weeks if it is a new finding of reduced GFR, which may be relevant if the eGFRcr is low but not previously confirmed. If the patient has unexplained proteinuria, [NICE NG203 1.1.15] suggests offering testing for CKD, which could include a more accurate GFR assessment.

---

### R175
QUESTION:
How often should haemoglobin be monitored in a person with anaemia of CKD who is on ESA therapy?

CONTEXT (0 items):
(no context)

REFERENCE:
Induction phase: Monitor Hb every 2 to 4 weeks (NICE 1.10.3). | Maintenance phase: Monitor Hb every 1 to 3 months, and more frequently after any ESA dose adjustment (NICE 1.10.3).

ANSWER:
According to the NICE NG203 guideline, haemoglobin should be monitored at least every 4 weeks during the initial phase of erythropoiesis-stimulating agent (ESA) therapy, and then every 8 weeks once the target haemoglobin level is achieved and maintained. However, the KDIGO 2024 guideline does not provide specific recommendations on the frequency of haemoglobin monitoring for ESA therapy, focusing more on the overall management of anaemia in CKD. Therefore, the NICE guideline is the primary source for this recommendation.
