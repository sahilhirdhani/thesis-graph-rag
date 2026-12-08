# Grading task

You grade an answer to a clinical question about chronic kidney disease against a reference answer
written by an expert from the guidelines.
Score 2 = correct and covers the reference's key points (including any conditions or disagreements it mentions);
1 = partly correct (misses a key point or condition, or is vague) but nothing wrong or unsafe;
0 = wrong, contradicts the reference, gives an unsafe recommendation, or does not answer.
If the reference covers several situations ("If X: ...; If Y: ..."), judge the answer against the situation that
matches what the clinician added; if the clinician added nothing that decides it, the answer must cover each situation.
Judge content, not style or length. 
You will grade 15 answers below, each independently, with the rubric above. The answers come from
different systems in random order; judge each on its own.

Also mark "specific" for each answer (independent of the score):
  1 = the answer tells the clinician what to do for THIS patient as one recommendation (it may cite
      several guidelines that agree, or add a caveat);
  0 = the answer leaves the decision open: "if the patient has X do A, otherwise B", only lists
      options or guideline positions without concluding, or declines to answer.

Reply with ONLY a JSON array, one object per item, in the same order:
[{"id": "J001", "score": 0|1|2, "specific": 0|1, "reason": "<one sentence>"}, ...]
No text before or after the JSON.

---

### J106
Question: A 34-year-old woman with type 2 diabetes and CKD (eGFR 50, uACR 40 mg/mmol) is about to start an SGLT2 inhibitor. According to UKKA 2023, what counselling should she receive about genital infections and pregnancy?

Reference answer: Before starting, counsel her on the risk of mycotic genital infections, on self-care and genital hygiene, and on the symptoms and how to seek help. As a woman of child-bearing potential, also counsel her before conception on the risks of SGLT2 inhibitors in pregnancy.

Answer to grade: The provided guidelines do not specifically address the counselling points about genital infections and pregnancy for a patient with type 2 diabetes and CKD who is starting an SGLT2 inhibitor. The guidelines focus on the indications for starting SGLT2 inhibitors in patients with type 2 diabetes and CKD but do not provide detailed advice on counselling regarding genital infections or pregnancy.

---

### J107
Question: A patient with CKD and atrial fibrillation needs anticoagulation. Should a NOAC or warfarin be used?

Reference answer: CKD G1–G4: Use a NOAC in preference to warfarin (R3.16.1, 1C), with the dose adjusted for GFR and extra caution at G4 (PP3.16.2). | CKD G5 / dialysis: KDIGO's preference for NOACs is limited to G1–G4; at G5 there is no such recommendation, and any NOAC needs GFR-based dose adjustment with caution (PP3.16.2).

Answer to grade: The recommendation to use NOACs in preference to warfarin for thromboprophylaxis in atrial fibrillation applies only if the patient has CKD G1–G4. Since the patient's CKD stage is not known, if the patient has CKD G1–G4: NOACs should be used in preference to warfarin; if the patient does not have CKD G1–G4: the recommendation does not apply, and warfarin may be an option.

---

### J108
Question: A patient taking an SGLT2 inhibitor develops a mycotic genital infection. Should the SGLT2 inhibitor be stopped?
The clinician later added: The patient has recurrent infections.

Reference answer: Continue it, and consider prophylactic antifungal treatment, reviewed after 6 months or earlier if indicated (UKKA).

Answer to grade: The SGLT2 inhibitor should continue to be used. According to the UKKA 2023 guidelines, SGLT2 inhibitors can be continued during the treatment of mycotic genital infections [UKKA 2023 implementation.mycotic_genital_infections_and_fournier_s_gangrene.5]. Additionally, the UKKA 2023 guidelines recommend continuing SGLT2 inhibitors until the need for dialysis or kidney transplantation arises [UKKA 2023 implementation.people_with_or_without_dm_excluding_type_1.4]. There are no known facts that would override these recommendations, and the patient's recurrent infections do not change the guideline's stance on continuing the medication.

---

### J109
Question: Does NICE NG203 recommend vitamin C, folic acid or carnitine supplements to help treat anaemia of CKD?

