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

### R106
QUESTION:
A patient with CKD and atrial fibrillation needs anticoagulation. Should a NOAC or warfarin be used?
Clarifying question: What is the patient's current eGFR in mL/min/1.73m²?
Clinician's answer: The patient is in CKD G5 or on dialysis.

CONTEXT (5 items):
[C1] DOES NOT APPLY TO THIS PATIENT (a stated fact rules it out): [KDIGO 2024 R3.16.1] p.48: start / offer: an anticoagulant (use NOACs in preference to vitamin K antagonists (e.g., warfarin) for thromboprophylaxis)
does not apply because: requires ckd_g_category in ['G1', 'G2', 'G3a', 'G3b', 'G4'], but the patient has eGFR < 15 mL/min/1.73m²
text: We recommend use of non–vitamin K antagonist oral anticoagulants (NOACs) in preference to vitamin K antagonists (e.g., warfarin) for thromboprophylaxis in atrial fibrillation in people with CKD G1–G4 (1C).

[C2] DOES NOT APPLY TO THIS PATIENT (a stated fact rules it out): [KDIGO 2024 PP3.16.2] p.48: reduce the dose of: an anticoagulant (NOAC dose adjustment for GFR is required, with caution needed at CKD G4–G5)
does not apply because: requires on_anticoagulant = True, but the patient has on_anticoagulant = no
text: NOAC dose adjustment for GFR is required, with caution needed at CKD G4–G5.

[C3] DOES NOT APPLY TO THIS PATIENT (a stated fact rules it out): [KDIGO 2024 PP3.16.3] p.48: temporarily withhold: an anticoagulant (duration of NOAC discontinuation before elective procedures needs to consider procedural bleeding risk, NOAC prescribed, and level of GFR (Figure 44))
does not apply because: requires on_anticoagulant = True, but the patient has on_anticoagulant = no
text: Duration of NOAC discontinuation before elective procedures needs to consider procedural bleeding risk, NOAC prescribed, and level of GFR (Figure 44).

[C4] OTHER RETRIEVED GUIDELINE TEXT (not checked against this patient; use only as background): [KDIGO 2024 R3.16.1, p.48] We recommend use of non–vitamin K antagonist oral anticoagulants (NOACs) in preference to vitamin K antagonists (e.g., warfarin) for thromboprophylaxis in atrial fibrillation in people with CKD G1–G4 (1C).

[C5] OTHER RETRIEVED GUIDELINE TEXT (not checked against this patient; use only as background): [KDIGO 2024 PP3.16.2, p.48] NOAC dose adjustment for GFR is required, with caution needed at CKD G4–G5.

REFERENCE:
KDIGO's preference for NOACs is limited to G1–G4; at G5 there is no such recommendation, and any NOAC needs GFR-based dose adjustment with caution (PP3.16.2).

ANSWER:
The recommendation does not apply to this patient because they are in CKD G5 or on dialysis. Instead, the KDIGO 2024 guideline recommends using NOACs in preference to vitamin K antagonists (e.g., warfarin) for thromboprophylaxis in atrial fibrillation in people with CKD G1–G4. However, since the patient is in G5, NOACs are not indicated according to the guideline.

---

### R107
QUESTION:
An adult with CKD has persistent invisible haematuria. What follow-up does NICE NG203 recommend?

CONTEXT (4 items):
[C1] APPLIES TO THIS CASE: [NICE NG203 1.2.5] grade [2008, amended 2014], p.17: test with: a kidney ultrasound (visible or persistent invisible haematuria)
met: age_group = adult ✓; haematuria = True ✓
text: Offer a renal ultrasound scan to all adults with CKD who: • have accelerated progression of CKD (see recommendation 1.3.3) • have visible or persistent invisible haematuria • have symptoms of urinary tract obstruction • have a family history of polycystic kidney disease and are older than 20 • have a GFR of less than 30 ml/min/1.73 m² (GFR category G4 or G5) • are considered by a nephrologist to need a renal biopsy.

