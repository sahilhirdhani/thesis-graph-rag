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

### R026
QUESTION:
A patient with CKD G3a has just had a first episode of gout. How should the flare be treated, and should uric acid–lowering therapy be started?

CONTEXT (4 items):
[C1] WOULD APPLY DEPENDING ON UNKNOWN FACTS: [UKKA 2023 implementation.hypoglycaemia.4] grade 1C, p.4: do not change: metformin (no dose adjustment of metformin, pioglitazone, DPP-4i or GLP-1 RA)
met: applies to everyone with CKD
text: We recommend that when starting SGLT-2 inhibitors in people taking only metformin ± pioglitazone ± DPP-4i/gliptins or GLP-1 receptor agonist therapy, no dosage adjustment is necessary
applies only if: starting_sglt2i = True AND on_insulin = False AND on_sulfonylurea = False AND on_meglitinide = False (not known for this patient)

[C2] WHY (guideline rationale): [UKKA 2023 rationale, p.13] SGLT-2 inhibitors are effective drugs at reducing hyperglycaemia when they are used in people with preserved kidney function (e.g. eGFR >60 mL/min/1.73 m² ), however, their glycaemic effectiveness reduces as the eGFR declines [42, 43]. Where a treatment for DM carries a risk of hypoglycaemia (such as SUs and insulin use), the addition of an SGLT-2 inhibitor may potentiate that risk, particularly if baseline glycaemic control is reasonable at the time of initiation of treatment. There is no evidence that SGLT-2 inhibitors cause significant hypoglycaemia on their own or in addition with DM medicines that are not associated with hypoglycaemia [4, 44, 45].

[C3] OTHER RETRIEVED GUIDELINE TEXT (not checked against this patient; use only as background): [KDIGO 2024 PP3.14.1, p.46] Consider initiating uric acid–lowering therapy for people with CKD after their first episode of gout (particularly where there is no avoidable precipitant or serum uric acid concentration is >9 mg/dl [535 mmol/l]).

[C4] OTHER RETRIEVED GUIDELINE TEXT (not checked against this patient; use only as background): [KDIGO 2024 PP3.14.3, p.46] For symptomatic treatment of acute gout in CKD, low-dose colchicine or intra-articular/oral glucocorticoids are preferable to nonsteroidal anti-inflammatory drugs (NSAIDs). Dietary approaches.

REFERENCE:
Treat the flare with low-dose colchicine or glucocorticoids rather than NSAIDs. Urate-lowering therapy is less clearly indicated, so address the precipitant (PP3.14.1 emphasises the other situations).

ANSWER:
[KDIGO 2024 PP3.14.3, p.46] For the acute flare of gout, low-dose colchicine or intra-articular/oral glucocorticoids are preferable to nonsteroidal anti-inflammatory drugs (NSAIDs). [UKKA 2023 implementation.hypoglycaemia.4] Since the patient's condition does not involve starting an SGLT-2 inhibitor, this guideline does not apply. [KDIGO 2024 PP3.14.1, p.46] Considering the patient has CKD G3a and this is their first episode of gout, uric acid–lowering therapy should be considered, particularly if there is no avoidable precipitant or the serum uric acid concentration is >9 mg/dl [535 mmol/l].

---

### R027
QUESTION:
According to KDIGO 2024, can CKD be diagnosed from a single abnormal eGFR or ACR result?

CONTEXT (7 items):
[C1] APPLIES TO THIS CASE: [KDIGO 2024 PP2.1.1] grade n/a, p.40: monitor: monitoring eGFR and ACR (assess albuminuria and GFR at least annually)
met: age_group = adult ✓
text: Assess albuminuria in adults, or albuminuria/proteinuria in children, and GFR at least annually in people with CKD.

[C2] WOULD APPLY DEPENDING ON UNKNOWN FACTS: [KDIGO 2024 PP3.7.3] grade n/a, p.44: do not change: monitoring eGFR and ACR (SGLT2i initiation or use does not necessitate alteration of frequency of CKD monitoring)
met: applies to everyone with CKD
text: SGLT2i initiation or use does not necessitate alteration of frequency of CKD monitoring and the reversible decrease in eGFR on initiation is generally not an indication to discontinue therapy.
applies only if: starting_sglt2i = True (not known for this patient)