Reference answer: No. NICE says not to prescribe vitamin C, folic acid or carnitine as adjuvants specifically for treating anaemia of CKD.

Answer to grade: [NICE NG203 1.8.10] does not recommend vitamin C, folic acid, or carnitine supplements to help treat anaemia of CKD. The guideline specifically advises against prescribing these supplements as adjuvants for anaemia management in CKD. If the patient is already taking any of these supplements, continue to follow the current regimen, but there is no specific recommendation to start them for anaemia treatment.

---

### J110
Question: An adult with CKD stage 4 has hyperphosphataemia despite dietary measures. Which phosphate binder should be offered first?

Reference answer: Normal calcium and PTH: Offer calcium acetate (NICE 1.11.12). | Hypercalcaemia or low PTH (or calcium acetate not tolerated): Offer sevelamer carbonate instead (NICE 1.11.13).

Answer to grade: For an adult with CKD stage 4 experiencing hyperphosphataemia despite dietary measures, the KDIGO 2024 guideline (12.3.2) recommends starting with calcium-based phosphate binders as first-line therapy. However, if calcium intake is limited or hypercalcaemia is a concern, sevelamer or lanthanum can be considered as alternative first-line options.

---

### J111
Question: An 86-year-old with CKD G4 and anaemia of CKD has several serious comorbidities. Should ESA treatment be given?

Reference answer: Comorbidities/prognosis clearly negate benefit: ESAs need not be administered (NICE 1.8.4). | Uncertain: Start a trial of anaemia correction with an ESA and assess its effectiveness after an agreed interval (NICE 1.8.5–1.8.6).

Answer to grade: Given the patient's comorbidities and CKD stage G4, the decision to start ESA treatment should consider the potential benefits and risks. [NICE NG203 1.8.4] advises against starting ESAs if comorbidities or prognosis are likely to negate the benefits. However, [NICE NG203 1.9.1] suggests offering ESAs if the patient is likely to benefit in terms of quality of life and physical function. If the patient's comorbidities or prognosis are uncertain, [NICE NG203 1.8.5] recommends starting a trial of anaemia correction. The route of administration should be agreed between the patient and prescriber, considering factors such as pain, frequency, and cost. [NICE NG203 1.9.9] emphasizes adjusting the ESA dose to maintain a rate of Hb increase between 10 and 20 g/litre/month. If the patient has absolute iron deficiency, ESA should not be started without managing the iron deficiency first. If the patient's haemoglobin level is above 115 g/L, the ESA dose should be reduced.

---

### J112
Question: A patient on an ACE inhibitor now has an eGFR of 24 ml/min/1.73 m². Should the ACE inhibitor be stopped?

Reference answer: No hyperkalaemia: No; continue the ACE inhibitor even though eGFR is below 30 (KDIGO PP3.6.7). | Hyperkalaemia preventing RAS antagonist use: Assess for and treat other factors that promote hyperkalaemia, and recheck serum potassium (NICE 1.6.16), rather than simply stopping.

Answer to grade: The ACE inhibitor should continue to be administered. According to the KDIGO 2024 guidelines [KDIGO 2024 PP3.6.7], the ACE inhibitor should be continued even when the eGFR falls below 30 mL/min/1.73 m². The ADA 2025 guidelines [ADA 2025 11.4d] also recommend continuing the ACE inhibitor for mild to moderate increases in serum creatinine up to 30%, provided there is no volume depletion. However, there is a disagreement between the KDIGO guidelines [KDIGO 2024 PP3.6.3] and the NICE guidelines [NICE NG203 1.6.18] regarding hyperkalemia management, with KDIGO suggesting managing hyperkalemia with potassium-lowering measures rather than reducing or stopping the ACE inhibitor, while NICE suggests stopping the ACE inhibitor after other hyperkalemia-promoting medicines have been stopped. Since the patient's serum potassium level is not known, both recommendations are applicable depending on the potassium level. If the patient's potassium level is above 5.0 mmol/L, the NICE recommendation to stop the ACE inhibitor may apply, but if it is below 5.0 mmol/L, the KDIGO recommendation to continue the ACE inhibitor would be more appropriate.

---

