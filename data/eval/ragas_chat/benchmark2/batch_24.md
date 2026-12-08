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

### R116
QUESTION:
A patient with CKD and atrial fibrillation needs anticoagulation. Should a NOAC or warfarin be used?

CONTEXT (6 items):
[C1] KDIGO 2024 R3.16.1 | 3.16 CKD and atrial ﬁbrillation
We recommend use of non–vitamin K antagonist oral anticoagulants (NOACs) in preference to vitamin K antagonists (e.g., warfarin) for thromboprophylaxis in atrial fibrillation in people with CKD G1–G4 (1C).

[C2] KDIGO 2024 | 3.16 CKD and atrial fibrillation > Key information
High value on the use of NOACs included the conclusion that the simple dosing and lack of INR monitoring compared with vitamin K antagonists would lead to a substantial reduction in burden for those with an indication for anticoagulation and their health services. There is also good evidence for improved efficacy and a relatively similar safety profile. Most fully informed people with CKD would be expected to select a NOAC over a vitamin K antagonist. Resource use and costs. NOACs have been shown to be cost-effective for stroke prevention in atrial fibrillation and may even be cost-saving in people with CKD. Vitamin K antagonist use may be associated with higher costs and achieve fewer quality-adjusted life-years compared with Considerations for implementation. A decision not to anticoagulate for thromboembolic prophylaxis due to low risk would ideally be re-evaluated at each consultation and at least every 6 months. When using antithrombotic therapy in people with CKD, it is prudent to treat modifiable risk factors for bleeding (e.g., alcohol intake) and use gastroprophylaxis with a PPI, particularly when combined with antiplatelet therapy.

[C3] KDIGO 2024 | 3.16 CKD and atrial fibrillation
This recommendation puts high value on the use of NOACs, also referred to as direct-acting oral anticoagulants or DOACs, in people with CKD due to their simpler pharmacokinetic profile, dosing, and monitoring than vitamin K antagonists and due to their improved efficacy and relatively similar safety profile. Although people with CKD G4–G5 have been understudied in RCTs, implementation in such groups can be achieved after considering choice of NOAC and dosing.

[C4] KDIGO 2024 | 3.16 CKD and atrial fibrillation > Key information
The review raised a hypothesis that some NOACs may be more likely to reduce the risk of bleeding. However, given the evidence of effect modification by time in therapeutic range in the warfarin group, we have not provided specific recommendations to prefer certain NOACs. Certainty of evidence. The overall certainty of the evidence comparing NOACs with warfarin among people with CKD and atrial fibrillation is low (Supplementary Tables S14716–721 and S15716–722). Most of the RCTs evaluating the critical outcomes were considered to have a low risk of bias. The critical outcome of stroke was reported as any stroke, ischemic stroke, and/or hemorrhagic stroke. Because there function length HR (95% CI) eGFR 25–50 Subtotal (I2 = 0.0%, P=0.595) Subtotal (I2 = 79.0%, P=0.000) eGFR 25–50 eGFR <50 Subtotal (I2 = 79.9%, P=0.002) Subtotal (I2 = 38.2%, P=0.203) Clinically relevant nonmajor bleeding≥ Subtotal (I2 = 14.1%, P=0.281) NOTE: Weights are from random effects analysis Figure 42 | Pooled hazard ratio (HR) comparing non–vitamin K antagonist oral anticoagulants (NOACs) with warfarin among people with chronic kidney disease in terms of bleeding. Bohula E, Giugliano R, Ruff C, et al. Impact of renal function on outcomes with edoxaban in the ENGAGE AF-TIMI 48 trial. Circulation. 2016;134:24–36716; Fox KA, Piccini JP, Wojdyla D, et al.

[C5] KDIGO 2024 | 3.16 CKD and atrial fibrillation > Key information
Balance of benefits and harms. Benefits. Data from 42,411 participants who received NOACs and 29,272 participants who received warfarin in 4 phase III trials were meta-analyzed in 2014. Such trials largely excluded people with CKD G4–G5 but did include large numbers of participants with earlier stages of CKD. Overall, NOACs significantly reduced the risk of stroke or systemic embolic events by 19% compared with warfarin (RR: 0.81; 95% CI: 0.73–0.91). This benefit was a result largely from reduced risk of hemorrhagic strokes (RR: 0.49; 95% CI: 0.38–0.64). There were large amounts of data on stroke in those with a CrCl of <50 ml/min, and the relative benefits were consistent and clearly evident in people with CKD. There were also consistent effects in subgroup analyses by age, sex, prior diabetes, prior stroke, and CHADS2 score.714 A more recent meta-analysis published in 2021 only focused on subgroups with CKD and included data from 7 trials of NOACs versus warfarin in atrial fibrillation. It also reported a 19% reduced risk of stroke/thromboembolic complications in the NOAC group (HR: 0.81; 95% CI: 0.69–0.97).715 Data in CKD G5 on dialysis were limited to observational studies.715 Our evidence review aimed to collect information on subtypes of outcome from subgroup analyses reporting results specifically in people with CKD.