[C3] ASSUMPTIONS: age_group = adult (assumed: not stated; some guidance differs for children — say so if it applies)

[C4] WHY (guideline rationale): [KDIGO 2024 rationale, p.81] Monitoring CKD through the surveillance of albuminuria and GFR serves to update staging for prognosis, identify timing of intervention strategies, and assess the effectiveness of specific treatments. No clear threshold defines a clinically relevant change in GFR or albuminuria, as any worsening could reflect deterioration in kidney health. However, overinterpretation of small changes in these measures may lead to unnecessary changes in clinical management that could be unhelpful or even deleterious. Education for healthcare providers and people with CKD about the variability of specific laboratory measurements in kidney disease is important to facilitate understanding and to mitigate inappro

[C5] WHY (guideline rationale): [KDIGO 2024 rationale, p.99] (SGLT2i) The Work Group concurs with the KDIGO 2022 Clinical Practice Guideline for Diabetes Management in Chronic Kidney Disease, which stated: “We recommend treating patients with type 2 diabetes (T2D), CKD, and an eGFR ≥20 ml/min per 1.73 m² with an SGLT2i (1A).”23 However, in this guideline, we offer a more general 1A recommendation for adults with CKD. We also highlight practice points from the KDIGO Diabetes guideline for diabetes management in CKD, which are also relevant for people with CKD without diabetes:

[C6] OTHER RETRIEVED GUIDELINE TEXT (not checked against this patient; use only as background): [KDIGO 2024 PP2.1.3, p.40] For people with CKD, a change in eGFR of >20% on a subsequent test exceeds the expected variability and warrants evaluation.

[C7] OTHER RETRIEVED GUIDELINE TEXT (not checked against this patient; use only as background): [KDIGO 2024 PP1.1.3.2, p.34] Do not assume chronicity based upon a single abnormal level for eGFR and ACR, as the finding could be the result of a recent acute kidney injury (AKI) event or acute kidney disease (AKD).

REFERENCE:
No. Chronicity should not be assumed from a single abnormal eGFR or ACR, because it may reflect a recent AKI or acute kidney disease; chronicity requires at least 3 months.

ANSWER:
[KDIGO 2024 PP2.1.1] According to KDIGO 2024, a single abnormal eGFR or ACR result does not diagnose CKD. CKD should be monitored through the surveillance of albuminuria and GFR at least annually in adults. [KDIGO 2024 rationale, p.81] Any worsening in these measures could reflect deterioration in kidney health, but overinterpretation of small changes may lead to unnecessary changes in clinical management. If the patient has a single abnormal result, it should be evaluated, but it does not definitively diagnose CKD. [KDIGO 2024 rationale, p.99] The guideline does not recommend diagnosing CKD based on a single abnormal eGFR or ACR, as the finding could be due to an acute event such as acute kidney injury (AKI) or acute kidney disease (AKD).

---

### R028
QUESTION:
What does KDIGO 2024 advise about over-the-counter medicines and herbal remedies in people with CKD?

CONTEXT (6 items):
[C1] KDIGO 2024 PP4.1.3 | 4.1 Medication choices and monitoring for safety
Review and limit the use of over-the-counter medicines and dietary or herbal remedies that may be harmful for people with CKD. Medications and pregnancy.

[C2] KDIGO 2024 | Chapter 4: Medication management and drug
Medication management is an important component of the care of people with CKD. Medications can be highly beneficial, but some may be toxic, are excreted by the kidney, may have narrow therapeutic windows, or may have no proven clear evidence of benefit or indication in people with CKD. Drug stewardship refers to the effective, safe, and sustainable use of medications by all staff and physicians, encompassing the whole cycle of medication use. Medications need to be prescribed responsibly, monitored for efficacy and safety, and when they do not or no longer serve their intended purpose, discontinued. This chapter discusses key concepts in the processes of drug stewardship in people with CKD. It is beyond the scope of this guideline to list all the medications that may have altered risks/benefits in people with CKD. Such information is widely available in documents that may exist at local, regional, or national bodies (e.g., British National Formulary: www.bnf.org) and in textbooks of pharmacology. However, we describe case examples to highlight the key classes of commonly prescribed medications in people with CKD. This guidance is based on knowledge of pharmacology that has universal relevance. In many cases, knowledge of altered risks/benefits of medications comes, however, from observational studies and case reports from routine care.

