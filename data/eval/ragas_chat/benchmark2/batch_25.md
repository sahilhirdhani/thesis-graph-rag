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

### R121
QUESTION:
Should an adult with CKD G3b be given vitamin D supplements to protect against CKD–mineral and bone disorder?

CONTEXT (6 items):
[C1] APPLIES TO THIS CASE: [NICE NG203 1.12.4] grade [2014], p.66: avoid / do not use: vitamin D supplements (do not routinely offer vitamin D supplementation to manage or prevent CKD-mineral and bone disorders)
met: applies to everyone with CKD
text: Do not routinely offer vitamin D supplementation to manage or prevent CKD–mineral and bone disorders.

[C2] WOULD APPLY DEPENDING ON UNKNOWN FACTS: [NICE NG203 1.12.5] grade [2014], p.66: start / offer: vitamin D supplements (colecalciferol or ergocalciferol)
met: applies to everyone with CKD
text: Offer colecalciferol or ergocalciferol to treat vitamin D deficiency in people with CKD and vitamin D deficiency.
applies only if: vitamin_d_deficiency = True (not known for this patient)

[C3] DOES NOT APPLY TO THIS PATIENT (a stated fact rules it out): [NICE NG203 1.12.6] p.66: start / offer: vitamin D supplements (alfacalcidol or calcitriol)
does not apply because: requires eGFR < 30.0 mL/min/1.73m², but the patient has eGFR not stated; requires ckd_g_category in ['G4', 'G5'], but the patient has eGFR not stated
text: If vitamin D deficiency has been corrected and symptoms of CKD–mineral and bone disorders persist, offer alfacalcidol (1-alpha-hydroxycholecalciferol) or calcitriol (1-25-dihydroxycholecalciferol) to people with a GFR of less than 30 ml/ min/1.73 m² (GFR category G4 or G5).

[C4] EXCEPTION (when its conditions hold): avoid / do not use: vitamin D supplements (do not routinely offer vitamin D supplementation to manage or prevent CKD-mineral and bone disorders) [NICE NG203 1.12.4] overrides start / offer: vitamin D supplements (colecalciferol or ergocalciferol) [NICE NG203 1.12.5]

[C5] OTHER RETRIEVED GUIDELINE TEXT (not checked against this patient; use only as background): [NICE NG203 1.12.6, p.66] If vitamin D deficiency has been corrected and symptoms of CKD–mineral and bone disorders persist, offer alfacalcidol (1-alpha-hydroxycholecalciferol) or calcitriol (1-25-dihydroxycholecalciferol) to people with a GFR of less than 30 ml/ min/1.73 m² (GFR category G4 or G5).

[C6] OTHER RETRIEVED GUIDELINE TEXT (not checked against this patient; use only as background): [KDIGO 2024 R3.3.1.1, p.42] We suggest maintaining a protein intake of 0.8 g/kg body weight/d in adults with CKD G3–G5 (2C).

REFERENCE:
Vitamin D deficient: Offer colecalciferol or ergocalciferol to treat the deficiency (NICE 1.12.5). | Not deficient: Do not routinely offer vitamin D supplementation to manage or prevent CKD–MBD (NICE 1.12.4).

ANSWER:
Based on the guidelines, vitamin D supplements should not be routinely offered to manage or prevent CKD-mineral and bone disorders in this patient with CKD G3b [NICE NG203 1.12.4]. However, if the patient has vitamin D deficiency, vitamin D supplements (colecalciferol or ergocalciferol) should be offered [NICE NG203 1.12.5]. The recommendation to use alfacalcidol or calcitriol [NICE NG203 1.12.6] does not apply to this patient as the eGFR is not below 30 mL/min/1.73m². The NICE guideline [NICE NG203 1.12.4] overrides the recommendation to offer vitamin D supplements if the patient does not have vitamin D deficiency.

---

### R122
QUESTION:
An adult with CKD G2 is starting a new long-term medicine. Does kidney function need closer monitoring because of it?

CONTEXT (0 items):
(no context)

REFERENCE:
Calcineurin inhibitor, lithium or long-term NSAID: Yes: monitor GFR at least annually (NICE 1.1.20), with electrolytes and drug levels where indicated (KDIGO PP4.1.2). | Medicine without nephrotoxicity or a narrow therapeutic window: No extra monitoring is required because of the medicine; continue routine CKD monitoring.

ANSWER:
According to the NICE NG203 guideline, for adults with chronic kidney disease (CKD) stage G2, it is recommended to monitor kidney function more closely when starting new long-term medicines. This is to ensure that the medication does not further impair kidney function.