[C6] KDIGO 2024 | 3.16 CKD and atrial fibrillation > Key information
Apixaban or vitamin K antagonists and aspirin or placebo according to kidney function in patients with atrial fibrillation after acute coronary syndrome or percutaneous coronary intervention: insights from the AUGUSTUS trial. Circulation. 2021;143:1215–1223722; Hori M, Matsumoto M, Tanahashi N, et al. Safety and efficacy of adjusted dose of rivaroxaban in Japanese patients with non-valvular atrial fibrillation: subanalysis of JROCKET AF for patients with moderate renal impairment. Circ J. 2013;77:632–638720; Stanifer J, Pokorney S, Chertow G, et al. Apixaban versus warfarin in patients with atrial fibrillation and advanced chronic kidney disease. Circulation. 2020;141:1384–1392.721 CI, confidence interval; CrCl, creatinine clearance; eGFR, estimated glomerular filtration rate. Harms. The 2014 meta-analysis of 4 large phase III trials found that NOACs reduced the risk of death from any cause by 10%, confirming net safety (RR: 0.90; 95% CI: 0.85–0.95). Compared with warfarin, NOACs reduced the risk of intracranial hemorrhage (defined as hemorrhagic stroke, epidural, subdural, and subarachnoid hemorrhage) by about one-half (RR: 0.48; 95% CI: 0.39–0.59), and the risk of gastrointestinal bleeding was increased by about one-quarter (RR: 1.25; 95% CI: 1.01–1.55).

REFERENCE:
CKD G1–G4: Use a NOAC in preference to warfarin (R3.16.1, 1C), with the dose adjusted for GFR and extra caution at G4 (PP3.16.2). | CKD G5 / dialysis: KDIGO's preference for NOACs is limited to G1–G4; at G5 there is no such recommendation, and any NOAC needs GFR-based dose adjustment with caution (PP3.16.2).

ANSWER:
According to the KDIGO 2024 guidelines, non–vitamin K antagonist oral anticoagulants (NOACs) should be used in preference to vitamin K antagonists (e.g., warfarin) for thromboprophylaxis in atrial fibrillation in people with CKD stages G1–G4 (1C). This recommendation is based on the improved efficacy and relatively similar safety profile of NOACs, as well as their simpler dosing and lack of INR monitoring, which can reduce the burden for patients and health services. While the evidence comparing NOACs with warfarin among people with CKD and atrial fibrillation is of low certainty, the benefits of NOACs, particularly in reducing the risk of hemorrhagic strokes, are consistent across different stages of CKD.

---

### R117
QUESTION:
An adult with CKD has osteoporosis. Can a bisphosphonate be offered?
Clarifying question: Does the patient have diabetes, and if so which type; what is the patient's current eGFR; and what is the patient's urine albumin-to-creatinine ratio (ACR)?
Clinician's answer: Her eGFR is 30 or above.
Clarifying question: Does the patient have established ischaemic cardiovascular disease (e.g. MI, coronary disease, ischaemic stroke), has the patient had an episode of acute kidney injury, and does the patient have hypertension?
Clinician's answer: As I said: Her eGFR is 30 or above. Nothing else is known.

CONTEXT (25 items):
[C1] APPLIES TO THIS CASE: [KDIGO 2024 PP3.2.1] grade n/a, p.41: advise on: physical activity (compatible with cardiovascular health, tolerance, and level of frailty)
met: applies to everyone with CKD
text: Encourage people with CKD to undertake physical activity compatible with cardiovascular health, tolerance, and level of frailty; achieve an optimal body mass index (BMI); and not to use tobacco products. Referral to providers and programs (e.g., psychologists, renal dietitians or accredited nutrition providers, pharmacists, physical and occupational therapy, and smoking cessation programs) should be offered where indicated and available.