[C3] KDIGO 2024 PP4.3.1.1 | 4.3.1 Strategies to promote drug stewardship
Educate and inform people with CKD regarding the expected benefits and possible risks of medications so that they can identify and report adverse events that can be managed.

[C4] KDIGO 2024 | 3.2 Lifestyle factors
We also appreciate that different healthcare systems and regions will have variable access to such specialized services or teams, and thus availability may be an issue. 3.2.1 Avoiding use of tobacco products The Work Group concurs with the previous KDIGO recommendations to advise people with diabetes and CKD who use tobacco to quit using tobacco products23 and extends that advice to all people with CKD who use tobacco products to reduce the risk of associated premature mortality from CVD, as well as risk of respiratory diseases and cancer.437 Intensive nurse-led programs appear effective at supporting smoking abstinence and can be combined with pharmacological intervention (e.g., nicotine replacement therapy of nicotine-receptor partial agonists) to improve smoking abstinence over 16 weeks.438 See the KDIGO 2021 Clinical Practice Guideline for the Management of Blood Pressure in Chronic Kidney Disease21 and KDIGO 2022 Clinical Practice Guideline for Diabetes Management in Chronic Kidney Disease23 for full details.

[C5] KDIGO 2024 | 3.2 Lifestyle factors
• Prevention and treatment of clinical symptoms and signs (including blood pressure) • Maximize health-related quality of life, physical function, capacity to work, and ability to socialize • Appropriate monitoring and treatment of laboratory abnormalities of CKD associated with implications for health (e.g., anemia, CKD-MBD, potassium disorders, acidosis) • Minimize risk of progression to kidney failure • Manage risk and appropriate treatment of complications, including cardiovascular diseases, hospitalization, gout, infections, etc. Figure 17 | Chronic kidney disease (CKD) treatment and risk modification. CKD-MBD, chronic kidney disease-mineral and bone disorders. tolerated dose (if HTN) risk factor reassessment months) moderate- or high-intensity statin for complications as per the KDIGO Diabetes Guideline, including use of people with diabetes and an indication for use and/or diuretic if needed to achieve individualized agent for clinical ASCVD for resistant hypertension if eGFR ≥45 indicated based on Manage anemia, CKD-MBD, acidosis, and potassium abnormalities, where indicated to diagnose and manage as in people without CKD Figure 18 | Holistic approach to chronic kidney disease (CKD) treatment and risk modification. *Angiotensin-converting enzyme inhibitor or angiotensin II receptor blocker should be first-line therapy for blood pressure (BP) control when albuminuria is present; otherwise dihydropyridine calcium channel blocker (CCB) or diuretic can also be considered. All 3 classes are often needed to attain BP targets.

[C6] KDIGO 2024 | 4.3.1 Strategies to promote drug stewardship > Special considerations
People with kidney disease have a role in drug stewardship, and given that they may receive medications from nonnephrology healthcare providers, people with CKD should be encouraged to inform those prescribers that they have kidney disease to facilitate consideration of doses and potential side effect of medications. Thus, education and information for people with CKD inclusive for their population (i.e., literacy level and languages) are encouraged. Although brochures and conversations may be useful, interactive electronic health applications have been shown to be acceptable to patients and may lead them to apply the knowledge gained more effectively.793–797 Practical implementation tips involve printing out the results of the most recent eGFR estimation for the patient to bring along in future healthcare consultations and/ or write down a list of ongoing medications to alert other healthcare providers of medication risks and benefits. A diagnosis of CKD should always be reflected in medical records, as this will alert physicians on the need to consider adjusting or avoiding certain medications or procedures. tral to drug stewardship for children with CKD, with increasing involvement from the young person as they move toward transition.

REFERENCE:
Review and limit the use of over-the-counter medicines and dietary or herbal remedies that may be harmful for people with CKD.