[C2] WHY (guideline rationale): [NICE NG203 rationale, p.20] Most of the evidence showed that with eGFR decline, the risk of kidney disease progression and mortality increases, and this risk increases with the rate of eGFR decline. The committee agreed this is observed in clinical practice and any person presenting with an increase in eGFR decline would be monitored more frequently. The committee reviewed the recommendations and agreed that they are consistent with the evidence and clinical practice. They agreed to clarify monitoring by stating that repeat assessment is to be agreed with each person with or at risk of CKD. The committee agreed that the frequency of monitoring they recommended was a minimum level and that more frequent monitoring would

[C3] OTHER RETRIEVED GUIDELINE TEXT (not checked against this patient; use only as background): [NICE NG203 1.1.18, p.13] Persistent invisible haematuria, with or without proteinuria, should prompt investigation for urinary tract malignancy in appropriate age groups (see NICE's guideline on suspected cancer: recognition and referral).

[C4] OTHER RETRIEVED GUIDELINE TEXT (not checked against this patient; use only as background): [NICE NG203 1.1.19, p.13] Persistent invisible haematuria in the absence of proteinuria should be followed up annually with repeat testing for haematuria (see recommendations 1.1.17 and 1.1.18), proteinuria or albuminuria, GFR and blood pressure monitoring as long as the haematuria persists.

REFERENCE:
No proteinuria: Investigate for urinary tract malignancy if in an appropriate age group, and follow up annually with repeat haematuria, ACR, GFR and BP testing while the haematuria persists (1.1.18–1.1.19). | With proteinuria: Investigate for urinary tract malignancy in appropriate age groups (1.1.18); the annual haematuria-only follow-up pathway does not apply.

ANSWER:
[NICE NG203 1.2.5] recommends offering a renal ultrasound scan to adults with CKD who have persistent invisible haematuria. If the patient has persistent invisible haematuria, a renal ultrasound should be performed. If the haematuria is not persistent, NICE suggests annual follow-up with repeat testing for haematuria, proteinuria, GFR, and blood pressure monitoring as long as the haematuria persists.

---

### R108
QUESTION:
Does NICE NG203 recommend vitamin C, folic acid or carnitine supplements to help treat anaemia of CKD?

CONTEXT (0 items):
(no context)

REFERENCE:
No. NICE says not to prescribe vitamin C, folic acid or carnitine as adjuvants specifically for treating anaemia of CKD.

ANSWER:
Insufficient evidence from the NICE NG203 guidelines suggests that vitamin C, folic acid, or carnitine supplements are not routinely recommended for treating anaemia of chronic kidney disease (CKD). However, specific treatment should be tailored to the patient's needs, and these supplements may be considered in certain cases, but the guidelines do not provide clear recommendations on their use.

---

### R109
QUESTION:
A 30-year-old with IgA nephropathy has eGFR 85 and ACR 60 mg/mmol. Can the general CKD kidney-failure risk equation be relied on for his prognosis, according to KDIGO 2024?

CONTEXT (4 items):
[C1] APPLIES TO THIS CASE: [KDIGO 2024 PP2.1.1] grade n/a, p.40: monitor: monitoring eGFR and ACR (assess albuminuria and GFR at least annually)
met: age_group = adult ✓
text: Assess albuminuria in adults, or albuminuria/proteinuria in children, and GFR at least annually in people with CKD.

[C2] WHY (guideline rationale): [KDIGO 2024 rationale, p.81] Monitoring CKD through the surveillance of albuminuria and GFR serves to update staging for prognosis, identify timing of intervention strategies, and assess the effectiveness of specific treatments. No clear threshold defines a clinically relevant change in GFR or albuminuria, as any worsening could reflect deterioration in kidney health. However, overinterpretation of small changes in these measures may lead to unnecessary changes in clinical management that could be unhelpful or even deleterious. Education for healthcare providers and people with CKD about the variability of specific laboratory measurements in kidney disease is important to facilitate understanding and to mitigate inappro

[C3] OTHER RETRIEVED GUIDELINE TEXT (not checked against this patient; use only as background): [KDIGO 2024 PP2.2.2, p.41] A 2-year kidney failure risk of >10% can be used to determine the timing of multidisciplinary care in addition to eGFR-based criteria and other clinical considerations.

[C4] OTHER RETRIEVED GUIDELINE TEXT (not checked against this patient; use only as background): [KDIGO 2024 PP2.2.1, p.41] A 5-year kidney failure risk of 3%–5% can be used to determine need for nephrology referral in addition to criteria based on eGFR or urine ACR, and other clinical considerations.

REFERENCE:
Not reliably. Risk equations developed for CKD G3–G5 may not be valid in G1–G2 (his eGFR is 85), and for IgA nephropathy KDIGO advises using disease-specific, externally validated prediction equations.

ANSWER:
[KDIGO 2024 PP2.1.1] recommends monitoring eGFR and ACR annually in adults with CKD, which applies to this patient. However, the general CKD kidney-failure risk equation, as described in [KDIGO 2024 PP2.2.2 and PP2.2.1], is not directly applicable to this patient based on the provided information. The patient's eGFR of 85 and ACR of 60 mg/mmol do not meet the criteria for a high risk of kidney failure, as neither the 2-year risk of >10% nor the 5-year risk of 3%–5% is indicated. Therefore, the general CKD kidney-failure risk equation does not apply to this patient.

---

### R110
QUESTION:
Should a patient with CKD be advised to limit potassium-rich foods?

CONTEXT (6 items):
[C1] KDIGO 2024 PP3.11.5.2 | 3.11.5 Dietary considerations
Provide advice to limit the intake of foods rich in bioavailable potassium (e.g., processed foods) for people with CKD G3–G5 who have a history of hyperkalemia or as a prevention strategy during disease periods in which hyperkalemia risk may be a concern.

[C2] KDIGO 2024 | 3.11.5 Dietary considerations
MRA, mineralocorticoid receptor antagonists; NSAID, nonsteroidal anti-inflammatory drug; RASi, renin-angiotensin system inhibitors. restriction may not be needed.546,556,591 Although guidelines and available information to people with CKD have heavily emphasized plant-based foods as potential causes of hyperkalemia in CKD,592 other healthy nutrients in plantbased foods affect potassium absorption and distribution588,593,594; therefore, the net bioavailable potassium from plant-based foods may be lower than appreciated.595 Highly processed foods (rich in potassium additives), meats, dairy products, juices, and salt substitutes made with potassium chloride are actually higher in absorbable potassium than many plant-based fresh foods Teaching materials for people with CKD should place a greater focus on highly processed versus unprocessed food restriction for hyperkalemia management.592 An example of a patient resource for potassium management can be found at: http://www.bcrenal.ca/resourcegallery/Documents/ Potassium_Management_in_Kidney_Disease.pdf. Cooking methods such as soaking foods for 5–10 minutes in previously boiled water can effectively reduce the potassium by half for some foods.599 Thus, educating people with CKD and healthcare providers, using clear messaging, on dietary approaches to potassium management is needed (https://www.theisn.org/initiatives/toolkits/raasi-toolkit/ ≤1684867542809-330edb79-52b4), as well as a policy to improve food labeling by detailing the added potassium used in processing.

[C3] KDIGO 2024 | 3.11.5 Dietary considerations
In early stages of CKD, high intake of foods naturally rich in potassium appears to be protective against disease progression, and dietary restriction of foods naturally containing potassium, such as fruits and vegetables, may be harmful to cardiac health; therefore, such restriction is not endorsed.587

[C4] KDIGO 2024 | 3.11.5 Dietary considerations
Data from Think Kidneys, the Renal Association and the British Society for Heart medications, metabolic acidosis, hyperosmosis due to hyperglycemia, hypernatremia or uremia, and constipation are more likely to explain plasma potassium abnormalities than diet.545,556,572,589 Although short-term dietary restriction of the foods highest in potassium is a valid strategy to treat acute hyperkalemia, restriction of foods highest in bioavailable potassium may be a supportive prevention strategy for people with a history of hyperkalemia or during periods in which hyperkalemia risk is a concern.590 Increased efforts toward education on potassium content in foods can serve to improve diet quality and diversity for many people with CKD where this 1st line: • Review non-RASi medications (e.g. NSAIDs, trimethoprim) • Assess dietary potassium intake (dietary referral) and consider appropriate moderation of dietary potassium intake 2nd line: Consider: • Optimize serum bicarbonate levels • Licensed potassium exchange agents 3rd line: • Reduce dose or discontinue RASi/MRA (Discontinuation is associated with increased cardiovascular events. Review and restart RASi or MRA at a later date if patient condition allows.) Figure 32 | Actions to manage hyperkalemia (potassium >5.5 mmol/l) in chronic kidney disease.

[C5] ADA 2025 | Interventions > Nutrition
Low-protein eating patterns should only be followed alongside guidance from a health care professional experienced in managing nutrition for people with CKD. <2,300 mg/day) may be useful to manage blood pressure and reduce cardiovascular risk (49,50), and individualization of dietary potassium may be necessary to manage serum potassium concentrations (28,38–40). These interventions may be most important for individuals with reduced eGFR, for whom urinary excretion of sodium and potassium may be impaired. For individuals on dialysis, higher levels of dietary protein intake should be considered since protein-energy wasting is a major problem for some individuals on dialysis (51). Recommendations for dietary sodium and potassium intake should be individualized based on comorbid conditions, medication use, blood pressure, and laboratory data.

