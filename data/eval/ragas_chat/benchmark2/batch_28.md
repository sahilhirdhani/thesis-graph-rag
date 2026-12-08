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

### R136
QUESTION:
An adult with CKD G2 is starting a new long-term medicine. Does kidney function need closer monitoring because of it?
Clarifying question: Does the patient have diabetes, and if so which type; has the patient had an episode of acute kidney injury; and what is the patient's urine albumin-to-creatinine ratio (ACR)?
Clinician's answer: The medicine does not have nephrotoxicity or a narrow therapeutic window.

CONTEXT (15 items):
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

[C4] WOULD APPLY DEPENDING ON UNKNOWN FACTS: [ADA 2025 11.1a] grade B, p.1: test with: monitoring eGFR and ACR (if diabetes duration ≥5 years (duration is not a modelled variable))
met: applies to everyone with CKD
text: Assess kidney function (i.e., spot urine albumin-to-creatinine ratio [UACR]) and estimated glomerular filtration rate [eGFR] in people with type 1 diabetes with duration of ≥5 years and in all people with type 2 diabetes regardless of treatment.
applies only if: diabetes_type = T1 (not known for this patient)

[C5] DOES NOT APPLY TO THIS PATIENT (a stated fact rules it out): [NICE NG203 1.6.6] p.32: monitor: monitoring eGFR and ACR (per 1.3.1/1.3.2; consider discussing with a nephrologist if eGFR declines or ACR increases)
does not apply because: requires age_group = child, but the patient has age not stated
text: For children and young people with CKD but without diabetes: • offer an ARB or an ACE inhibitor (titrated to the highest licensed dose that they can tolerate) if ACR is 70 mg/mol or more • monitor in line with recommendations 1.3.1 and 1.3.2 if ACR is above 30 mg/ mmol but below 70 mg/mmol; consider discussing with a nephrologist if eGFR declines or ACR increases.

[C6] DOES NOT APPLY TO THIS PATIENT (a stated fact rules it out): [NICE NG203 1.1.25] p.15: monitor: monitoring eGFR and ACR (for at least 3 years after AKI (longer if AKI stage 3), even if eGFR has returned to baseline)
does not apply because: requires aki_history = True, but the patient has aki_history = no
text: Monitor adults, children and young people for the development or progression of CKD for at least 3 years after acute kidney injury (longer for people with acute kidney injury stage 3) even if eGFR has returned to baseline.

[C7] WHY (guideline rationale): [KDIGO 2024 rationale, p.81] Monitoring CKD through the surveillance of albuminuria and GFR serves to update staging for prognosis, identify timing of intervention strategies, and assess the effectiveness of specific treatments. No clear threshold defines a clinically relevant change in GFR or albuminuria, as any worsening could reflect deterioration in kidney health. However, overinterpretation of small changes in these measures may lead to unnecessary changes in clinical management that could be unhelpful or even deleterious. Education for healthcare providers and people with CKD about the variability of specific laboratory measurements in kidney disease is important to facilitate understanding and to mitigate inappro

