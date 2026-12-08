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

### R161
QUESTION:
An adult's eGFR fell from 52 to 38 ml/min/1.73 m² over 10 months, confirmed on repeat testing. Per NICE NG203, is this accelerated progression, and what does it imply?

CONTEXT (6 items):
[C1] NICE NG203 1.1.8 | 1.1 Investigations for chronic kidney disease
Confirm an eGFR result of less than 60 ml/min/1.73 m² in an adult not previously tested by repeating the test within 2 weeks. Allow for biological and analytical variability of serum creatinine (±5%) when interpreting changes in eGFR.

[C2] NICE NG203 1.1.5 | 1.1 Investigations for chronic kidney disease
Clinical laboratories should report eGFR either as a whole number if it is 90 ml/ min/1.73 m² or less, or as 'greater than 90 ml/min/1.73 m²'.

[C3] NICE NG203 1.1.7 | 1.1 Investigations for chronic kidney disease
Interpret eGFR values of 60 ml/min/1.73 m² or more with caution, bearing in mind that estimates of GFR become less accurate as the true GFR increases.

[C4] KDIGO 2024 | 2.1 Overview on monitoring for progression of CKD > Special considerations
Acute eGFR decline after intensive BP control has been observed in people with CKD, with reductions of 10%–20% being typical within the first 3 months of treatment. These declines in eGFR are hemodynamically mediated, representing a response to BP falling below the lower threshold of a person’s autoregulatory response. For many, this initial decline in eGFR is transient and will stabilize or resolve over time, as resetting of the autoregulatory function occurs. Thus, acute rises in SCr (or declines in eGFR) of <20%–30% are expected and do not warrant changes in therapeutic agents, which may be important for cardio- and kidney-protective effects in the long term. This phenomenon is especially common when using ACEi/angiotensin II receptor blockers (ARBs), as they both lower BP and alter arteriolar flow through the glomeruli, and SGLT2i through similar hemodynamic mechanisms. Post hoc analyses of trials of SGLT2i treatment in people with diabetes, heart failure, and CKD suggested that participants with >10% initial drop in eGFR have similar eGFR trajectories and kidney benefits from SGLT2i compared with the “nondipper” who received SGLT2i, except in unusual cases when the acute “dip” in eGFR was >30% from baseline.389,390 These findings were consistent across all subgroups.

[C5] KDIGO 2024 | 2.2 Risk prediction in people with CKD > Special considerations
The Work Group recognizes that the progression of CKD can occur at all severities, and that in earlier stages of disease (G1–G3), large declines in eGFR can occur in 2- to 5-year time frames without reaching kidney failure (Figure 16424). Risk prediction models developed in populations with later stages of CKD are not accurate in CKD G1–G2, whereas alternative, accurate, externally validated risk prediction equations have been developed for predicting 40% decline in eGFR or kidney failure at all stages of CKD. For this Patient profile: 50-year-old male with diabetes, eGFR 80 ml/min per 1.73 m², urine ACR 1 g/g Kidney failure risk: 0.07% over 2 years, 0.23% over 5 years CKD progression risk: 10.4% over 3 years Risk (%) referral wait times, particularly for high-risk individuals. In other clinical settings with relatively scarce access to nephrology care, these thresholds should be adjusted to ensure that wait times are acceptable for local standards.421 Discussion of risk should also consider the individual person, their comorbidities, and their risk of death from other causes.

[C6] KDIGO 2024 PP1.2.3.5 | 1.2.3 Guidance to clinical laboratories
An eGFRcr level <90 ml/min per 1.73 m² can be flagged as “low” in children and adolescents over the age of 2 years.

REFERENCE:
Yes. It is a sustained decrease of about 27% (more than 25%) with a change in GFR category (G3a to G3b) within 12 months, which meets NICE's definition of accelerated progression. Such a decline means an increased risk of progression to end-stage renal disease.