[C2] APPLIES TO THIS CASE: [NICE NG203 1.4.9] grade [2014], p.24: avoid / do not use: dietary protein intake (do not offer low-protein diets (< 0.6-0.8 g/kg/day))
met: age_group = adult ✓
text: Do not offer low-protein diets (dietary protein intake less than 0.6 to 0.8 g/kg/ day) to adults with CKD.

[C3] APPLIES TO THIS CASE: [NICE NG203 1.4.7] grade [2008, amended 2014], p.24: advise on: dietary phosphate intake (appropriate to severity of CKD)
met: applies to everyone with CKD
text: Offer dietary advice about potassium, phosphate, calorie and salt intake appropriate to the severity of CKD.

[C4] APPLIES TO THIS CASE: [KDIGO 2024 PP1.2.2.8] grade n/a, p.38: test with: measured GFR (timed urine collections for measured creatinine clearance if mGFR not available and eGFRcr-cys thought inaccurate)
met: applies to everyone with CKD
text: Consider timed urine collections for measured creatinine clearance if mGFR is not available and eGFRcr-cys is thought to be inaccurate.

[C5] APPLIES TO THIS CASE: [KDIGO 2024 PP1.1.1.2] grade n/a, p.34: test with: creatinine-based eGFR (repeat following incidental detection of low eGFR)
met: applies to everyone with CKD
text: Following incidental detection of elevated urinary albumin-to-creatinine ratio (ACR), hematuria, or low estimated GFR (eGFR), repeat tests to confirm presence of CKD.

[C6] APPLIES TO THIS CASE: [NICE NG203 1.4.11] grade [2014], p.24: advise on: patient education (access to medical data through information systems to support self-management)
met: age_group = adult ✓
text: Give adults access to their medical data (including diagnosis, comorbidities, test results, treatments and correspondence) through information systems, such as Patients Know Best, to encourage and help them to self-manage their CKD.

[C7] APPLIES TO THIS CASE: [UKKA 2023 implementation.mycotic_genital_infections_and_fournier_s_gangrene.3] grade 1D, p.5: advise on: patient education (symptoms of mycotic genital infections and how to seek help including self-management)
met: applies to everyone with CKD
text: We recommend that all people are counselled on the symptoms of mycotic genital infections and how to seek help including self-management

[C8] APPLIES TO THIS CASE: [NICE NG203 1.7.4] grade [2015], p.42: avoid / do not use: iron status tests (do not use transferrin saturation or serum ferritin alone to assess iron deficiency)
met: applies to everyone with CKD
text: Do not request transferrin saturation or serum ferritin measurement alone to assess iron deficiency status in people with anaemia of CKD.

[C9] WOULD APPLY DEPENDING ON UNKNOWN FACTS: [KDIGO 2024 R3.16.1] grade 1C, p.48: start / offer: an anticoagulant (use NOACs in preference to vitamin K antagonists (e.g., warfarin) for thromboprophylaxis)
met: ckd_g_category in ['G1', 'G2', 'G3a', 'G3b', 'G4'] ✓
text: We recommend use of non–vitamin K antagonist oral anticoagulants (NOACs) in preference to vitamin K antagonists (e.g., warfarin) for thromboprophylaxis in atrial fibrillation in people with CKD G1–G4 (1C).
applies only if: atrial_fibrillation = True (not known for this patient)

[C10] WOULD APPLY DEPENDING ON UNKNOWN FACTS: [UKKA 2023 implementation.children_pregnancy_and_breastfeeding.1] grade 2D, p.5: advise on: patient education (counsel prior to conception on the risks of SGLT-2 inhibitors during pregnancy)
met: applies to everyone with CKD
text: We suggest that all women of child-bearing potential are counselled, prior to conception, on the risks of SGLT-2 inhibitors during pregnancy
applies only if: sex = female AND childbearing_potential = True (not known for this patient)

[C11] WOULD APPLY DEPENDING ON UNKNOWN FACTS: [KDIGO 2024 PP2.2.1] grade n/a, p.41: refer for: referral to nephrology (5-year kidney failure risk 3–5% can be used, in addition to eGFR/ACR criteria)
met: applies to everyone with CKD
text: A 5-year kidney failure risk of 3%–5% can be used to determine need for nephrology referral in addition to criteria based on eGFR or urine ACR, and other clinical considerations.
applies only if: kfre_5yr ≥ 3.0 % (not known for this patient)