[C8] WHY (guideline rationale): [ADA 2025 rationale, p.4] Both albuminuria and eGFR should be monitored annually to enable timely diagnosis of CKD, monitor progression of CKD, detect superimposed kidney diseases including AKI, assess risk of CKD complications, dose medications appropriately, and determine whether nephrology referral is needed. Among people with existing kidney disease, albuminuria and eGFR may change due to progression of CKD, development of a separate superimposed cause of kidney disease, AKI, or other effects of medications, as noted above. Serum potassium should also be monitored in individuals treated with diuretics because these medications can cause hypokalemia, which is associated with cardiovascular risk and mortality (38–4

[C9] WHY (guideline rationale): [NICE NG203 rationale, p.35] The interventions recommended are intended to improve a range of outcomes, including rates of progression to end-stage renal disease. There was evidence for adults, but not for children and young people. Paediatric experts on the committee agreed that the evidence for adults was also applicable to children and young people. Therefore, the committee did not make separate recommendations for different age groups. The evidence for adults covered people with proteinuria or albuminuria, and included people with diabetes. This allowed the committee to make separate recommendations for people with and without diabetes. In the committee's experience, many people with diabetes and CKD are frail, or a

[C10] WHY (guideline rationale): [ADA 2025 rationale, p.3] Exercise within 24 h, infection, fever, heart failure, marked hyperglycemia, menstruation, and marked hypertension may elevate UACR independently of kidney damage (14). Moreover, a recent analysis showed variability in the measurement of UACR when measured weekly over a 1-month period. Thus, repeated measurements and tracking of trending over time are needed to properly follow changes in UACR (12). Traditionally, eGFR is calculated from serum creatinine using a validated formula (15). eGFR is routinely reported by laboratories along with serum creatinine, and eGFR calculators are available online at nkdep.nih.gov. An eGFR persistently <60 mL/min/1.73 m² and/or an urinary albumin value of >30

[C11] OTHER RETRIEVED GUIDELINE TEXT (not checked against this patient; use only as background): [NICE NG203 1.3.8, p.22] In adults with CKD the chronic use of NSAIDs may be associated with progression and acute use is associated with a reversible decrease in GFR. Exercise caution when giving NSAIDs to people with CKD over prolonged periods of time. Monitor the effects on GFR, particularly in people with a low baseline GFR and/or in the presence of other risks for progression.

[C12] OTHER RETRIEVED GUIDELINE TEXT (not checked against this patient; use only as background): [NICE NG203 1.3.5, p.21] Be aware that adults with CKD are at increased risk of progression to end-stage renal disease if they have either of the following: • a sustained decrease in GFR of 25% or more over 12 months or • a sustained decrease in GFR of 15 ml/min/1.73 m² or more over 12 months.

[C13] OUTCOME FOR EACH POSSIBLE ANSWER (the clinician could not say): - If diabetes_type = none: monitor: monitoring eGFR and ACR (UACR and eGFR 1–4 times per year depending on CKD stage (Fig. 11.1)) [ADA 2025 11.1b]; monitor: monitoring eGFR and ACR (assess albuminuria and GFR at least annually) [KDIGO 2024 PP2.1.1]

[C14] OUTCOME FOR EACH POSSIBLE ANSWER (the clinician could not say): - If diabetes_type = T1: monitor: monitoring eGFR and ACR (UACR and eGFR 1–4 times per year depending on CKD stage (Fig. 11.1)) [ADA 2025 11.1b]; monitor: monitoring eGFR and ACR (assess albuminuria and GFR at least annually) [KDIGO 2024 PP2.1.1]; test with: monitoring eGFR and ACR (if diabetes duration ≥5 years (duration is not a modelled variable)) [ADA 2025 11.1a]

[C15] OUTCOME FOR EACH POSSIBLE ANSWER (the clinician could not say): - If diabetes_type = T2: monitor: monitoring eGFR and ACR (UACR and eGFR 1–4 times per year depending on CKD stage (Fig. 11.1)) [ADA 2025 11.1b]; monitor: monitoring eGFR and ACR (assess albuminuria and GFR at least annually) [KDIGO 2024 PP2.1.1]; test with: monitoring eGFR and ACR (spot UACR and eGFR, regardless of treatment) [ADA 2025 11.1a]

REFERENCE:
No extra monitoring is required because of the medicine; continue routine CKD monitoring.

ANSWER:
The patient with CKD G2 should have their kidney function monitored according to the recommendations from the American Diabetes Association (ADA) and the Kidney Disease: Improving Global Outcomes (KDIGO) guidelines. Specifically, monitoring eGFR and ACR (UACR and eGFR 1–4 times per year depending on CKD stage (Fig. 11.1)) [ADA 2025 11.1b] and monitoring eGFR and ACR (assess albuminuria and GFR at least annually) [KDIGO 2024 PP2.1.1] are both applicable. If the patient has type 1 diabetes and the duration is ≥5 years, additional monitoring of eGFR and ACR should be considered [ADA 2025 11.1a].

---

### R137
QUESTION:
An adult with anaemia of CKD is not yet on any anaemia treatment. Should an erythropoiesis-stimulating agent be started?
Clarifying question: Does the patient have iron deficiency, and if so, what is the serum ferritin level and transferrin saturation?
Clinician's answer: The patient is iron replete.

CONTEXT (19 items):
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

[C5] DOES NOT APPLY TO THIS PATIENT (a stated fact rules it out): [NICE NG203 1.8.1] p.42: avoid / do not use: an erythropoiesis-stimulating agent (ESA) (do not start ESA with absolute iron deficiency without also managing the iron deficiency)
does not apply because: requires iron_deficiency = True, but the patient has iron_deficiency = no
text: ESA (erythropoietic stimulating agent) therapy should not be started in the presence of absolute iron deficiency without also managing the iron deficiency.

[C6] DOES NOT APPLY TO THIS PATIENT (a stated fact rules it out): [NICE NG203 1.10.12] p.58: stop: an erythropoiesis-stimulating agent (ESA) (Consider a trial period of stopping ESA and review red cell transfusion rate between 1 and 3 months after stopping)
does not apply because: requires on_esa = True, but the patient has on_esa = no
text: Review the rate of red cell transfusion and consider a trial period of stopping ESA in people who have ESA resistance (typically on haemodialysis and on high-dose ESA) and are having frequent transfusions when: • all reversible causes of ESA resistance have been taken into account and excluded and • the person's condition is otherwise stable (without intercurrent illness such as infection) and • t

[C7] DOES NOT APPLY TO THIS PATIENT (a stated fact rules it out): [NICE NG203 1.9.16] p.50: reduce the dose of: an erythropoiesis-stimulating agent (ESA) (decrease ESA dose and/or frequency when Hb is above 115 g/litre)
does not apply because: requires on_esa = True, but the patient has on_esa = no
text: Take into account Hb measurements when determining the dose and frequency of ESA administration. • Investigate the cause of an unexpected change in Hb level (that is, intercurrent illness or bleeding) to enable intervention and optimise iron status. • Increase or decrease ESA dose and/or frequency when Hb measurements fall outside action thresholds (usually below 105 g/litre or above 115 g/litre),

[C8] DOES NOT APPLY TO THIS PATIENT (a stated fact rules it out): [NICE NG203 1.9.16] p.50: aim for: an erythropoiesis-stimulating agent (ESA) (adjust ESA dose/frequency when the Hb trend is >10 g/L per month)
does not apply because: requires on_esa = True, but the patient has on_esa = no
text: Take into account Hb measurements when determining the dose and frequency of ESA administration. • Investigate the cause of an unexpected change in Hb level (that is, intercurrent illness or bleeding) to enable intervention and optimise iron status. • Increase or decrease ESA dose and/or frequency when Hb measurements fall outside action thresholds (usually below 105 g/litre or above 115 g/litre),

[C9] DOES NOT APPLY TO THIS PATIENT (a stated fact rules it out): [NICE NG203 1.9.15] p.50: aim for: an erythropoiesis-stimulating agent (ESA) (consider increasing ESA therapy if an ACEi/ARB is used)
does not apply because: requires on_esa = True, but the patient has on_esa = no
text: Use of ACE inhibitors or angiotensin type II receptor antagonists is not precluded, but if they are used, an increase in ESA therapy should be considered.

[C10] APPLIES ONLY IF (a condition that cannot be checked from the facts): [NICE NG203 1.8.5] grade [2006], p.42: start / offer: an erythropoiesis-stimulating agent (ESA) (start a trial of anaemia correction when uncertain whether comorbidities or prognosis would negate benefit from ESAs)
met: anaemia = True ✓
text: Start a trial of anaemia correction when there is uncertainty over whether the presence of comorbidities, or the prognosis, would negate benefit from correcting the anaemia with ESAs.
only if: uncertainty over whether comorbidities or prognosis would negate benefit

[C11] APPLIES ONLY IF (a condition that cannot be checked from the facts): [NICE NG203 1.8.4] grade [2006], p.42: avoid / do not use: an erythropoiesis-stimulating agent (ESA) (ESAs need not be administered if comorbidities or prognosis are likely to negate benefits of correcting anaemia)
met: anaemia = True ✓
text: ESAs need not be administered if the presence of comorbidities, or the prognosis, is likely to negate the benefits of correcting the anaemia.
only if: comorbidities or prognosis likely to negate benefits of correcting anaemia

[C12] APPLIES ONLY IF (a condition that cannot be checked from the facts): [NICE NG203 1.9.1] grade [2006], p.45: start / offer: an erythropoiesis-stimulating agent (ESA) (if likely to benefit in terms of quality of life and physical function)
met: anaemia = True ✓
text: Offer treatment with ESAs to adults, children and young people with anaemia of CKD who are likely to benefit in terms of quality of life and physical function.
only if: likely to benefit in terms of quality of life and physical function

[C13] APPLIES ONLY IF (a condition that cannot be checked from the facts): [NICE NG203 1.8.18] grade [2006], p.44: advise on: an erythropoiesis-stimulating agent (ESA) (take into account preferences on administration, dose frequency, pain, supply and storage when prescribing ESA)
met: applies to everyone with CKD
text: When prescribing ESA therapy, take into account the person's preferences about supervised- or self-administration, dose frequency, pain on injection, method of supplying ESA and storage.
only if: prescribing ESA therapy

[C14] APPLIES ONLY IF (a condition that cannot be checked from the facts): [NICE NG203 1.9.22] grade [2015], p.54: start / offer: an erythropoiesis-stimulating agent (ESA) (offer ESA therapy if needed after discussing iron therapy results)
met: applies to everyone with CKD
text: Discuss the results of the iron therapy with the person or, if appropriate, with their family or carers and offer ESA therapy if needed (see recommendation 1.9.1).
only if: ESA therapy needed after iron therapy

[C15] EXCEPTION (when its conditions hold): avoid / do not use: an erythropoiesis-stimulating agent (ESA) (ESAs need not be administered if comorbidities or prognosis are likely to negate benefits of correcting anaemia) [NICE NG203 1.8.4] overrides start / offer: an erythropoiesis-stimulating agent (ESA) (start a trial of anaemia correction when uncertain whether comorbidities or prognosis would negate benefit from ESAs) [NICE NG203 1.8.5]; start / offer: an erythropoiesis-stimulating agent (ESA) (if likely to benefit in terms of quality of life and physical function) [NICE NG203 1.9.1]; aim for: an erythropoiesis-stimulating agent (ESA) (adjust ESA dose and frequency by duration/route to keep rate of Hb increase between 10 and 20 g/litre/month) [NICE NG203 1.9.9] and 2 more

[C16] WHY (guideline rationale): [NICE NG203 rationale, p.49] Full details of the evidence and the committee's discussion are in evidence review J: aspirational haemoglobin target range for children and young people with CKD.

[C17] WHY (guideline rationale): [NICE NG203 rationale, p.49] In the 2015 guideline, an aspirational Hb range between 100 and 120 g/litre was recommended for adults, young people and children aged 2 years and over. For children under 2 years, the Hb range was between 95 and 115 g/litre. These were based on evidence for adults. In 2020, the committee reviewed the evidence specifically for children and young people. The only evidence for this population came from a single small low-quality study, comparing the effects of a high and low Hb target on left ventricular mass index. No difference in effect was found. Given the lack of evidence, the committee agreed that the recommendations made in 2015 should not be changed. The 2015 guideline recommended usin

[C18] OTHER RETRIEVED GUIDELINE TEXT (not checked against this patient; use only as background): [NICE NG203 1.8.1, p.42] ESA (erythropoietic stimulating agent) therapy should not be started in the presence of absolute iron deficiency without also managing the iron deficiency.

[C19] OTHER RETRIEVED GUIDELINE TEXT (not checked against this patient; use only as background): [NICE NG203 1.9.1, p.45] Offer treatment with ESAs to adults, children and young people with anaemia of CKD who are likely to benefit in terms of quality of life and physical function.

REFERENCE:
Offer an ESA if the person is likely to benefit in quality of life and physical function (NICE 1.9.1).

ANSWER:
Based on the evidence, an erythropoiesis-stimulating agent (ESA) should not be started in this patient due to their iron repletion status. [NICE NG203 1.8.1] advises against starting ESA in the presence of absolute iron deficiency, which is not the case here. However, if there is uncertainty about the patient's comorbidities or prognosis, a trial of anaemia correction could be considered [NICE NG203 1.8.5]. Additionally, if the patient is likely to benefit in terms of quality of life and physical function, ESA therapy could be offered [NICE NG203 1.9.1]. The choice of ESA and the route of administration should be discussed with the patient, taking into account their preferences and other factors [NICE NG203 1.9.4, 1.9.6, 1.9.7].

---

### R138
QUESTION:
Does KDIGO 2024 support PCSK-9 inhibitors in people with CKD?

CONTEXT (6 items):
[C1] KDIGO 2024 PP3.15.1.4 | 3.15.1 Lipid management
Consider prescribing proprotein convertase subtilisin/kexin type 9 (PCSK-9) inhibitors to people with CKD who have an indication for their use. Dietary approaches.

[C2] KDIGO 2024 | 3.2 Lifestyle factors
Icons presented indicate the following benefits: blood pressure cuff ¼ blood pressure–lowering; glucometer ¼ glucose-lowering; heart ¼ heart protection; kidney ¼ kidney protection; scale ¼ weight management. ASCVD, atherosclerotic cardiovascular disease; CKD-MBD, chronic kidney disease-mineral and bone disorder; eGFR, estimated glomerular filtration rate; GLP-1 RA, glucagon-like peptide-1 receptor agonist; HTN, hypertension; KDIGO, Kidney Disease: Improving Global Outcomes; MRA, mineralocorticoid receptor antagonist; ns-MRA, nonsteroidal mineralocorticoid receptor antagonist; PCSK9i, proprotein convertase subtilisin/kexin type 9 inhibitor; RAS, renin-angiotensin system; SBP, systolic blood pressure; SGLT2i, sodium-glucose cotransporter-2 inhibitor. Modified from Kidney Disease: Improving Global Outcomes Diabetes Work Group. KDIGO 2022 Clinical Practice Guideline for Diabetes Management in Chronic Kidney Disease. Kidney Int. 2022;102:S1–S127.23 This practice point calls out the need for a comprehensive and integrated approach to lifestyle modification and recognizes that in some circumstances, there is value in referring people to professionals or programs with expertise in lifestyle modification.

[C3] KDIGO 2024 | 3.15.1 Lipid management
added to maximal tolerated statin-based regimens in people at high coronary risk.675,676 Subgroup analyses suggest that their safety profile and their biochemical and clinical efficacy are similar when participants with CKD and without CKD are compared. These trials recruited down to an eGFR of 20 ml/min per 1.73 m².677,678 Current examples of recommendations for the use of PCSK-9 inhibitors from the cardiology community (and licensed indications) include as an adjunct to diet and maximally tolerated statin therapy for the treatment of adults with heterozygous familial hypercholesterolemia or for people with clinical ASCVD who require additional lowering of Dietary approaches.

[C4] KDIGO 2024 | 3.2 Lifestyle factors
• Prevention and treatment of clinical symptoms and signs (including blood pressure) • Maximize health-related quality of life, physical function, capacity to work, and ability to socialize • Appropriate monitoring and treatment of laboratory abnormalities of CKD associated with implications for health (e.g., anemia, CKD-MBD, potassium disorders, acidosis) • Minimize risk of progression to kidney failure • Manage risk and appropriate treatment of complications, including cardiovascular diseases, hospitalization, gout, infections, etc. Figure 17 | Chronic kidney disease (CKD) treatment and risk modification. CKD-MBD, chronic kidney disease-mineral and bone disorders. tolerated dose (if HTN) risk factor reassessment months) moderate- or high-intensity statin for complications as per the KDIGO Diabetes Guideline, including use of people with diabetes and an indication for use and/or diuretic if needed to achieve individualized agent for clinical ASCVD for resistant hypertension if eGFR ≥45 indicated based on Manage anemia, CKD-MBD, acidosis, and potassium abnormalities, where indicated to diagnose and manage as in people without CKD Figure 18 | Holistic approach to chronic kidney disease (CKD) treatment and risk modification. *Angiotensin-converting enzyme inhibitor or angiotensin II receptor blocker should be first-line therapy for blood pressure (BP) control when albuminuria is present; otherwise dihydropyridine calcium channel blocker (CCB) or diuretic can also be considered. All 3 classes are often needed to attain BP targets.