ANSWER:
The provided guidelines do not explicitly define what constitutes accelerated progression of chronic kidney disease (CKD) in adults. The NICE guideline [NICE NG203 1.1.8] focuses on confirming eGFR results and accounting for variability, while the KDIGO guidelines [KDIGO 2024 rationale, p.87] discuss risk prediction models for CKD progression but do not provide a threshold for accelerated progression. Therefore, there is insufficient evidence to determine if the 14 ml/min/1.73 m² decline over 10 months is accelerated progression based on the given passages.

---

### R162
QUESTION:
A patient taking an SGLT2 inhibitor develops a mycotic genital infection. Should the SGLT2 inhibitor be stopped?

CONTEXT (6 items):
[C1] UKKA 2023 | implementation: Mycotic genital infections and fournier’s gangrene > Rationale
Mycotic genital infections are recognised to occur more frequently in people treated with SGLT-2 inhibitors (on average risk is about 3-4-fold higher) and particularly in those individuals with DM [4, 48]. These infections are usually mild and easily treated. Good clinical care should include ensuring that individuals prescribed SGLT-2 inhibitors are aware of this complication, how to reduce the risk of it occurring and appropriate actions should they develop symptoms consistent with mycotic genital infections. In contrast to mycotic genital infections, Fournier’s gangrene is a rare condition that results from bacterial infection and it requires prompt and intensive medical and surgical management. This disorder is identified in people with DM and whilst the evidence to suggest that it may be increased in people treated with SGLT-2 inhibitors is limited to post-marketing surveillance [49], all people starting SGLT-2 inhibitors should be advised on the symptoms of Fournier’s gangrene and what to do if

[C2] UKKA 2023 implementation.mycotic_genital_infections_and_fournier_s_gangrene.5 | implementation: Mycotic genital infections and fournier’s gangrene
We suggest that SGLT-2 inhibitor therapy can be continued during the treatment of mycotic genital infections

[C3] UKKA 2023 implementation.mycotic_genital_infections_and_fournier_s_gangrene.4 | implementation: Mycotic genital infections and fournier’s gangrene
We suggest that for those individuals with a history of recurrent mycotic genital infections on SGLT-2 inhibition, consideration is given to offering prophylactic anti-fungal treatment, which should be reviewed after 6 months of therapy or earlier if clinically indicated

[C4] UKKA 2023 implementation.mycotic_genital_infections_and_fournier_s_gangrene.1 | implementation: Mycotic genital infections and fournier’s gangrene
We recommend that all people are counselled on the risks of mycotic genital infections prior to initiation of SGLT-2 inhibitors

[C5] UKKA 2023 implementation.mycotic_genital_infections_and_fournier_s_gangrene.6 | implementation: Mycotic genital infections and fournier’s gangrene
We highlight the specific MHRA warning and suggest that all people are counselled on the symptoms of Fournier’s gangrene and advised to stop SGLT-2 inhibitors and to seek urgent help if they develop such symptoms

[C6] UKKA 2023 | implementation: Urinary tract infection > Rationale
Randomised data from major trials show the increased risk of urinary tract infections (UTIs) with SGLT-2 inhibitors is small [4]. However, these drugs are being prescribed in people who have a high risk of UTIs and effective prompt management of these infections should be undertaken.

REFERENCE:
First episode: No; continue the SGLT2 inhibitor while treating the infection (UKKA). | Recurrent infections: Continue it, and consider prophylactic antifungal treatment, reviewed after 6 months or earlier if indicated (UKKA).

ANSWER:
Based on the UKKA 2023 guidelines, the SGLT2 inhibitor should not be stopped when a patient develops a mycotic genital infection. The guidelines suggest that therapy can be continued during the treatment of such infections. However, for individuals with a history of recurrent mycotic genital infections, prophylactic anti-fungal treatment may be considered.

---

### R163
QUESTION:
Should a patient with CKD be screened for malnutrition, and how often, according to KDIGO 2024?

CONTEXT (0 items):
(no context)

REFERENCE:
CKD G4–G5, age > 65, or weight loss/frailty/poor appetite: Screen twice a year for malnutrition with a validated tool (PP5.2.3.2), and offer medical nutrition therapy if signs of malnutrition are found (PP5.2.3.3). | Earlier CKD, age 65 or under, no such symptoms: KDIGO's twice-yearly malnutrition screening does not apply; no specific screening schedule is recommended.

