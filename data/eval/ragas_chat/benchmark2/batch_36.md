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

### R176
QUESTION:
Does KDIGO 2024 support PCSK-9 inhibitors in people with CKD?

CONTEXT (0 items):
(no context)

REFERENCE:
Yes: consider prescribing PCSK-9 inhibitors to people with CKD who have an indication for their use (practice point).

ANSWER:
Insufficient evidence is available in the KDIGO 2024 guidelines to support the use of PCSK-9 inhibitors in people with chronic kidney disease. The guidelines do not provide specific recommendations for PCSK-9 inhibitors in this population.

---

### R177
QUESTION:
An adult with CKD has persistent invisible haematuria. What follow-up does NICE NG203 recommend?
Clarifying question: What is the patient's current eGFR in mL/min/1.73m², and has the patient had a rapid or sustained decline in eGFR?
Clinician's answer: For this patient: With proteinuria.

CONTEXT (4 items):
[C1] APPLIES TO THIS CASE: [NICE NG203 1.2.5] grade [2008, amended 2014], p.17: test with: a kidney ultrasound (GFR <30 (G4-G5))
met: age_group = adult ✓; eGFR < 30.0 mL/min/1.73m² ✓
text: Offer a renal ultrasound scan to all adults with CKD who: • have accelerated progression of CKD (see recommendation 1.3.3) • have visible or persistent invisible haematuria • have symptoms of urinary tract obstruction • have a family history of polycystic kidney disease and are older than 20 • have a GFR of less than 30 ml/min/1.73 m² (GFR category G4 or G5) • are considered by a nephrologist to need a renal biopsy.

[C2] WHY (guideline rationale): [NICE NG203 rationale, p.20] Most of the evidence showed that with eGFR decline, the risk of kidney disease progression and mortality increases, and this risk increases with the rate of eGFR decline. The committee agreed this is observed in clinical practice and any person presenting with an increase in eGFR decline would be monitored more frequently. The committee reviewed the recommendations and agreed that they are consistent with the evidence and clinical practice. They agreed to clarify monitoring by stating that repeat assessment is to be agreed with each person with or at risk of CKD. The committee agreed that the frequency of monitoring they recommended was a minimum level and that more frequent monitoring would

