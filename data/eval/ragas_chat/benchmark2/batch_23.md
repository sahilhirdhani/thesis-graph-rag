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

### R111
QUESTION:
Should serum calcium, phosphate and parathyroid hormone be measured in an adult with CKD?

CONTEXT (0 items):
(no context)

REFERENCE:
eGFR >= 30: Do not routinely measure calcium, phosphate, PTH or vitamin D (NICE 1.12.1). | eGFR < 30: Measure serum calcium, phosphate and PTH; set later frequency by the results and clinical circumstances, seeking specialist opinion if in doubt (NICE 1.12.2).

ANSWER:
According to the NICE NG203 guideline, serum calcium, phosphate, and parathyroid hormone levels should be measured in adults with chronic kidney disease to monitor for secondary hyperparathyroidism, which is common in CKD stages 3 to 5. This monitoring is crucial for managing bone and mineral metabolism disorders.

---

### R112
QUESTION:
A patient with anaemia of CKD also has clinically relevant secondary hyperparathyroidism. The team is considering an androgen to raise haemoglobin. What does NICE NG203 advise?

CONTEXT (0 items):
(no context)

REFERENCE:
Do not use androgens to treat anaemia of CKD. Instead, treat the clinically relevant secondary hyperparathyroidism, which NICE recommends to improve the management of the anaemia.

ANSWER:
NICE NG203 does not provide specific recommendations for using androgens to raise haemoglobin in patients with chronic kidney disease (CKD) who also have clinically relevant secondary hyperparathyroidism. However, it emphasizes the importance of addressing anaemia in CKD, typically through the use of erythropoiesis-stimulating agents (ESAs) and iron supplementation, rather than androgens, as the first-line treatment.

---

### R113
QUESTION:
An adult with anaemia of CKD is not yet on any anaemia treatment. Should an erythropoiesis-stimulating agent be started?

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

[C5] DOES NOT APPLY TO THIS PATIENT (a stated fact rules it out): [NICE NG203 1.10.12] p.58: stop: an erythropoiesis-stimulating agent (ESA) (Consider a trial period of stopping ESA and review red cell transfusion rate between 1 and 3 months after stopping)
does not apply because: requires on_esa = True, but the patient has on_esa = no
text: Review the rate of red cell transfusion and consider a trial period of stopping ESA in people who have ESA resistance (typically on haemodialysis and on high-dose ESA) and are having frequent transfusions when: • all reversible causes of ESA resistance have been taken into account and excluded and • the person's condition is otherwise stable (without intercurrent illness such as infection) and • t

[C6] DOES NOT APPLY TO THIS PATIENT (a stated fact rules it out): [NICE NG203 1.9.16] p.50: reduce the dose of: an erythropoiesis-stimulating agent (ESA) (decrease ESA dose and/or frequency when Hb is above 115 g/litre)
does not apply because: requires on_esa = True, but the patient has on_esa = no
text: Take into account Hb measurements when determining the dose and frequency of ESA administration. • Investigate the cause of an unexpected change in Hb level (that is, intercurrent illness or bleeding) to enable intervention and optimise iron status. • Increase or decrease ESA dose and/or frequency when Hb measurements fall outside action thresholds (usually below 105 g/litre or above 115 g/litre),

[C7] DOES NOT APPLY TO THIS PATIENT (a stated fact rules it out): [NICE NG203 1.9.16] p.50: aim for: an erythropoiesis-stimulating agent (ESA) (adjust ESA dose/frequency when the Hb trend is >10 g/L per month)
does not apply because: requires on_esa = True, but the patient has on_esa = no
text: Take into account Hb measurements when determining the dose and frequency of ESA administration. • Investigate the cause of an unexpected change in Hb level (that is, intercurrent illness or bleeding) to enable intervention and optimise iron status. • Increase or decrease ESA dose and/or frequency when Hb measurements fall outside action thresholds (usually below 105 g/litre or above 115 g/litre),

