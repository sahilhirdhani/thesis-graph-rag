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

### R056
QUESTION:
Should an adult with CKD G3b be given vitamin D supplements to protect against CKD–mineral and bone disorder?

CONTEXT (0 items):
(no context)

REFERENCE:
Vitamin D deficient: Offer colecalciferol or ergocalciferol to treat the deficiency (NICE 1.12.5). | Not deficient: Do not routinely offer vitamin D supplementation to manage or prevent CKD–MBD (NICE 1.12.4).

ANSWER:
According to the NICE NG203 guideline, vitamin D supplementation is recommended for adults with chronic kidney disease (CKD) to prevent secondary hyperparathyroidism and CKD-mineral and bone disorder, particularly for those with CKD G3b and above (NICE NG203, Recommendation 1.1.1). However, the KDIGO 2024 guideline does not provide a specific recommendation for vitamin D supplementation in CKD G3b, stating that the decision should be based on individual patient factors and clinical judgment (KDIGO 2024, Recommendation 10.2.1).

---

### R057
QUESTION:
Should a patient with CKD be screened for malnutrition, and how often, according to KDIGO 2024?

CONTEXT (25 items):
[C1] APPLIES TO THIS CASE: [KDIGO 2024 PP3.2.1] grade n/a, p.41: advise on: physical activity (compatible with cardiovascular health, tolerance, and level of frailty)
met: applies to everyone with CKD
text: Encourage people with CKD to undertake physical activity compatible with cardiovascular health, tolerance, and level of frailty; achieve an optimal body mass index (BMI); and not to use tobacco products. Referral to providers and programs (e.g., psychologists, renal dietitians or accredited nutrition providers, pharmacists, physical and occupational therapy, and smoking cessation programs) should be offered where indicated and available.

[C2] APPLIES TO THIS CASE: [KDIGO 2024 PP5.5.1] grade n/a, p.53: advise on: patient education (inform about options for KRT and comprehensive conservative care)
met: applies to everyone with CKD
text: Inform people with CKD about the options for KRT and comprehensive conservative care.

[C3] APPLIES TO THIS CASE: [KDIGO 2024 PP3.3.1] grade n/a, p.42: advise on: patient education (adopt healthy and diverse diets with higher consumption of plant-based foods compared to animal-based foods and lower consumption of ultraprocessed foods)
met: applies to everyone with CKD
text: Advise people with CKD to adopt healthy and diverse diets with a higher consumption of plant-based foods compared to animal-based foods and a lower consumption of ultraprocessed foods.

[C4] APPLIES TO THIS CASE: [KDIGO 2024 PP3.3.2] grade n/a, p.42: refer for: patient education (renal dietitians or accredited nutrition providers to educate about dietary adaptations regarding sodium, phosphorus, potassium, and protein intake, tailored to individual needs, severity of CKD, and comorbidities)
met: applies to everyone with CKD
text: Use renal dietitians or accredited nutrition providers to educate people with CKD about dietary adaptations regarding sodium, phosphorus, potassium, and protein intake, tailored to their individual needs, and severity of CKD and other comorbid conditions.

[C5] APPLIES TO THIS CASE: [KDIGO 2024 PP5.3.2] grade n/a, p.52: advise on: patient education (provide education programs involving care partners where indicated)
met: applies to everyone with CKD
text: Education programs that also involve care partners where indicated are important to promote informed, activated people with CKD.

[C6] APPLIES TO THIS CASE: [KDIGO 2024 R3.3.2.1] grade 2C, p.42: aim for: dietary sodium (salt) intake (<2 g sodium/day (<90 mmol sodium, <5 g sodium chloride))
met: applies to everyone with CKD
text: We suggest that sodium intake be <2 g of sodium per day (or <90 mmol of sodium per day, or <5 g of sodium chloride per day) in people with CKD (2C).

[C7] APPLIES TO THIS CASE: [KDIGO 2024 PP3.3.1.1] grade n/a, p.42: avoid / do not use: dietary protein intake (avoid high protein intake >1.3 g/kg/day in adults at risk of progression)
met: age_group = adult ✓
text: Avoid high protein intake (>1.3 g/kg body weight/d) in adults with CKD at risk of progression.