ANSWER:
According to KDIGO 2024 (Recommendation 2.2.1), patients with CKD should be screened for malnutrition. Screening should be performed at least annually, or more frequently if there are clinical indications of malnutrition.

---

### R164
QUESTION:
Is a creatinine-based eGFR adequate for dosing a renally cleared drug in a patient with CKD G3a?

CONTEXT (6 items):
[C1] ADA 2024 11.5b | Treatment
For people with type 2 diabetes and CKD, use of an SGLT2 inhibitor is recommended to reduce CKD progression and cardiovascular events in individuals with eGFR ≥20 mL/min/ 1.73 m² and urinary albumin ranging from normal to 200 mg/g creatinine.

[C2] ADA 2025 11.5c | Treatment
To reduce cardiovascular events and CKD progression in people with CKD and albuminuria, a nonsteroidal MRA that has been shown to be effective in clinical trials is recommended (if eGFR is ≥25 mL/min/1.73 m²). Potassium levels should be monitored.

[C3] ADA 2024 | Interventions > Selection of glucose-lowering drugs in CKD
Canagliflozin and Renal Events in Diabetes with Established Nephropathy Clinical Evaluation (CREDENCE), a placebo-controlled trial of canagliflozin among 4,401 adults with type 2 diabetes, UACR ≥300–5,000 mg/g creatinine, and eGFR range 30–90 mL/min/1.73 m² (mean eGFR 56 mL/min/1.73 m² with a mean albuminuria level of >900 mg/day), had a primary composite end point of ESKD, doubling of serum creatinine, or renal (if eGFR ≥30) tolerated dose (if HTN*) normal potassium and/or diuretic* if needed to achieve individualized needed for resistant hypertension if eGFR ≥45 or cardiovascular death (29,103). It was stopped early due to positive efficacy and showed a 32% risk reduction for development of ESKD over control (29). Additionally, the development of the primary end point, which included dialysis for ≥30 days, kidney transplantation or eGFR <15 mL/min/1.73 m² sustained for ≥30 days by central laboratory assessment, doubling from the baseline serum creatinine average sustained for ≥30 days by central laboratory assessment, or renal death or cardiovascular death, was reduced by 30%. This benefit was on background ACE inhibitor or ARB therapy in >99% of the participants (29).

[C4] ADA 2025 | Interventions > Selection of glucose-lowering drugs in CKD
Canagliflozin and Renal Events in Diabetes with Established Nephropathy Clinical Evaluation (CREDENCE), a placebo-controlled trial of canagliflozin among 4,401 adults with type 2 diabetes, UACR ≥300–5,000 mg/g creatinine, and eGFR range 30–90 mL/min/ 1.73 m² (mean eGFR 56 mL/min/1.73 m² with a mean albuminuria level of >900 mg/day), had a primary composite end point of ESKD, doubling of serum creatinine, or renal or cardiovascular death (29,112). It was stopped early due to positive efficacy and showed a 32% risk reduction for development of ESKD over control (29). Additionally, the development of the primary end point, which included dialysis for ≥30 days, kidney transplantation or eGFR <15 mL/min/1.73 m² sustained for ≥30 days by central laboratory assessment, doubling from the baseline serum creatinine average sustained for ≥30 days by central laboratory assessment, or renal death or cardiovascular death, was reduced by 30%. This benefit was on background ACE inhibitor or ARB therapy in >99% of the participants (29). Moreover, in this advanced CKD group, there were clear benefits on cardiovascular outcomes demonstrating a 31% reduction in cardiovascular death or heart failure hospitalization and a 20% reduction in cardiovascular death, nonfatal myocardial infarction, or nonfatal stroke (29,110,113). A second trial in advanced CKD in people with diabetes was the Dapagliflozin and Prevention of Adverse Outcomes in Chronic Kidney Disease (DAPA-CKD) study (114).

[C5] KDIGO 2024 R1.1.2.1 | 1.1.2 Methods for staging of CKD
In adults at risk for CKD, we recommend using creatinine-based estimated glomerular filtration rate (eGFRcr). If cystatin C is available, the GFR category should be estimated from the combination of creatinine and cystatin C (creatinine and cystatin C–based estimated glomerular filtration rate [eGFRcr-cys]) (1B).