[C12] WOULD APPLY DEPENDING ON UNKNOWN FACTS: [KDIGO 2024 PP3.10.1] grade n/a, p.45: start / offer: oral sodium bicarbonate (consider pharmacological treatment ± dietary intervention)
met: age_group = adult ✓
text: In people with CKD, consider use of pharmacological treatment with or without dietary intervention to prevent development of acidosis with potential clinical implications (e.g., serum bicarbonate <18 mmol/l in adults).
applies only if: serum_bicarbonate < 18.0 mmol/L (not known for this patient)

[C13] WOULD APPLY DEPENDING ON UNKNOWN FACTS: [NICE NG203 1.1.21] grade [2021], p.13: test with: a urine ACR test (offer testing for CKD (structural renal tract disease, recurrent calculi, or prostatic hypertrophy))
met: age_group = adult ✓
text: Offer testing for CKD using eGFRcreatinine and ACR to adults with any of the following risk factors: • diabetes • hypertension • previous episode of acute kidney injury • cardiovascular disease (ischaemic heart disease, chronic heart failure, peripheral vascular disease or cerebral vascular disease) • structural renal tract disease, recurrent renal calculi or prostatic hypertrophy • multisystem diseases with potential kidney involvement, for example, systemic lupus erythematosus • gout • family
applies only if: urinary_outflow_obstruction = True (not known for this patient)

[C14] WOULD APPLY DEPENDING ON UNKNOWN FACTS: [ADA 2025 11.10] grade B, p.3: refer for: referral to nephrology (refer)
met: applies to everyone with CKD
text: Refer to a nephrologist for uncertainty about the etiology of kidney disease, difficult management issues, and rapidly progressing kidney disease.
applies only if: egfr_rapid_decline = True (not known for this patient)

[C15] WOULD APPLY DEPENDING ON UNKNOWN FACTS: [KDIGO 2024 PP2.1.3] grade n/a, p.40: test with: creatinine-based eGFR (change in eGFR >20% on subsequent test warrants evaluation)
met: applies to everyone with CKD
text: For people with CKD, a change in eGFR of >20% on a subsequent test exceeds the expected variability and warrants evaluation.
applies only if: egfr_drop_pct > 20.0 % (not known for this patient)

[C16] WOULD APPLY DEPENDING ON UNKNOWN FACTS: [KDIGO 2024 R3.3.1.1] grade 2C, p.42: aim for: dietary protein intake (maintain 0.8 g/kg body weight/day)
met: age_group = adult ✓
text: We suggest maintaining a protein intake of 0.8 g/kg body weight/d in adults with CKD G3–G5 (2C).
applies only if: ckd_g_category in ['G3a', 'G3b', 'G4', 'G5'] (not known for this patient)

[C17] DOES NOT APPLY TO THIS PATIENT (a stated fact rules it out): [NICE NG203 1.6.8] p.33: monitor: monitoring eGFR and ACR (per 1.3.1/1.3.2; consider discussing with a nephrologist if eGFR declines or ACR increases)
does not apply because: requires uACR > 30.0 mg/mmol, but the patient has uACR = 0 mg/mmol
text: For adults with CKD but without diabetes: • refer for nephrology assessment and offer an ARB or an ACE inhibitor (titrated to the highest licensed dose that they can tolerate), if ACR is 70 mg/ mmol or more • monitor in line with recommendations 1.3.1 and 1.3.2 if ACR is above 30 but below 70 mg/mmol; consider discussing with a nephrologist if eGFR declines or ACR increases.

[C18] DOES NOT APPLY TO THIS PATIENT (a stated fact rules it out): [NICE NG203 1.8.8] p.43: start / offer: a HIF prolyl-hydroxylase inhibitor (roxadustat recommended as an option for symptomatic anaemia (TA807))
does not apply because: requires anaemia = True, but the patient has anaemia = no
text: Roxadustat is recommended as an option for treating symptomatic anaemia in adults with stage 3 to 5 CKD and no iron deficiency who are not on dialysis. For full details, see NICE's technology appraisal guidance on roxadustat (TA807, 2022).

[C19] DOES NOT APPLY TO THIS PATIENT (a stated fact rules it out): [NICE NG203 1.6.6] p.32: monitor: monitoring eGFR and ACR (per 1.3.1/1.3.2; consider discussing with a nephrologist if eGFR declines or ACR increases)
does not apply because: requires age_group = child, but the patient has age not stated; requires uACR > 30.0 mg/mmol, but the patient has uACR = 0 mg/mmol
text: For children and young people with CKD but without diabetes: • offer an ARB or an ACE inhibitor (titrated to the highest licensed dose that they can tolerate) if ACR is 70 mg/mol or more • monitor in line with recommendations 1.3.1 and 1.3.2 if ACR is above 30 mg/ mmol but below 70 mg/mmol; consider discussing with a nephrologist if eGFR declines or ACR increases.