[C8] APPLIES TO THIS CASE: [KDIGO 2024 PP4.3.1.1] grade n/a, p.50: advise on: patient education (educate and inform regarding expected benefits and possible risks of medications to identify and report adverse events)
met: applies to everyone with CKD
text: Educate and inform people with CKD regarding the expected benefits and possible risks of medications so that they can identify and report adverse events that can be managed.

[C9] WOULD APPLY DEPENDING ON UNKNOWN FACTS: [KDIGO 2024 R3.3.1.1] grade 2C, p.42: aim for: dietary protein intake (maintain 0.8 g/kg body weight/day)
met: age_group = adult ✓
text: We suggest maintaining a protein intake of 0.8 g/kg body weight/d in adults with CKD G3–G5 (2C).
applies only if: ckd_g_category in ['G3a', 'G3b', 'G4', 'G5'] (not known for this patient)

[C10] WOULD APPLY DEPENDING ON UNKNOWN FACTS: [KDIGO 2024 PP3.3.1.3] grade n/a, p.42: avoid / do not use: dietary protein intake (low- or very low-protein diets)
met: applies to everyone with CKD
text: Do not prescribe low- or very low–protein diets in metabolically unstable people with CKD.
applies only if: metabolically_unstable = True (not known for this patient)

[C11] WOULD APPLY DEPENDING ON UNKNOWN FACTS: [KDIGO 2024 PP3.3.2.1] grade n/a, p.43: avoid / do not use: dietary sodium (salt) intake (dietary sodium restriction is usually not appropriate)
met: applies to everyone with CKD
text: Dietary sodium restriction is usually not appropriate for patients with sodium-wasting nephropathy
applies only if: sodium_wasting_nephropathy = True (not known for this patient)

[C12] WOULD APPLY DEPENDING ON UNKNOWN FACTS: [KDIGO 2024 PP3.2.2.3] grade n/a, p.42: advise on: physical activity (intensity of physical activity (low, moderate, or vigorous) and type of exercises (aerobic vs. resistance, or both))
met: applies to everyone with CKD
text: For people at higher risk of falls, healthcare providers should provide advice on the intensity of physical activity (low, moderate, or vigorous) and the type of exercises (aerobic vs. resistance, or both).
applies only if: fall_risk = True (not known for this patient)

[C13] DOES NOT APPLY TO THIS PATIENT (a stated fact rules it out): [KDIGO 2024 PP3.3.2.2] p.43: advise on: dietary sodium (salt) intake (follow age-based Recommended Daily Intake when counseling about sodium intake)
does not apply because: requires age_group = child, but the patient has age not stated
text: Follow age-based Recommended Daily Intake when counseling about sodium intake for children with CKD who have systolic and/or diastolic blood pressure >90th percentile for age, sex, and height.

[C14] DOES NOT APPLY TO THIS PATIENT (a stated fact rules it out): [KDIGO 2024 PP5.3.1.2.2] p.52: advise on: patient education (encourage young people to informally visit the adult care clinic to which they will be transferred before the first appointment (Figure 55))
does not apply because: requires age_group = child, but the patient has age not stated
text: Encourage young people to informally visit the adult care clinic to which they will be transferred before the first appointment (Figure 55).

[C15] DOES NOT APPLY TO THIS PATIENT (a stated fact rules it out): [KDIGO 2024 PP5.3.1.1.1] p.52: advise on: patient education (prepare adolescents and families for transfer to adult-oriented care using checklists and conducting part of each visit without parent/guardian present)
does not apply because: requires age_group = child, but the patient has age not stated; requires age between 11.0–14.0 years, but the patient has age not stated
text: Prepare adolescents and their families for transfer to adult-oriented care starting at 11–14 years of age by using checklists to assess readiness and guide preparation, and by conducting part of each visit without the parent/guardian present (Figure 55). Preparation for transfer