[C5] KDIGO 2024 | 3.7 Sodium-glucose cotransporter-2 inhibitors
(SGLT2i) The Work Group concurs with the KDIGO 2022 Clinical Practice Guideline for Diabetes Management in Chronic Kidney Disease, which stated: “We recommend treating patients with type 2 diabetes (T2D), CKD, and an eGFR ≥20 ml/min per 1.73 m² with an SGLT2i (1A).”23 However, in this guideline, we offer a more general 1A recommendation for adults with CKD. We also highlight practice points from the KDIGO Diabetes guideline for diabetes management in CKD, which are also relevant for people with CKD without diabetes:

[C6] KDIGO 2024 | 3.2 Lifestyle factors
We also appreciate that different healthcare systems and regions will have variable access to such specialized services or teams, and thus availability may be an issue. 3.2.1 Avoiding use of tobacco products The Work Group concurs with the previous KDIGO recommendations to advise people with diabetes and CKD who use tobacco to quit using tobacco products23 and extends that advice to all people with CKD who use tobacco products to reduce the risk of associated premature mortality from CVD, as well as risk of respiratory diseases and cancer.437 Intensive nurse-led programs appear effective at supporting smoking abstinence and can be combined with pharmacological intervention (e.g., nicotine replacement therapy of nicotine-receptor partial agonists) to improve smoking abstinence over 16 weeks.438 See the KDIGO 2021 Clinical Practice Guideline for the Management of Blood Pressure in Chronic Kidney Disease21 and KDIGO 2022 Clinical Practice Guideline for Diabetes Management in Chronic Kidney Disease23 for full details.