ANSWER:
According to KDIGO 2024, over-the-counter medicines and herbal remedies should be reviewed and limited in people with CKD due to potential harm. The guideline emphasizes the importance of educating patients about the risks and benefits of medications and encourages them to inform prescribers about their kidney disease status to ensure appropriate management.

---

### R029
QUESTION:
An adult with CKD has persistent invisible haematuria. What follow-up does NICE NG203 recommend?
Clarifying question: What is the patient's current eGFR in mL/min/1.73m², and has the patient had a rapid or sustained decline in eGFR?
Clinician's answer: No proteinuria.

CONTEXT (6 items):
[C1] APPLIES TO THIS CASE: [NICE NG203 1.2.5] grade [2008, amended 2014], p.17: test with: a kidney ultrasound (visible or persistent invisible haematuria)
met: age_group = adult ✓; haematuria = True ✓
text: Offer a renal ultrasound scan to all adults with CKD who: • have accelerated progression of CKD (see recommendation 1.3.3) • have visible or persistent invisible haematuria • have symptoms of urinary tract obstruction • have a family history of polycystic kidney disease and are older than 20 • have a GFR of less than 30 ml/min/1.73 m² (GFR category G4 or G5) • are considered by a nephrologist to need a renal biopsy.

[C2] WHY (guideline rationale): [NICE NG203 rationale, p.20] Most of the evidence showed that with eGFR decline, the risk of kidney disease progression and mortality increases, and this risk increases with the rate of eGFR decline. The committee agreed this is observed in clinical practice and any person presenting with an increase in eGFR decline would be monitored more frequently. The committee reviewed the recommendations and agreed that they are consistent with the evidence and clinical practice. They agreed to clarify monitoring by stating that repeat assessment is to be agreed with each person with or at risk of CKD. The committee agreed that the frequency of monitoring they recommended was a minimum level and that more frequent monitoring would