---

### R123
QUESTION:
An adult with CKD has osteoporosis. Can a bisphosphonate be offered?

CONTEXT (0 items):
(no context)

REFERENCE:
eGFR >= 30: Offer bisphosphonates if indicated for osteoporosis (NICE 1.12.3). | eGFR < 30: NICE NG203's bisphosphonate recommendation covers only GFR 30 or above; it does not recommend them at G4–G5, so seek specialist advice.

ANSWER:
Insufficient evidence from the provided guidelines addresses the specific interaction between bisphosphonate use in adults with CKD and osteoporosis. Guidelines for CKD management, such as KDIGO 2024 and NICE NG203, do not provide specific recommendations on bisphosphonate use in this context.

---

### R124
QUESTION:
A 58-year-old had stage 3 acute kidney injury 6 months ago; his eGFR has returned to baseline. According to NICE NG203, does he need follow-up for CKD, for how long, and with which tests?

CONTEXT (0 items):
(no context)

REFERENCE:
Yes. Monitor for development or progression of CKD for at least 3 years after AKI, and longer because it was stage 3 AKI, even though eGFR has recovered. Previous AKI is a risk factor for which NICE offers CKD testing with eGFRcreatinine and ACR.

ANSWER:
According to NICE NG203, there is no specific recommendation for follow-up of patients with a history of acute kidney injury (AKI) who have returned to baseline eGFR. However, the general guidance is to monitor for any signs of deterioration in kidney function. Follow-up may be considered based on clinical judgment and local guidelines.

---

### R125
QUESTION:
An adult with anaemia of CKD is not yet on any anaemia treatment. Should an erythropoiesis-stimulating agent be started?
Clarifying question: Does the patient have iron deficiency, and if so, what is the serum ferritin level and transferrin saturation?
Clinician's answer: The patient is iron deficient.

CONTEXT (20 items):
[C1] APPLIES TO THIS CASE: [NICE NG203 1.8.1] grade [2006], p.42: avoid / do not use: an erythropoiesis-stimulating agent (ESA) (do not start ESA with absolute iron deficiency without also managing the iron deficiency)
met: iron_deficiency = True ✓
text: ESA (erythropoietic stimulating agent) therapy should not be started in the presence of absolute iron deficiency without also managing the iron deficiency.

[C2] APPLIES TO THIS CASE: [NICE NG203 1.9.7] grade [2006], p.47: advise on: an erythropoiesis-stimulating agent (ESA) (agree and revise route of ESA administration considering population, pain, frequency, preferences, efficacy and cost)
met: anaemia = True ✓
text: Agree the route of administration of ESAs between the person with anaemia of CKD and the prescriber, and revise as appropriate. Take into account the following factors: • patient population (for example, people having haemodialysis) • pain of injection • frequency of administration • the person's lifestyle and preferences • efficacy (for example, subcutaneous compared with intravenous administration, or long-acting compared with short-acting preparations) • cost of medicine supply.

[C3] APPLIES TO THIS CASE: [NICE NG203 1.9.6] grade [2006], p.46: advise on: an erythropoiesis-stimulating agent (ESA) (agree person-centred ESA treatment plan covering supply, delivery/administration flexibility, preferences, cost, self-care and regular review)
met: anaemia = True ✓
text: Agree a treatment plan between the prescriber and the person with anaemia of CKD that ensures ESA therapy is clinically effective, consistent and safe. The plan should be person-centred and include: • continuity of medicine supply • flexibility of where the medicine is delivered and administered • the person's lifestyle and preferences • cost of medicine supply • desire for self-care if appropriate • regular review of the plan in light of changing needs.

[C4] APPLIES TO THIS CASE: [NICE NG203 1.9.9] grade [2006], p.47: aim for: an erythropoiesis-stimulating agent (ESA) (adjust ESA dose and frequency by duration/route to keep rate of Hb increase between 10 and 20 g/litre/month)
met: anaemia = True ✓
text: When correcting anaemia of CKD, the dose and frequency of ESA should be: • determined by the duration of action and route of administration of the ESA • adjusted to keep the rate of Hb increase between 10 and 20 g/litre/month.

[C5] APPLIES TO THIS CASE: [NICE NG203 1.9.4] grade [2006], p.46: advise on: an erythropoiesis-stimulating agent (ESA) (discuss choice of ESA when starting and at review considering dialysis status, route, availability and evidence)
met: anaemia = True ✓
text: Discuss the choice of ESA with the person with anaemia of CKD when starting treatment and at subsequent review, taking into account: • the person's dialysis status • the route of administration • the local availability of ESAs • the lack of evidence comparing the efficacy of ESAs.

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