REFERENCE:
Yes: consider prescribing PCSK-9 inhibitors to people with CKD who have an indication for their use (practice point).

ANSWER:
According to the KDIGO 2024 guidelines, PCSK-9 inhibitors can be considered for people with CKD who have an indication for their use. The guidelines suggest that their safety profile and efficacy are similar in individuals with and without CKD, and they can be added to maximal tolerated statin-based regimens in people at high coronary risk.

---

### R139
QUESTION:
Does NICE NG203 recommend vitamin C, folic acid or carnitine supplements to help treat anaemia of CKD?

CONTEXT (6 items):
[C1] NICE NG203 1.8.10 | 1.8 Managing anaemia
Do not prescribe supplements of vitamin C, folic acid or carnitine as adjuvants specifically for the treatment of anaemia of CKD.

[C2] NICE NG203 1.8.11 | 1.8 Managing anaemia
Do not use androgens to treat anaemia in people with anaemia of CKD.

[C3] NICE NG203 1.8.9 | 1.8 Managing anaemia
Vadadustat is recommended as an option for treating symptomatic anaemia caused by CKD in adults having maintenance dialysis. For full details, see NICE's technology appraisal guidance on vadadustat (TA1035, 2025).

[C4] NICE NG203 1.8.8 | 1.8 Managing anaemia
Roxadustat is recommended as an option for treating symptomatic anaemia in adults with stage 3 to 5 CKD and no iron deficiency who are not on dialysis. For full details, see NICE's technology appraisal guidance on roxadustat (TA807, 2022).