[C3] OTHER RETRIEVED GUIDELINE TEXT (not checked against this patient; use only as background): [NICE NG203 1.1.18, p.13] Persistent invisible haematuria, with or without proteinuria, should prompt investigation for urinary tract malignancy in appropriate age groups (see NICE's guideline on suspected cancer: recognition and referral).

[C4] OTHER RETRIEVED GUIDELINE TEXT (not checked against this patient; use only as background): [NICE NG203 1.1.19, p.13] Persistent invisible haematuria in the absence of proteinuria should be followed up annually with repeat testing for haematuria (see recommendations 1.1.17 and 1.1.18), proteinuria or albuminuria, GFR and blood pressure monitoring as long as the haematuria persists.

[C5] OUTCOME FOR EACH POSSIBLE ANSWER (the clinician could not say): - If eGFR < 30 mL/min/1.73m²: test with: a kidney ultrasound (GFR <30 (G4-G5)) [NICE NG203 1.2.5]; test with: a kidney ultrasound (also: symptoms of obstruction, family history of PKD and age >20, or biopsy planned) [NICE NG203 1.2.5]; test with: a kidney ultrasound (visible or persistent invisible haematuria) [NICE NG203 1.2.5]

[C6] OUTCOME FOR EACH POSSIBLE ANSWER (the clinician could not say): - If eGFR ≥ 30 mL/min/1.73m²: test with: a kidney ultrasound (also: symptoms of obstruction, family history of PKD and age >20, or biopsy planned) [NICE NG203 1.2.5]; test with: a kidney ultrasound (visible or persistent invisible haematuria) [NICE NG203 1.2.5]

REFERENCE:
Investigate for urinary tract malignancy if in an appropriate age group, and follow up annually with repeat haematuria, ACR, GFR and BP testing while the haematuria persists (1.1.18–1.1.19).

ANSWER:
The evidence does not provide the patient's current eGFR or information about a rapid or sustained decline in eGFR. However, NICE NG203 recommends that all adults with CKD who have persistent invisible haematuria should be offered a renal ultrasound scan. If the patient's eGFR is less than 30 mL/min/1.73m², the ultrasound is also recommended if there are symptoms of urinary tract obstruction, a family history of polycystic kidney disease and the patient is older than 20, or if a renal biopsy is planned.

---

### R030
QUESTION:
Should a patient with CKD be advised to limit potassium-rich foods?

CONTEXT (6 items):
[C1] APPLIES TO THIS CASE: [NICE NG203 1.4.7] grade [2008, amended 2014], p.24: advise on: dietary potassium intake (appropriate to severity of CKD)
met: applies to everyone with CKD
text: Offer dietary advice about potassium, phosphate, calorie and salt intake appropriate to the severity of CKD.

[C2] APPLIES ONLY IF (a condition that cannot be checked from the facts): [KDIGO 2024 PP3.11.5.2] grade n/a, p.46: advise on: dietary potassium intake (advise limiting intake of foods rich in bioavailable potassium (e.g., processed foods))
met: ckd_g_category in ['G3a', 'G3b', 'G4', 'G5'] ✓
text: Provide advice to limit the intake of foods rich in bioavailable potassium (e.g., processed foods) for people with CKD G3–G5 who have a history of hyperkalemia or as a prevention strategy during disease periods in which hyperkalemia risk may be a concern.
only if: history of hyperkalemia or during disease periods where hyperkalemia risk is a concern

[C3] APPLIES ONLY IF (a condition that cannot be checked from the facts): [KDIGO 2024 PP3.11.5.1] grade n/a, p.46: advise on: dietary potassium intake (individualized dietary and pharmacologic approach with assessment and education through a renal dietitian or accredited nutrition provider)
met: ckd_g_category in ['G3a', 'G3b', 'G4', 'G5'] ✓
text: Implement an individualized approach in people with CKD G3–G5 and emergent hyperkalemia that includes dietary and pharmacologic interventions and takes into consideration associated comorbidities and quality of life (QoL). Assessment and education through a renal dietitian or an accredited nutrition provider are advised.
only if: emergent hyperkalemia

[C4] WHY (guideline rationale): [NICE NG203 rationale, p.28] Black people were underrepresented in the study and, although there was a sizeable proportion of people of Asian family origin, the location of the study suggests that people of east Asian family origin were likely to be under-represented. Therefore, the committee agreed to make a recommendation for research for validation of the risk equation. The committee agreed that it is important to discuss with a person with CKD what risk means. They added additional recommendations on providing information about risk, using jargon-free language, allowing enough time for discussions and documenting any decisions made. Full details of the evidence and the committee's discussion are in evidence review F

[C5] OTHER RETRIEVED GUIDELINE TEXT (not checked against this patient; use only as background): [KDIGO 2024 PP3.11.5.2, p.46] Provide advice to limit the intake of foods rich in bioavailable potassium (e.g., processed foods) for people with CKD G3–G5 who have a history of hyperkalemia or as a prevention strategy during disease periods in which hyperkalemia risk may be a concern.

[C6] OTHER RETRIEVED GUIDELINE TEXT (not checked against this patient; use only as background): [KDIGO 2024 PP3.3.1, p.42] Advise people with CKD to adopt healthy and diverse diets with a higher consumption of plant-based foods compared to animal-based foods and a lower consumption of ultraprocessed foods.

REFERENCE:
CKD G3–G5 with history of hyperkalaemia: Yes: advise limiting foods rich in bioavailable potassium, such as processed foods (KDIGO PP3.11.5.2). | No hyperkalaemia / earlier stage: No routine restriction; give dietary advice on potassium appropriate to CKD severity (NICE 1.4.7).

ANSWER:
[NICE NG203 1.4.7] advises offering dietary advice about potassium intake appropriate to the severity of CKD. If the patient has CKD G3a, G3b, G4, or G5 and a history of hyperkalemia or is during a disease period where hyperkalemia risk is a concern, [KDIGO 2024 PP3.11.5.2] recommends advising on limiting the intake of foods rich in bioavailable potassium, such as processed foods. If the patient has emergent hyperkalemia, [KDIGO 2024 PP3.11.5.1] suggests an individualized approach including dietary and pharmacologic interventions. Otherwise, the general recommendation is to offer dietary advice appropriate to the severity of CKD.