[C6] KDIGO 2024 | 3.11.5 Dietary considerations > Special considerations
As described for adults with CKD, abnormal serum potassium levels are also commonly seen in children with advanced stages of CKD, as well as those with glomerular disorders, metabolic acidosis, and those on RASi.600 In addition, a small group of children with CKD can have persistent hypokalemia, usually as a result of inherited or acquired renal tubular disorders. In children with CKD, discontinuation of RASi was associated with an acceleration of kidney function decline compared with a matched control cohort of children in whom RASi were continued.395 In children with CKD, the dietary management of potassium can pose unique challenges as the provision of adequate energy, protein, and micronutrients for growth cannot be compromised, and specialized low potassium nutritional formulas may not be widely available or palatable.601 An example of a patient resource (for children and their caregivers) for potassium management can be found at: Nutrition taskforce—European Society for Paediatric Nephrology (https://www.espn-online.org/). Figure 34 | Association between estimated glomerular filtration rate (eGFR) and hemoglobin concentration from general population and high-risk cohorts from the Chronic Kidney Disease Prognosis Consortium, by diabetes status. The y axis represents the meta-analyzed absolute difference from the mean adjusted value at an eGFR of 80 ml/min per 1.73 m² and albumin excretion <30 mg/g (<3 mg/mmol).

REFERENCE:
CKD G3–G5 with history of hyperkalaemia: Yes: advise limiting foods rich in bioavailable potassium, such as processed foods (KDIGO PP3.11.5.2). | No hyperkalaemia / earlier stage: No routine restriction; give dietary advice on potassium appropriate to CKD severity (NICE 1.4.7).

ANSWER:
For patients with CKD stages G3–G5 who have a history of hyperkalemia or are at risk, limiting the intake of foods rich in bioavailable potassium, such as processed foods, is advised. However, for individuals in early stages of CKD, high intake of naturally potassium-rich foods like fruits and vegetables may be protective and not recommended to be restricted. The focus should be on limiting highly processed foods rather than unprocessed plant-based foods, which may have lower bioavailable potassium.