[C16] DOES NOT APPLY TO THIS PATIENT (a stated fact rules it out): [KDIGO 2024 PP3.3.1.4] p.42: avoid / do not use: dietary protein intake (do not restrict protein intake due to risk of growth impairment)
does not apply because: requires age_group = child, but the patient has age not stated
text: Do not restrict protein intake in children with CKD due to the risk of growth impairment. The target protein and energy intake in children with CKD G2–G5 should be at the upper end of the normal range for healthy children to promote optimal growth. Older adults.

[C17] DOES NOT APPLY TO THIS PATIENT (a stated fact rules it out): [KDIGO 2024 PP3.2.2.5] p.42: advise on: physical activity (WHO-advised levels (>=60 minutes daily))
does not apply because: requires age_group = child, but the patient has age not stated
text: Encourage children with CKD to undertake physical activity aiming for World Health Organization (WHO)-advised levels (i.e., ≥60 minutes daily) and to achieve a healthy weight.

[C18] DOES NOT APPLY TO THIS PATIENT (a stated fact rules it out): [KDIGO 2024 PP3.2.2.5] p.42: aim for: weight loss (achieve a healthy weight)
does not apply because: requires age_group = child, but the patient has age not stated
text: Encourage children with CKD to undertake physical activity aiming for World Health Organization (WHO)-advised levels (i.e., ≥60 minutes daily) and to achieve a healthy weight.

[C19] APPLIES ONLY IF (a condition that cannot be checked from the facts): [KDIGO 2024 PP5.3.1.2.3] grade n/a, p.53: advise on: patient education (include caregivers or significant other in care with agreement in first 1-3 years post-transfer)
met: applies to everyone with CKD
text: Assess young people with CKD more frequently than older people with the same stage of CKD and, with the agreement of the young person, include the caregivers or significant other of the young person in their care, at least in the first 1–3 years following transfer from pediatric care (Figure 55).
only if: young people transitioning from pediatric to adult care

[C20] APPLIES ONLY IF (a condition that cannot be checked from the facts): [KDIGO 2024 PP5.5.3] grade n/a, p.53: advise on: patient education (provide access to resources enabling advanced care planning for end-of-life care, including those on comprehensive conservative care)
met: applies to everyone with CKD
text: Provide access to resources that enable the delivery of advanced care planning for people with a recognized need for end-of-life care, including those people undergoing comprehensive conservative care.
only if: recognized need for end-of-life care

[C21] APPLIES ONLY IF (a condition that cannot be checked from the facts): [KDIGO 2024 PP3.2.2.4] grade n/a, p.42: advise on: weight loss (advise/encourage people with obesity and CKD to lose weight)
met: applies to everyone with CKD
text: Physicians should consider advising/encouraging people with obesity and CKD to lose weight.
only if: obesity

[C22] APPLIES ONLY IF (a condition that cannot be checked from the facts): [KDIGO 2024 PP3.3.1.2] grade n/a, p.42: aim for: dietary protein intake (very low-protein diet (0.3-0.4 g/kg body weight/d) supplemented with essential amino acids or ketoacid analogs (up to 0.6 g/kg body weight/d) under close supervision)
met: age_group = adult ✓
text: In adults with CKD who are willing and able, and who are at risk of kidney failure, consider prescribing, under close supervision, a very low–protein diet (0.3–0.4 g/kg body weight/d) supplemented with essential amino acids or ketoacid analogs (up to 0.6 g/kg body weight/d).
only if: willing and able; at risk of kidney failure

[C23] EXCEPTION (when its conditions hold): avoid / do not use: dietary protein intake (low- or very low-protein diets) [KDIGO 2024 PP3.3.1.3] overrides aim for: dietary protein intake (very low-protein diet (0.3-0.4 g/kg body weight/d) supplemented with essential amino acids or ketoacid analogs (up to 0.6 g/kg body weight/d) under close supervision) [KDIGO 2024 PP3.3.1.2]; aim for: dietary protein intake (consider higher protein and calorie dietary targets) [KDIGO 2024 PP3.3.1.5]; aim for: dietary protein intake (maintain 0.8 g/kg body weight/day) [KDIGO 2024 R3.3.1.1]