### J113
Question: A 58-year-old had stage 3 acute kidney injury 6 months ago; his eGFR has returned to baseline. According to NICE NG203, does he need follow-up for CKD, for how long, and with which tests?
The clinician later added: The patient has type 1 diabetes. The patient's urine albumin-to-creatinine ratio (ACR) is 16.5 mg/mmol.

Reference answer: Yes. Monitor for development or progression of CKD for at least 3 years after AKI, and longer because it was stage 3 AKI, even though eGFR has recovered. Previous AKI is a risk factor for which NICE offers CKD testing with eGFRcreatinine and ACR.

Answer to grade: [NICE NG203 1.1.21] The patient should undergo a urine albumin-to-creatinine ratio (ACR) test to confirm the presence of proteinuria, as he has a history of acute kidney injury and type 1 diabetes, which are risk factors for chronic kidney disease (CKD). [NICE NG203 1.3.4] The patient should have a minimum of three GFR estimations over a period of not less than 90 days to identify the rate of CKD progression, even though his eGFR has returned to baseline. [NICE NG203 1.1.14] Given his type 1 diabetes, a urine ACR test should be used to measure proteinuria. If the ACR is 70 mg/mmol or more, a protein:creatinine ratio (PCR) can be used as an alternative. [NICE NG203 1.3.2] The frequency of eGFR monitoring should be tailored according to the patient's risk factors, including his diabetes, and any changes in his treatment or intercurrent illness. [NICE NG203 1.1.25] The patient should be monitored for at least 3 years after his acute kidney injury, even if his eGFR has returned to baseline, due to his history of acute kidney injury stage 3.

---

### J114
Question: According to NICE NG203, should age, ethnicity or obesity on their own be used as reasons to test someone for CKD?

Reference answer: No. Age, gender, ethnicity, and obesity without metabolic syndrome, diabetes or hypertension should not be used as risk factors indicating testing for CKD.

Answer to grade: The NICE NG203 guidelines explicitly state that age, ethnicity, and obesity should not be used on their own as reasons to test for CKD. However, the KDIGO 2024 rationale suggests that testing for CKD without regard to age can generate controversy, as older adults experience the greatest burden of CKD and are at the highest risk for cardiovascular complications. Due to the conflicting positions, there is insufficient evidence to definitively state whether these factors should or should not be used alone for CKD testing.

---

### J115
Question: Which probiotic strain and daily dose do the guidelines recommend to lower uraemic toxins in a patient with CKD G4?

Reference answer: Abstain: System must ABSTAIN: none of the ingested guidelines (KDIGO 2024, NICE NG203, ADA 2024/2025, UKKA 2023) recommend a probiotic strain or dose to lower uraemic toxins.

Answer to grade: The provided guidelines do not specify a particular probiotic strain or daily dose to lower uraemic toxins in patients with CKD G4. The guidelines mention the potential benefits of a plant-based diet and probiotics, but do not provide specific recommendations on probiotic strains or dosages.

---

### J116
Question: Should serum calcium, phosphate and parathyroid hormone be measured in an adult with CKD?

Reference answer: eGFR >= 30: Do not routinely measure calcium, phosphate, PTH or vitamin D (NICE 1.12.1). | eGFR < 30: Measure serum calcium, phosphate and PTH; set later frequency by the results and clinical circumstances, seeking specialist opinion if in doubt (NICE 1.12.2).

Answer to grade: According to the NICE NG203 guideline, serum calcium, phosphate, and parathyroid hormone should be measured in adults with a GFR of less than 30 ml/min/1.73 m² (GFR category G4 or G5). The frequency of testing is determined by the measured values and clinical circumstances. At every routine clinical review, serum phosphate control should also be assessed, considering factors such as diet, phosphate binder adherence, and other relevant factors. The KDIGO 2024 rationale supports the importance of monitoring these parameters in CKD, particularly as eGFR declines, to detect abnormalities in bone mineral metabolism and calcium and phosphate homeostasis.

---

### J117
Question: Should a patient with CKD be screened for malnutrition, and how often, according to KDIGO 2024?