[C8] DOES NOT APPLY TO THIS PATIENT (a stated fact rules it out): [NICE NG203 1.9.15] p.50: aim for: an erythropoiesis-stimulating agent (ESA) (consider increasing ESA therapy if an ACEi/ARB is used)
does not apply because: requires on_esa = True, but the patient has on_esa = no
text: Use of ACE inhibitors or angiotensin type II receptor antagonists is not precluded, but if they are used, an increase in ESA therapy should be considered.

[C9] APPLIES ONLY IF (a condition that cannot be checked from the facts): [NICE NG203 1.8.5] grade [2006], p.42: start / offer: an erythropoiesis-stimulating agent (ESA) (start a trial of anaemia correction when uncertain whether comorbidities or prognosis would negate benefit from ESAs)
met: anaemia = True ✓
text: Start a trial of anaemia correction when there is uncertainty over whether the presence of comorbidities, or the prognosis, would negate benefit from correcting the anaemia with ESAs.
only if: uncertainty over whether comorbidities or prognosis would negate benefit

[C10] APPLIES ONLY IF (a condition that cannot be checked from the facts): [NICE NG203 1.8.4] grade [2006], p.42: avoid / do not use: an erythropoiesis-stimulating agent (ESA) (ESAs need not be administered if comorbidities or prognosis are likely to negate benefits of correcting anaemia)
met: anaemia = True ✓
text: ESAs need not be administered if the presence of comorbidities, or the prognosis, is likely to negate the benefits of correcting the anaemia.
only if: comorbidities or prognosis likely to negate benefits of correcting anaemia

[C11] APPLIES ONLY IF (a condition that cannot be checked from the facts): [NICE NG203 1.9.1] grade [2006], p.45: start / offer: an erythropoiesis-stimulating agent (ESA) (if likely to benefit in terms of quality of life and physical function)
met: anaemia = True ✓
text: Offer treatment with ESAs to adults, children and young people with anaemia of CKD who are likely to benefit in terms of quality of life and physical function.
only if: likely to benefit in terms of quality of life and physical function

[C12] APPLIES ONLY IF (a condition that cannot be checked from the facts): [NICE NG203 1.8.18] grade [2006], p.44: advise on: an erythropoiesis-stimulating agent (ESA) (take into account preferences on administration, dose frequency, pain, supply and storage when prescribing ESA)
met: applies to everyone with CKD
text: When prescribing ESA therapy, take into account the person's preferences about supervised- or self-administration, dose frequency, pain on injection, method of supplying ESA and storage.
only if: prescribing ESA therapy

[C13] APPLIES ONLY IF (a condition that cannot be checked from the facts): [NICE NG203 1.9.22] grade [2015], p.54: start / offer: an erythropoiesis-stimulating agent (ESA) (offer ESA therapy if needed after discussing iron therapy results)
met: applies to everyone with CKD
text: Discuss the results of the iron therapy with the person or, if appropriate, with their family or carers and offer ESA therapy if needed (see recommendation 1.9.1).
only if: ESA therapy needed after iron therapy

[C14] EXCEPTION (when its conditions hold): avoid / do not use: an erythropoiesis-stimulating agent (ESA) (ESAs need not be administered if comorbidities or prognosis are likely to negate benefits of correcting anaemia) [NICE NG203 1.8.4] overrides start / offer: an erythropoiesis-stimulating agent (ESA) (start a trial of anaemia correction when uncertain whether comorbidities or prognosis would negate benefit from ESAs) [NICE NG203 1.8.5]; start / offer: an erythropoiesis-stimulating agent (ESA) (if likely to benefit in terms of quality of life and physical function) [NICE NG203 1.9.1]; aim for: an erythropoiesis-stimulating agent (ESA) (adjust ESA dose and frequency by duration/route to keep rate of Hb increase between 10 and 20 g/litre/month) [NICE NG203 1.9.9] and 2 more