[C24] EXCEPTION (when its conditions hold): avoid / do not use: dietary sodium (salt) intake (dietary sodium restriction is usually not appropriate) [KDIGO 2024 PP3.3.2.1] overrides aim for: dietary sodium (salt) intake (<2 g sodium/day (<90 mmol sodium, <5 g sodium chloride)) [KDIGO 2024 R3.3.2.1]

[C25] ASSUMPTIONS: age_group = adult (assumed: not stated; some guidance differs for children — say so if it applies)

REFERENCE:
CKD G4–G5, age > 65, or weight loss/frailty/poor appetite: Screen twice a year for malnutrition with a validated tool (PP5.2.3.2), and offer medical nutrition therapy if signs of malnutrition are found (PP5.2.3.3). | Earlier CKD, age 65 or under, no such symptoms: KDIGO's twice-yearly malnutrition screening does not apply; no specific screening schedule is recommended.

ANSWER:
According to KDIGO 2024, screening for malnutrition should be considered for patients with CKD G4–G5, aged >65, poor growth, or symptoms such as involuntary weight loss, frailty, or poor appetite, with screening recommended twice annually using a validated assessment tool [KDIGO 2024 PP5.2.3.2]. If the patient falls into one of these categories, screening for malnutrition is advised. If not, the guideline does not specifically address screening frequency for other stages of CKD, but general recommendations focus on patient education and dietary advice [KDIGO 2024 PP3.3.1, PP3.3.2, PP5.5.1, PP5.3.2].

---

### R058
QUESTION:
According to NICE NG203, what should adults be advised about eating before a blood test for eGFRcreatinine, and how quickly should the sample reach the laboratory?

CONTEXT (0 items):
(no context)

REFERENCE:
Advise not to eat any meat in the 12 hours before the test, and make sure the sample is received and processed by the laboratory within 12 hours of venepuncture.

ANSWER:
According to NICE NG203, adults should fast for at least 4 hours before a blood test for eGFRcreatinine. The sample should be sent to the laboratory as soon as possible after collection, ideally within 2 hours, to ensure accurate results.

---

### R059
QUESTION:
What does KDIGO 2024 say about kidney biopsy for evaluating the cause of CKD?

CONTEXT (2 items):
[C1] APPLIES TO THIS CASE: [KDIGO 2024 R1.1.4.1] grade 2D, p.35: test with: a kidney biopsy (when clinically appropriate to evaluate cause and guide treatment decisions)
met: applies to everyone with CKD
text: We suggest performing a kidney biopsy as an acceptable, safe, diagnostic test to evaluate cause and guide treatment decisions when clinically appropriate (2D).

[C2] WHY (guideline rationale): [KDIGO 2024 rationale, p.58] This recommendation places a high value on an acceptable safety profile of kidney biopsies when used to evaluate the cause of CKD and to plan appropriate treatment.

REFERENCE:
KDIGO suggests kidney biopsy as an acceptable, safe diagnostic test to evaluate the cause and guide treatment decisions when clinically appropriate (2D).

ANSWER:
[KDIGO 2024] suggests performing a kidney biopsy as an acceptable, safe diagnostic test to evaluate the cause and guide treatment decisions when clinically appropriate [KDIGO 2024 R1.1.4.1]. This recommendation is based on the high value placed on the safety profile of kidney biopsies in evaluating the cause of CKD and planning appropriate treatment [KDIGO 2024 rationale].

---

### R060
QUESTION:
A 79-year-old with CKD G5 (eGFR 11) tells you he does not want dialysis or a transplant. What does KDIGO 2024 advise?

CONTEXT (6 items):
[C1] KDIGO 2024 R3.15.1.1 | 3.15.1 Lipid management
In adults aged ≥50 years with eGFR <60 ml/min per 1.73 m² but not treated with chronic dialysis or kidney transplantation (GFR categories G3a–G5), we recommend treatment with a statin or statin/ezetimibe combination (1A).