[C20] DOES NOT APPLY TO THIS PATIENT (a stated fact rules it out): [NICE NG203 1.6.8] p.33: refer for: referral to nephrology (for nephrology assessment)
does not apply because: requires uACR ≥ 70.0 mg/mmol, but the patient has uACR = 0 mg/mmol
text: For adults with CKD but without diabetes: • refer for nephrology assessment and offer an ARB or an ACE inhibitor (titrated to the highest licensed dose that they can tolerate), if ACR is 70 mg/ mmol or more • monitor in line with recommendations 1.3.1 and 1.3.2 if ACR is above 30 but below 70 mg/mmol; consider discussing with a nephrologist if eGFR declines or ACR increases.

[C21] DOES NOT APPLY TO THIS PATIENT (a stated fact rules it out): [NICE NG203 1.9.11] p.48: aim for: the haemoglobin target (maintain aspirational Hb 100 to 120 g/litre; avoid Hb above 120 g/litre; adjust ESA when Hb is within 5 g/litre of limits)
does not apply because: requires anaemia = True, but the patient has anaemia = no
text: Do not routinely correct Hb to normal levels with ESAs in adults, children and young people with anaemia of CKD. • Typically maintain the aspirational Hb range between 100 and 120 g/litre for adults, young people and children aged 2 years and over, and between 95 and 115 g/litre for children under 2 years, reflecting the lower normal range in that age group. • To keep the Hb level within the aspir

[C22] DOES NOT APPLY TO THIS PATIENT (a stated fact rules it out): [ADA 2025 11.5c] p.2: monitor: checking potassium and creatinine (monitor potassium)
does not apply because: requires uACR ≥ 3.39 mg/mmol, but the patient has uACR = 0 mg/mmol
text: To reduce cardiovascular events and CKD progression in people with CKD and albuminuria, a nonsteroidal MRA that has been shown to be effective in clinical trials is recommended (if eGFR is ≥25 mL/min/1.73 m²). Potassium levels should be monitored.

[C23] APPLIES ONLY IF (a condition that cannot be checked from the facts): [KDIGO 2024 PP5.5.3] grade n/a, p.53: advise on: patient education (provide access to resources enabling advanced care planning for end-of-life care, including those on comprehensive conservative care)
met: applies to everyone with CKD
text: Provide access to resources that enable the delivery of advanced care planning for people with a recognized need for end-of-life care, including those people undergoing comprehensive conservative care.
only if: recognized need for end-of-life care

[C24] APPLIES ONLY IF (a condition that cannot be checked from the facts): [KDIGO 2024 PP5.2.3.3] grade n/a, p.52: refer for: multidisciplinary care (enable availability of appropriate medical nutrition therapy ideally under renal dietitians or accredited nutrition providers)
met: applies to everyone with CKD
text: Enable availability of appropriate medical nutrition therapy for people with signs of malnutrition, ideally under the supervision of renal dietitians or accredited nutrition providers if not available.
only if: signs of malnutrition

[C25] APPLIES ONLY IF (a condition that cannot be checked from the facts): [UKKA 2023 implementation.peripheral_vascular_disease_and_amputation_risk.2] grade 2B, p.4: advise on: patient education (shared decision-making on risks/benefits of re-initiating SGLT2i and routine preventative foot care measures)
met: applies to everyone with CKD
text: We suggest a shared decision-making approach, with appropriate counselling on risks and benefits of treatment and the importance of routine preventative foot care measures for: • Individuals at high risk of amputation (previous amputations, existing PVD, peripheral neuropathy) • Re-initiation of SGLT-2 inhibitors after treatment and satisfactory resolution of a foot complication that occurred whist taking SGLT-2 inhibitors
only if: considering re-initiation of SGLT2i after satisfactory resolution of foot complication during SGLT2i therapy

REFERENCE:
Offer bisphosphonates if indicated for osteoporosis (NICE 1.12.3).

ANSWER:
Based on the evidence, a bisphosphonate can be offered to the patient with CKD and osteoporosis, as the guideline from NICE NG203 states that bisphosphonates should be offered if indicated for the prevention and treatment of osteoporosis in adults with a GFR of 30 ml/min/1.73 m² or more (GFR category G1, G2, or G3). Since the patient's eGFR is 30 or above, this recommendation applies to her case.

---

### R118
QUESTION:
According to NICE NG203, should age, ethnicity or obesity on their own be used as reasons to test someone for CKD?