[C6] NICE NG203 1.1.6 | 1.1 Investigations for chronic kidney disease
If eGFR is greater than 90 ml/min/1.73 m², use an increase in serum creatinine concentration of more than 20% to infer significant reduction in kidney function.

REFERENCE:
Ordinary drug, eGFRcr reliable: Yes, a validated creatinine-based eGFR is appropriate for dosing (PP4.2.2). | Narrow therapeutic range or eGFRcr unreliable: Use an equation combining creatinine and cystatin C, or measured GFR (PP4.2.3).

ANSWER:
The provided guidelines do not specifically address the adequacy of using a creatinine-based eGFR for dosing a renally cleared drug in a patient with CKD G3a. The guidelines focus on the use of eGFR in managing diabetes and kidney disease, but do not provide detailed recommendations for drug dosing in CKD stages.

---

### R165
QUESTION:
A patient with CKD needs a gadolinium-enhanced MRI. Is there a preferred type of gadolinium agent, according to KDIGO 2024?

CONTEXT (6 items):
[C1] KDIGO 2024 PP4.4.2.1 | 4.4.2 Gadolinium-containing contrast media
For people with GFR <30 ml/min per 1.73 m² (CKD G4–G5) who require gadolinium-containing contrast media, preferentially offer them American College of Radiology group II and III gadolinium-based contrast agents.

[C2] KDIGO 2024 | 4.4.2 Gadolinium-containing contrast media
People who are at greatest risk for NSF include those with AKI, undergoing KRT, and those with CKD G4–G5. Most unconfounded cases have been associated with American College of Radiology group I gadolinium-based contrast media (e.g., gadodiamide, gadopentetate dimeglumine, and gadoversetamide), and there is additional risk with repeated doses.822,823 Hence, in people with GFR <30 ml/min per 1.73 m², the use of newer linear and macrocyclic gadolinium-based contrast media such as gadobenate dimeglumine, gadobutrol, gadoteridol, gadoterate meglumine, and gadoxetate disodium should be preferred.824,825

[C3] KDIGO 2024 | 3.8 Mineralocorticoid receptor antagonists (MRA)
Serum creatinine/estimated glomerular filtration rate (eGFR) should be monitored concurrently with serum potassium. Reproduced from Kidney Disease: Improving Global Outcomes Diabetes Work Group. KDIGO 2022 Clinical Practice Guideline for Diabetes Management in Chronic Kidney Disease. Kidney Int. 2022;102:S1–S127.23

[C4] KDIGO 2024 PP3.8.1 | 3.8 Mineralocorticoid receptor antagonists (MRA)
Nonsteroidal MRA are most appropriate for adults with T2D who are at high risk of CKD progression and cardiovascular events, as demonstrated by persistent albuminuria despite other standard-of-care therapies.

[C5] KDIGO 2024 PP3.8.2 | 3.8 Mineralocorticoid receptor antagonists (MRA)
A nonsteroidal MRA may be added to a RASi and an SGLT2i for treatment of T2D and CKD in adults.

[C6] KDIGO 2024 | 4.4 Imaging studies
Please contact permissions@lww.com for further information. may be induced through delaying, not performing, or providing suboptimal diagnostic/therapeutic imaging procedures due to fear of contrast-associated complications to people with reduced GFR.811,812 Table 33813 describes the potential causes of CA-AKI identified in available studies that may suggest an approach to people with CKD.

REFERENCE:
eGFR < 30: Preferentially use American College of Radiology group II or III gadolinium-based contrast agents (PP4.4.2.1). | eGFR >= 30: KDIGO states no specific agent preference above GFR 30.

ANSWER:
The guidelines from KDIGO 2024 recommend using American College of Radiology group II and III gadolinium-based contrast agents for patients with GFR <30 ml/min per 1.73 m². However, the passages do not specify a preferred type of gadolinium agent for patients with CKD G4–G5 who require a gadolinium-enhanced MRI.