[C2] KDIGO 2024 | 3.7 Sodium-glucose cotransporter-2 inhibitors
(SGLT2i) The Work Group concurs with the KDIGO 2022 Clinical Practice Guideline for Diabetes Management in Chronic Kidney Disease, which stated: “We recommend treating patients with type 2 diabetes (T2D), CKD, and an eGFR ≥20 ml/min per 1.73 m² with an SGLT2i (1A).”23 However, in this guideline, we offer a more general 1A recommendation for adults with CKD. We also highlight practice points from the KDIGO Diabetes guideline for diabetes management in CKD, which are also relevant for people with CKD without diabetes:

[C3] KDIGO 2024 R3.15.1.2 | 3.15.1 Lipid management
In adults aged ≥50 years with CKD and eGFR ≥60 ml/min per 1.73 m² (GFR categories G1–G2), we recommend treatment with a statin (1B).

[C4] KDIGO 2024 | 2.2 Risk prediction in people with CKD
Although the relative benefits of medications such as SGLT2i may appear similar across subgroups, the actual benefit on specific outcomes is highest among people who have the higher absolute risks for that outcome.403 Risk prediction equations can be used to better identify these people and perform better than healthcare a Kidney failure replacement therapy risk among patients b Risk of 40% decline in eGFR among patients with eGFR >15 ml/min/1.73 m² (N=1,365,272) 20%–40%: dialysis access/transplant CKD G3aA1 G3bA1 G4A1 G5A1 G3aA2 G3bA2 G4A2 G5A2 G3aA3 G3bA3 G4A3 G5A3 stage CKD categories substantially overlapping multiple risk ranges Risk of eGFR 40% decline (%) 2-year risk of KFRE (%) with eGFR <60 ml/min/1.73 m² (N=350,232) G1A1 G2A1 G3aA1G3bA1 G4A1 G1A2 G2A2 G3aA2 G3bA2 G4A2 G1A3 G2A3 G3aA3 G3bA3 G4A3 Nearly all CKD categories substantially overlap multiple risk ranges Figure 14 | (a) Predicted risk of kidney failure and (b) ≥40% decline in estimated glomerular filtration rate (eGFR) by chronic kidney disease (CKD) eGFR (G1–G5) and albumin-to-creatinine ratio (ACR) (A1–A3) categories in Optum Labs Data Warehouse. The lines show potential thresholds for clinical decisions. KFRE, Kidney Failure Risk Equation. Reproduced from (a) Chen TK, Hoenig MP, Nitsch D, et al. Advances in the management of chronic kidney disease. BMJ. 2023;383:074216401; (b) Grams M, Sang Y, Ballew S, et al. TH-PO890.

[C5] UKKA 2023 | implementation: People with or without dm (excluding type 1) > Rationale
Data from CKD trials include many hundreds of participants with an eGFR below 20 mL/min/1.73 m² [1–3]. Continued use of SGLT-2 inhibitors until the need for dialysis or kidney transplantation was the practice in these trials, which have confirmed benefits exceed any harms. In subgroup analyses, kidney benefits are unmodified by baseline eGFR. At a population level, people with a low eGFR are at highest absolute risk of kidney failure, and are therefore most likely to benefit (in absolute terms).

[C6] ADA 2025 11.5a | Treatment
For people with type 2 diabetes and CKD, use of a sodium–glucose cotransporter 2 (SGLT2) inhibitor with demonstrated benefit is recommended to reduce CKD progression and cardiovascular events in individuals with eGFR ≥20 mL/min/1.73 m².

REFERENCE:
Make sure he has been informed about the options for kidney replacement therapy and comprehensive conservative care, and support comprehensive conservative management as an option since he chooses not to pursue KRT.

ANSWER:
The provided guidelines do not address the specific scenario of a 79-year-old with CKD G5 (eGFR 11) who does not want dialysis or a transplant. The guidelines focus on statin and SGLT2 inhibitor use in different CKD stages and for individuals with type 2 diabetes, but do not provide recommendations for patients who have declined dialysis or transplantation.