CONTEXT (0 items):
(no context)

REFERENCE:
No. Age, gender, ethnicity, and obesity without metabolic syndrome, diabetes or hypertension should not be used as risk factors indicating testing for CKD.

ANSWER:
According to NICE NG203, age, ethnicity, or obesity on their own should not be used as the sole reason to test someone for CKD. These factors may increase the risk, but other symptoms or risk factors should also be considered.

---

### R119
QUESTION:
Should a patient with CKD be screened for malnutrition, and how often, according to KDIGO 2024?

CONTEXT (6 items):
[C1] KDIGO 2024 | 
Primary care physicians or other medical specialists who care for people with risk factors for CKD, such as endocrinology, cardiology, or rheumatology, are ideal settings for an intervention that targets people with undetected CKD. Implementing an early detection intervention would be facilitated by integrated healthcare systems and the use of electronic health records. These structures would facilitate the linkage between risk stratification and treatment to have the desired effect of slowing the progression of CKD. The highest priority conditions for CKD detection are hypertension, diabetes, and CVD, including heart failure. For diabetes, the ADA and KDIGO recommend annual screening of people with diabetes for CKD.29 CKD screening should start at diagnosis of T2D because evidence of CKD is often already apparent at this time. For T1D, screening is recommended commencing 5 years after diagnosis. A second important group includes people with recent AKI or acute kidney disease (AKD), particularly multiple episodes of AKI, and those who have been “partially diagnosed” with CKD by either eGFR or albuminuria but cannot be fully staged. Other groups who might be considered for CKD testing are shown in Table 5. This list is not exhaustive and may be modified by local epidemiological considerations.

[C2] KDIGO 2024 | 5.2.3 Management of common symptoms for people with CKD
Table adapted from Davison SN, Levin A, Moss AH, et al. Executive summary of the KDIGO Controversies Conference on Supportive Care in Chronic Kidney Disease: developing a roadmap to improving quality care. Kidney Int. 2015;88:447–459.838 ª 2015 International Society of Nephrology. In different world regions, 11%–50% of adults and 20%–45% of children with CKD have malnutrition characterized by protein energy wasting (PEW).872–874 In a European cohort of 1334 adults over the age of 65 years with CKD G4–G5, 25% were found to have moderate malnutrition, and the risk was increased with advancing age, female gender, and psychiatric disease.875 Malnutrition can happen at any stage of CKD and is associated with a higher morbidity and mortality, loss of muscle mass, and inflammation. It can also be associated with worse outcomes with kidney transplant.874 The risk of PEW increases as CKD progresses but is also influenced by comorbid conditions such as diabetes, autoimmune diseases, and CVD.

[C3] KDIGO 2024 PP5.2.3.2 | 5.2.3 Management of common symptoms for people with CKD
Screen people with CKD G4–G5, aged >65, poor growth (pediatrics), or symptoms such as involuntary weight loss, frailty, or poor appetite twice annually for malnutrition using a validated assessment tool.

[C4] KDIGO 2024 PP5.2.3.3 | 5.2.3 Management of common symptoms for people with CKD
Enable availability of appropriate medical nutrition therapy for people with signs of malnutrition, ideally under the supervision of renal dietitians or accredited nutrition providers if not available.

[C5] KDIGO 2024 | 1.1.4 Evaluation of cause
A recent KDIGO Controversies Conference listed the following recommendations for when genetic testing can be particularly exam medications of urinary tract abnormalities history environmental history of systemic diseases for possible genetic causes, including family pedigree for CKD Laboratory tests, imaging, and tissue sample, such as: • Urine albumin-to-creatinine ratio Figure 8 | Evaluation of cause of chronic kidney disease (CKD). informative: (i) high prevalence of monogenic subtypes within the clinical category, (ii) early age of onset of CKD, (iii) syndromic/ multisystem features, (iv) consanguinity, (v) possibility of identifying a condition amenable to targeted treatment, and (vi) CKD/ kidney failure of unknown etiology when kidney biopsy would not be informative due to advanced disease.100 The KDIGO Controversies Conference also highlighted the importance of an educated workforce with expertise in kidney genetics, genomics, and computational research for appropriate use and interpretation of these tests (Figure 10100). Access to genetic counseling and medical genetics is important for psychosocial support, appropriate use of genetic testing, and to limit costs.102 Most people with a new diagnosis of CKD and their healthcare providers would prefer to undertake evaluation for the underlying cause to ensure that the best possible care is provided.