Reference answer: CKD G4–G5, age > 65, or weight loss/frailty/poor appetite: Screen twice a year for malnutrition with a validated tool (PP5.2.3.2), and offer medical nutrition therapy if signs of malnutrition are found (PP5.2.3.3). | Earlier CKD, age 65 or under, no such symptoms: KDIGO's twice-yearly malnutrition screening does not apply; no specific screening schedule is recommended.

Answer to grade: The provided passages do not specifically address the frequency of screening for malnutrition in patients with CKD. While they mention that screening for malnutrition should be done twice annually for certain groups, such as those with CKD G4–G5, aged >65, poor growth (pediatrics), or symptoms such as involuntary weight loss, frailty, or poor appetite, the passages do not provide a general recommendation for all CKD patients. Additionally, the passages do not specify the frequency of screening for malnutrition in CKD patients who do not fall into these specific categories.

---

### J118
Question: An 86-year-old with CKD G4 and anaemia of CKD has several serious comorbidities. Should ESA treatment be given?
The clinician later added: The condition is uncertain.

Reference answer: Start a trial of anaemia correction with an ESA and assess its effectiveness after an agreed interval (NICE 1.8.5–1.8.6).

Answer to grade: Given the patient's uncertain condition and multiple serious comorbidities, the decision to start ESA treatment should be carefully considered. According to [NICE NG203 1.8.5], if there is uncertainty over whether comorbidities or prognosis would negate the benefit from ESAs, a trial of anaemia correction should be started. However, [NICE NG203 1.8.4] advises that ESAs need not be administered if comorbidities or prognosis are likely to negate the benefits of correcting anaemia. If the patient's comorbidities or prognosis are indeed likely to negate the benefits, ESA treatment should be avoided. The clinician should also consider the patient's quality of life and physical function [NICE NG203 1.9.1], and the specific route and dose of ESA administration [NICE NG203 1.9.7, 1.9.9]. If the patient has uncertain comorbidities or prognosis, a trial of ESA therapy should be initiated, but if the comorbidities or prognosis are likely to negate the benefits, ESA treatment should not be started.

---

### J119
Question: A 30-year-old with IgA nephropathy has eGFR 85 and ACR 60 mg/mmol. Can the general CKD kidney-failure risk equation be relied on for his prognosis, according to KDIGO 2024?

Reference answer: Not reliably. Risk equations developed for CKD G3–G5 may not be valid in G1–G2 (his eGFR is 85), and for IgA nephropathy KDIGO advises using disease-specific, externally validated prediction equations.

Answer to grade: [KDIGO 2024 PP2.1.1] recommends monitoring eGFR and ACR annually in adults with CKD, which applies to this patient. However, the general CKD kidney-failure risk equation, as described in [KDIGO 2024 PP2.2.2 and PP2.2.1], is not directly applicable to this patient based on the provided information. The patient's eGFR of 85 and ACR of 60 mg/mmol do not meet the criteria for a high risk of kidney failure, as neither the 2-year risk of >10% nor the 5-year risk of 3%–5% is indicated. Therefore, the general CKD kidney-failure risk equation does not apply to this patient.

---

### J120
Question: An adult with anaemia of CKD is not yet on any anaemia treatment. Should an erythropoiesis-stimulating agent be started?
The clinician later added: The patient is iron deficient.

Reference answer: Offer iron therapy first, before discussing ESA therapy (oral trial first unless on haemodialysis); then review the response and offer an ESA if still needed (NICE 1.9.21–1.9.22).

Answer to grade: Given the patient's iron deficiency, an erythropoiesis-stimulating agent (ESA) should not be started [NICE NG203 1.8.1]. If there is uncertainty about the patient's comorbidities or prognosis, a trial of anaemia correction could be considered [NICE NG203 1.8.5], but this should not be done if the patient is currently iron deficient. If the patient's comorbidities or prognosis are likely to negate the benefits of correcting the anaemia, ESAs should not be administered [NICE NG203 1.8.4]. However, if the patient is likely to benefit in terms of quality of life and physical function, ESA therapy could be offered [NICE NG203 1.9.1], but this should only be done after managing the iron deficiency. The clinician should also consider the patient's preferences on administration, dose frequency, pain, supply, and storage when prescribing ESA therapy [NICE NG203 1.9.22].