[C3] OTHER RETRIEVED GUIDELINE TEXT (not checked against this patient; use only as background): [NICE NG203 1.1.18, p.13] Persistent invisible haematuria, with or without proteinuria, should prompt investigation for urinary tract malignancy in appropriate age groups (see NICE's guideline on suspected cancer: recognition and referral).

[C4] OTHER RETRIEVED GUIDELINE TEXT (not checked against this patient; use only as background): [NICE NG203 1.1.19, p.13] Persistent invisible haematuria in the absence of proteinuria should be followed up annually with repeat testing for haematuria (see recommendations 1.1.17 and 1.1.18), proteinuria or albuminuria, GFR and blood pressure monitoring as long as the haematuria persists.

REFERENCE:
Investigate for urinary tract malignancy in appropriate age groups (1.1.18); the annual haematuria-only follow-up pathway does not apply.

ANSWER:
NICE NG203 recommends offering a renal ultrasound to this patient due to persistent invisible haematuria and an eGFR < 30 mL/min/1.73m². If the patient also has proteinuria, this further supports the need for a renal ultrasound as part of the follow-up.

---

### R178
QUESTION:
Per NICE NG203, how should a first eGFR result below 60 ml/min/1.73 m² in an adult who has never been tested before be confirmed?

CONTEXT (0 items):
(no context)

REFERENCE:
Repeat the test within 2 weeks to confirm it, allowing for about ±5% biological and analytical variability of serum creatinine.

ANSWER:
According to NICE NG203, a first eGFR result below 60 ml/min/1.73 m² in an adult who has never been tested before should be confirmed using a repeat test. This is to ensure the accuracy of the initial result.

---

### R179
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
Treat the flare with low-dose colchicine or glucocorticoids rather than NSAIDs (PP3.14.3), and consider starting urate-lowering therapy (PP3.14.1; symptomatic hyperuricaemia, R3.14.1).

ANSWER:
[KDIGO 2024 PP3.14.3, p.46] For the acute flare of gout, low-dose colchicine or intra-articular/oral glucocorticoids are preferable to NSAIDs. [UKKA 2023 implementation.hypoglycaemia.4] Since the patient's insulin or sulfonylurea status is unknown, if the patient is not on insulin or sulfonylureas, no dosage adjustment of metformin, pioglitazone, DPP-4i, or GLP-1 RA is necessary when starting an SGLT-2 inhibitor. However, if the patient is on insulin or sulfonylureas, the recommendation does not apply, and dosage adjustments may be needed. For uric acid-lowering therapy, [KDIGO 2024 PP3.14.1, p.46] recommends considering initiation after the first episode of gout, particularly if the serum uric acid concentration is >9 mg/dl [535 mmol/l].

---

### R180
QUESTION:
How much physical activity should a person with CKD G3 be encouraged to do, according to KDIGO 2024?

CONTEXT (11 items):
[C1] APPLIES TO THIS CASE: [KDIGO 2024 PP3.2.2.2] grade n/a, p.42: advise on: physical activity (avoid sedentary behavior)
met: applies to everyone with CKD
text: People with CKD should be advised to avoid sedentary behavior.

[C2] APPLIES TO THIS CASE: [KDIGO 2024 R3.2.2.1] grade 1D, p.42: advise on: physical activity (moderate intensity, ≥150 min/week, or as tolerated)
met: applies to everyone with CKD
text: We recommend that people with CKD be advised to undertake moderate-intensity physical activity for a cumulative duration of at least 150 minutes per week, or to a level compatible with their cardiovascular and physical tolerance (1D).

[C3] APPLIES TO THIS CASE: [KDIGO 2024 PP3.2.1] grade n/a, p.41: advise on: physical activity (compatible with cardiovascular health, tolerance, and level of frailty)
met: applies to everyone with CKD
text: Encourage people with CKD to undertake physical activity compatible with cardiovascular health, tolerance, and level of frailty; achieve an optimal body mass index (BMI); and not to use tobacco products. Referral to providers and programs (e.g., psychologists, renal dietitians or accredited nutrition providers, pharmacists, physical and occupational therapy, and smoking cessation programs) should be offered where indicated and available.

[C4] WOULD APPLY DEPENDING ON UNKNOWN FACTS: [KDIGO 2024 PP3.2.2.3] grade n/a, p.42: advise on: physical activity (intensity of physical activity (low, moderate, or vigorous) and type of exercises (aerobic vs. resistance, or both))
met: applies to everyone with CKD
text: For people at higher risk of falls, healthcare providers should provide advice on the intensity of physical activity (low, moderate, or vigorous) and the type of exercises (aerobic vs. resistance, or both).
applies only if: fall_risk = True (not known for this patient)

[C5] DOES NOT APPLY TO THIS PATIENT (a stated fact rules it out): [KDIGO 2024 PP3.2.2.5] p.42: advise on: physical activity (WHO-advised levels (>=60 minutes daily))
does not apply because: requires age_group = child, but the patient has age not stated
text: Encourage children with CKD to undertake physical activity aiming for World Health Organization (WHO)-advised levels (i.e., ≥60 minutes daily) and to achieve a healthy weight.

[C6] ASSUMPTIONS: age_group = adult (assumed: not stated; some guidance differs for children — say so if it applies)

[C7] WHY (guideline rationale): [KDIGO 2024 rationale, p.92] The Work Group concurs with all the recommendation and practice points relating to physical activity from the KDIGO 2022 Clinical Practice Guideline for Diabetes Management in Chronic Kidney Disease23 and considers that they should extend to all adults with CKD. We draw attention to the following statements:

[C8] WHY (guideline rationale): [KDIGO 2024 rationale, p.90] We also appreciate that different healthcare systems and regions will have variable access to such specialized services or teams, and thus availability may be an issue. 3.2.1 Avoiding use of tobacco products The Work Group concurs with the previous KDIGO recommendations to advise people with diabetes and CKD who use tobacco to quit using tobacco products23 and extends that advice to all people with CKD who use tobacco products to reduce the risk of associated premature mortality from CVD, as well as risk of respiratory diseases and cancer.437 Intensive nurse-led programs appear effective at supporting smoking abstinence and can be combined with pharmacological intervention (e.g., nicotine re

[C9] WHY (guideline rationale): [KDIGO 2024 rationale, p.92] BMI relates to levels of adiposity on a population scale (though imperfectly), and a BMI of over 25 kg/m2 in adults (i.e., overweight or obese) is associated with an increased risk of multiple chronic diseases including development of CKD.439,440 Such adiposityCKD associations appear to be causal.441,442 BMI can overestimate risk in people with high muscle mass,443 and risk for a given BMI may vary by ethnicity (with Asians being at higher risk of metabolic disorders at lower BMIs than Europeans).443,444 Nevertheless, it is important to provide people with CKD advice about their weight using BMI in conjunction with other information, including ethnicity, diet, comorbidity, physical activity

[C10] OTHER RETRIEVED GUIDELINE TEXT (not checked against this patient; use only as background): [KDIGO 2024 PP3.2.2.4, p.42] Physicians should consider advising/encouraging people with obesity and CKD to lose weight.

[C11] OTHER RETRIEVED GUIDELINE TEXT (not checked against this patient; use only as background): [KDIGO 2024 PP3.2.2.5, p.42] Encourage children with CKD to undertake physical activity aiming for World Health Organization (WHO)-advised levels (i.e., ≥60 minutes daily) and to achieve a healthy weight.

REFERENCE:
Encourage at least 60 minutes of physical activity daily (WHO level) and a healthy weight (PP3.2.2.5).

ANSWER:
According to KDIGO 2024, people with CKD G3 should avoid sedentary behavior [KDIGO 2024 PP3.2.2.2]. They should also be advised to undertake moderate-intensity physical activity for a cumulative duration of at least 150 minutes per week, or to a level compatible with their cardiovascular and physical tolerance [KDIGO 2024 R3.2.2.1]. If the patient has a higher risk of falls, healthcare providers should provide advice on the intensity of physical activity and the type of exercises [KDIGO 2024 PP3.2.2.3].