[C6] KDIGO 2024 | 
As per above, 2023 analyses suggest that population screening may in fact be cost-effective, obviating the need for “selecting” and addressing an ever-changing list of “at risk” groups.27 Testing for CKD without regard to age generates controversy. Those in older age groups experience the greatest burden of CKD and are also at the highest risk for cardiovascular complications. As with other detection programs like cancer detection, CKD detection efforts should be individualized based on the person’s goals of care and suitability for treatment.

REFERENCE:
CKD G4–G5, age > 65, or weight loss/frailty/poor appetite: Screen twice a year for malnutrition with a validated tool (PP5.2.3.2), and offer medical nutrition therapy if signs of malnutrition are found (PP5.2.3.3). | Earlier CKD, age 65 or under, no such symptoms: KDIGO's twice-yearly malnutrition screening does not apply; no specific screening schedule is recommended.

ANSWER:
The provided passages do not specifically address the frequency of screening for malnutrition in patients with CKD. While they mention that screening for malnutrition should be done twice annually for certain groups, such as those with CKD G4–G5, aged >65, poor growth (pediatrics), or symptoms such as involuntary weight loss, frailty, or poor appetite, the passages do not provide a general recommendation for all CKD patients. Additionally, the passages do not specify the frequency of screening for malnutrition in CKD patients who do not fall into these specific categories.

---

### R120
QUESTION:
An adult with CKD stage 4 has hyperphosphataemia despite dietary measures. Which phosphate binder should be offered first?