[C15] EXCEPTION (applies now): avoid / do not use: an erythropoiesis-stimulating agent (ESA) (do not start ESA with absolute iron deficiency without also managing the iron deficiency) [NICE NG203 1.8.1] overrides start / offer: an erythropoiesis-stimulating agent (ESA) (start a trial of anaemia correction when uncertain whether comorbidities or prognosis would negate benefit from ESAs) [NICE NG203 1.8.5]; start / offer: an erythropoiesis-stimulating agent (ESA) (if likely to benefit in terms of quality of life and physical function) [NICE NG203 1.9.1]; aim for: an erythropoiesis-stimulating agent (ESA) (adjust ESA dose and frequency by duration/route to keep rate of Hb increase between 10 and 20 g/litre/month) [NICE NG203 1.9.9] and 2 more

[C16] EXCEPTION (when its conditions hold): avoid / do not use: an erythropoiesis-stimulating agent (ESA) (ESAs need not be administered if comorbidities or prognosis are likely to negate benefits of correcting anaemia) [NICE NG203 1.8.4] overrides start / offer: an erythropoiesis-stimulating agent (ESA) (start a trial of anaemia correction when uncertain whether comorbidities or prognosis would negate benefit from ESAs) [NICE NG203 1.8.5]; start / offer: an erythropoiesis-stimulating agent (ESA) (if likely to benefit in terms of quality of life and physical function) [NICE NG203 1.9.1]; aim for: an erythropoiesis-stimulating agent (ESA) (adjust ESA dose and frequency by duration/route to keep rate of Hb increase between 10 and 20 g/litre/month) [NICE NG203 1.9.9] and 2 more

[C17] WHY (guideline rationale): [NICE NG203 rationale, p.49] Full details of the evidence and the committee's discussion are in evidence review J: aspirational haemoglobin target range for children and young people with CKD.

[C18] WHY (guideline rationale): [NICE NG203 rationale, p.49] In the 2015 guideline, an aspirational Hb range between 100 and 120 g/litre was recommended for adults, young people and children aged 2 years and over. For children under 2 years, the Hb range was between 95 and 115 g/litre. These were based on evidence for adults. In 2020, the committee reviewed the evidence specifically for children and young people. The only evidence for this population came from a single small low-quality study, comparing the effects of a high and low Hb target on left ventricular mass index. No difference in effect was found. Given the lack of evidence, the committee agreed that the recommendations made in 2015 should not be changed. The 2015 guideline recommended usin

[C19] OTHER RETRIEVED GUIDELINE TEXT (not checked against this patient; use only as background): [NICE NG203 1.9.23, p.55] Offer iron therapy to adults, children and young people with anaemia of CKD who are iron deficient and who are receiving ESA therapy. (In August 2021, this was an off-label use of intravenous iron products for some ages of children and young people. See NICE's information on prescribing medicines). • Discuss the risks and benefits of treatment options. Take into account the person's choice. • For

[C20] OTHER RETRIEVED GUIDELINE TEXT (not checked against this patient; use only as background): [NICE NG203 1.9.21, p.54] Offer iron therapy to adults, children and young people with anaemia of CKD who are iron deficient and who are not receiving ESA therapy, before discussing ESA therapy. (In August 2021, this was an off-label use of intravenous iron products for some ages of children and young people. See NICE's information on prescribing medicines). • Discuss the risks and benefits of treatment options. Take into

REFERENCE:
Offer iron therapy first, before discussing ESA therapy (oral trial first unless on haemodialysis); then review the response and offer an ESA if still needed (NICE 1.9.21–1.9.22).

ANSWER:
Given the patient's iron deficiency, an erythropoiesis-stimulating agent (ESA) should not be started [NICE NG203 1.8.1]. If there is uncertainty about the patient's comorbidities or prognosis, a trial of anaemia correction could be considered [NICE NG203 1.8.5], but this should not be done if the patient is currently iron deficient. If the patient's comorbidities or prognosis are likely to negate the benefits of correcting the anaemia, ESAs should not be administered [NICE NG203 1.8.4]. However, if the patient is likely to benefit in terms of quality of life and physical function, ESA therapy could be offered [NICE NG203 1.9.1], but this should only be done after managing the iron deficiency. The clinician should also consider the patient's preferences on administration, dose frequency, pain, supply, and storage when prescribing ESA therapy [NICE NG203 1.9.22].