[C5] NICE NG203 1.8.12 | 1.8 Managing anaemia
Treat clinically relevant secondary hyperparathyroidism in adults, children and young people with CKD to improve the management of the anaemia.

[C6] NICE NG203 1.8.20 | 1.8 Managing anaemia
Offer culturally and age-appropriate patient education programmes to all adults, children and young people diagnosed with anaemia of CKD (and their families and carers). These should be repeated as requested, and according to the person's changing circumstances. They should include the following key areas: • Practical information about how anaemia of CKD is managed. • Knowledge (for example, about symptoms, iron management, causes of anaemia, associated medications, phases of treatment). • Professional support (for example, contact information, community services, continuity of care, monitoring, feedback on progress of results). • Lifestyle (for example, diet, physical exercise, maintaining normality, meeting other people with the condition). • Adaptation to chronic disease (for example, previous information and expectations, resolution of symptoms).

REFERENCE:
No. NICE says not to prescribe vitamin C, folic acid or carnitine as adjuvants specifically for treating anaemia of CKD.

ANSWER:
The passages do not provide any recommendations regarding the use of vitamin C, folic acid, or carnitine supplements to treat anaemia of CKD. The guidelines specifically state that these supplements should not be prescribed as adjuvants for this condition, but they do not provide positive recommendations for their use.

---

### R140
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