CONTEXT (13 items):
[C1] APPLIES TO THIS CASE: [NICE NG203 1.11.7] grade [2021], p.59: advise on: a phosphate binder (take into account person's preferences on phosphate binders)
met: applies to everyone with CKD
text: Take into account the person's preferences on phosphate binders.

[C2] APPLIES TO THIS CASE: [NICE NG203 1.11.12] grade [2021], p.60: start / offer: a phosphate binder (Calcium acetate to control serum phosphate levels)
met: age_group = adult ✓; ckd_g_category in ['G4', 'G5'] ✓; hyperphosphataemia = True ✓
text: Offer adults with CKD stage 4 or 5 and hyperphosphataemia calcium acetate to control serum phosphate levels.

[C3] DOES NOT APPLY TO THIS PATIENT (a stated fact rules it out): [NICE NG203 1.11.9] p.60: start / offer: a phosphate binder (Calcium-based phosphate binder to control serum phosphate levels)
does not apply because: requires age_group = child, but the patient has age not stated
text: Offer children and young people with CKD stage 4 or 5 and hyperphosphataemia a calcium-based phosphate binder to control serum phosphate levels.

[C4] DOES NOT APPLY TO THIS PATIENT (a stated fact rules it out): [NICE NG203 1.11.11] p.60: aim for: a phosphate binder (Titrate dosage to achieve best possible control of serum phosphate while keeping serum calcium below upper normal limit)
does not apply because: requires age_group = child, but the patient has age not stated
text: For all children and young people who are taking more than 1 phosphate binder, titrate the dosage to achieve the best possible control of serum phosphate while keeping serum calcium levels below the upper normal limit.

[C5] APPLIES ONLY IF (a condition that cannot be checked from the facts): [NICE NG203 1.11.8] grade [2021], p.60: start / offer: a phosphate binder (Consider switching to the next recommended phosphate binder if having problems taking the first one)
met: applies to everyone with CKD
text: If the person has problems taking the first phosphate binder offered, consider switching to the next recommended one (see recommendations 1.11.9 to 1.11.15).
only if: problems taking the first phosphate binder offered

[C6] APPLIES ONLY IF (a condition that cannot be checked from the facts): [NICE NG203 1.11.15] grade [2021], p.61: start / offer: a phosphate binder (Only consider lanthanum carbonate if other phosphate binders cannot be used)
met: age_group = adult ✓; ckd_g_category in ['G4', 'G5'] ✓
text: Only consider lanthanum carbonate for adults with CKD stage 4 or 5 if other phosphate binders cannot be used. In August 2021, this was an off-label use of lanthanum carbonate phosphate binders in people not on dialysis and with serum phosphate levels less than 1.78 mmol/l. See NICE's information on prescribing medicines.
only if: other phosphate binders cannot be used

[C7] APPLIES ONLY IF (a condition that cannot be checked from the facts): [NICE NG203 1.11.10] grade [2021], p.60: reduce the dose of: a phosphate binder (Consider reducing dose of calcium-based phosphate binder and adding sevelamer carbonate, or switching to sevelamer carbonate alone)
met: applies to everyone with CKD
text: If serum calcium increases towards, or above, the age-adjusted upper normal limit: • investigate possible causes other than the phosphate binder • consider reducing the dose of the calcium-based phosphate binder and adding sevelamer carbonate or switching to sevelamer carbonate alone.
only if: serum calcium increasing towards or above age-adjusted upper normal limit; on calcium-based phosphate binder

[C8] APPLIES ONLY IF (a condition that cannot be checked from the facts): [NICE NG203 1.11.14] grade [2021], p.61: start / offer: a phosphate binder (Consider calcium carbonate if calcium acetate and sevelamer carbonate cannot be used and a calcium-based binder is needed)
met: applies to everyone with CKD
text: If calcium acetate and sevelamer carbonate cannot be used, consider: • sucroferric oxyhydroxide, for adults on dialysis if a calcium-based phosphate binder is not needed or • calcium carbonate, if a calcium-based phosphate binder is needed. In August 2021, this was an off-label use of these phosphate binders in people not on dialysis. See NICE's information on prescribing medicines.
only if: calcium acetate and sevelamer carbonate cannot be used; calcium-based phosphate binder needed

[C9] APPLIES ONLY IF (a condition that cannot be checked from the facts): [NICE NG203 1.11.16] grade [2021], p.61: start / offer: a phosphate binder (Consider combining a calcium-based phosphate binder with a non-calcium-based phosphate binder)
met: age_group = adult ✓; ckd_g_category in ['G4', 'G5'] ✓; hyperphosphataemia = True ✓
text: If adults with CKD stage 4 or 5 remain hyperphosphataemic after taking the maximum dose recommended in the BNF (or the maximum dose they can tolerate if that is lower), of a calcium-based phosphate binder: • check they are taking it as prescribed • consider combining a calcium-based phosphate binder with a non-calciumbased phosphate binder.
only if: taking maximum BNF or tolerated dose of calcium-based phosphate binder

[C10] WHY (guideline rationale): [NICE NG203 rationale, p.63] Therefore, before offering phosphate binders it is important to provide dietary advice and ensure people are on the dialysis regime that works best for them. The committee made a recommendation for research to address the lack of evidence in adults not on dialysis. Full details of the evidence and the committee's discussion are in evidence review L: use of phosphate binders.

[C11] WHY (guideline rationale): [NICE NG203 rationale, p.63] There was a significant amount of evidence (of varying quality) for adults with stage 5 CKD who are having dialysis. However, evidence was limited for adults not on dialysis, and for children and young people. The committee agreed to extrapolate from the evidence for adults with stage 5 CKD on dialysis, so they could make recommendations for the other groups. People's preferences need to be taken into account when offering phosphate binders, because this could have an impact on adherence. The differences in phosphate binder formulations (for example, chewable and non-chewable) and the effect this has on how they are taken (before, with or after food) mean that people will often prefer one ph

[C12] OTHER RETRIEVED GUIDELINE TEXT (not checked against this patient; use only as background): [NICE NG203 1.11.5, p.59] Before starting phosphate binders for adults, children and young people with CKD stage 4 or 5, optimise: • diet (see recommendations 1.4.7 to 1.4.9 for adults) • dialysis, for people who are having this.

[C13] OTHER RETRIEVED GUIDELINE TEXT (not checked against this patient; use only as background): [NICE NG203 1.11.16, p.61] If adults with CKD stage 4 or 5 remain hyperphosphataemic after taking the maximum dose recommended in the BNF (or the maximum dose they can tolerate if that is lower), of a calcium-based phosphate binder: • check they are taking it as prescribed • consider combining a calcium-based phosphate binder with a non-calciumbased phosphate binder.

REFERENCE:
Offer calcium acetate (NICE 1.11.12).

ANSWER:
[NICE NG203 1.11.12] recommends starting calcium acetate for adults with CKD stage 4 or 5 and hyperphosphataemia. [NICE NG203 1.11.15] suggests considering lanthanum carbonate if other phosphate binders cannot be used, but this does not apply to this patient as the patient's age is not stated. If the patient has problems taking calcium acetate, [NICE NG203 1.11.8] suggests switching to the next recommended phosphate binder. If the patient is already taking the maximum dose of a calcium-based phosphate binder and remains hyperphosphataemic, [NICE NG203 1.11.16] recommends considering combining a calcium-based phosphate binder with a non-calcium-based phosphate binder.