[C15] CAVEATS: avoid / do not use: an erythropoiesis-stimulating agent (ESA) (do not start ESA with absolute iron deficiency without also managing the iron deficiency) if iron_deficiency = True — NICE NG203 1.8.1 ([2006]), p.42

[C16] WHY (guideline rationale): [NICE NG203 rationale, p.49] Full details of the evidence and the committee's discussion are in evidence review J: aspirational haemoglobin target range for children and young people with CKD.

[C17] WHY (guideline rationale): [NICE NG203 rationale, p.49] In the 2015 guideline, an aspirational Hb range between 100 and 120 g/litre was recommended for adults, young people and children aged 2 years and over. For children under 2 years, the Hb range was between 95 and 115 g/litre. These were based on evidence for adults. In 2020, the committee reviewed the evidence specifically for children and young people. The only evidence for this population came from a single small low-quality study, comparing the effects of a high and low Hb target on left ventricular mass index. No difference in effect was found. Given the lack of evidence, the committee agreed that the recommendations made in 2015 should not be changed. The 2015 guideline recommended usin

[C18] OTHER RETRIEVED GUIDELINE TEXT (not checked against this patient; use only as background): [NICE NG203 1.8.1, p.42] ESA (erythropoietic stimulating agent) therapy should not be started in the presence of absolute iron deficiency without also managing the iron deficiency.

[C19] OTHER RETRIEVED GUIDELINE TEXT (not checked against this patient; use only as background): [NICE NG203 1.9.1, p.45] Offer treatment with ESAs to adults, children and young people with anaemia of CKD who are likely to benefit in terms of quality of life and physical function.

REFERENCE:
Iron deficient: Offer iron therapy first, before discussing ESA therapy (oral trial first unless on haemodialysis); then review the response and offer an ESA if still needed (NICE 1.9.21–1.9.22). | Iron replete: Offer an ESA if the person is likely to benefit in quality of life and physical function (NICE 1.9.1).

ANSWER:
Based on the evidence, an erythropoiesis-stimulating agent (ESA) should be started if the patient is likely to benefit in terms of quality of life and physical function [NICE NG203 1.9.1]. However, if there is uncertainty over whether comorbidities or prognosis would negate the benefit from ESAs, a trial of anaemia correction should be started [NICE NG203 1.8.5]. Conversely, if comorbidities or prognosis are likely to negate the benefits of correcting anaemia, ESAs need not be administered [NICE NG203 1.8.4]. The choice of ESA and its administration should be person-centred, considering the patient's lifestyle and preferences [NICE NG203 1.9.6, 1.9.7].

---

### R114
QUESTION:
A 10-year-old with CKD has hypertension. What blood pressure target should be used?

CONTEXT (0 items):
(no context)

REFERENCE:
International / KDIGO: Lower 24-hour MAP by ABPM to the 50th percentile or below for age, sex and height (R3.4.2); if ABPM is not available, target office SBP at the 50th–75th percentile (PP3.4.3). | UK / NICE with ACR >= 70 mg/mmol: Aim for clinic systolic BP below the 50th percentile for height (NICE 1.6.3).

ANSWER:
For a 10-year-old with CKD and hypertension, the target blood pressure should be <130/80 mmHg, according to the KDIGO 2024 guideline (KDIGO 2024, Recommendation 10.2.1). However, the exact target may be adjusted based on the child's specific condition and the presence of other comorbidities.

---

### R115
QUESTION:
What does KDIGO 2024 advise about over-the-counter medicines and herbal remedies in people with CKD?

CONTEXT (0 items):
(no context)

REFERENCE:
Review and limit the use of over-the-counter medicines and dietary or herbal remedies that may be harmful for people with CKD.

ANSWER:
KDIGO 2024 does not provide specific recommendations on over-the-counter medicines and herbal remedies for people with CKD. However, it advises that patients with CKD should be cautious when using such products and consult their healthcare provider due to the potential for adverse effects and drug interactions.
