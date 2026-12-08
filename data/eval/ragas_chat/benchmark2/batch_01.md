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

### R001
QUESTION:
Which HIF prolyl hydroxylase inhibitor does NICE NG203 recommend as an option for symptomatic anaemia caused by CKD in an adult?

CONTEXT (6 items):
[C1] NICE NG203 1.8.9 | 1.8 Managing anaemia
Vadadustat is recommended as an option for treating symptomatic anaemia caused by CKD in adults having maintenance dialysis. For full details, see NICE's technology appraisal guidance on vadadustat (TA1035, 2025).

[C2] NICE NG203 1.8.11 | 1.8 Managing anaemia
Do not use androgens to treat anaemia in people with anaemia of CKD.

[C3] NICE NG203 1.9.3 | 1.9 Assessing and optimising erythropoiesis in
If a transfusion is indicated clinically in a person with anaemia of CKD, follow NICE's guideline on blood transfusion.

[C4] NICE NG203 1.8.8 | 1.8 Managing anaemia
Roxadustat is recommended as an option for treating symptomatic anaemia in adults with stage 3 to 5 CKD and no iron deficiency who are not on dialysis. For full details, see NICE's technology appraisal guidance on roxadustat (TA807, 2022).

[C5] NICE NG203 | 1.7 Diagnosing and assessing anaemia > Why the committee made the 2021 recommendation
There was limited evidence showing that eGFR thresholds below 60 ml/min/1.73 m² could be used to identify anaemia as being due to CKD. The committee questioned the applicability of this evidence because the studies did not rule out other causes of anaemia (which is usually done in practice). The limited evidence meant that the committee was unable to recommend specific thresholds or probabilities. Instead, they used the available evidence and their expertise to specify ranges of GFR indicating that anaemia is more or less likely to be caused by CKD. When anaemia may have other causes (such as gastrointestinal bleeding and certain cancers), investigating further will increase the chance of the real cause being identified and treated. Clinical judgement is needed on how extensively to look for other causes when eGFR is between 30 and 60 ml/min/1.73 m². Healthcare professionals will need to balance the risks of: • putting people through extensive and unnecessary investigations when their anaemia is caused by CKD • missing the real cause of their anaemia by assuming it is caused by CKD. The committee agreed that when eGFR is below 30 ml/min/1.73 m², anaemia is more likely to be caused by CKD. However, healthcare professionals should still use their clinical judgement and think about people's circumstances when deciding whether further assessment is needed.

[C6] NICE NG203 1.6.9 | 1.6 Pharmacotherapy
For SGLT2 inhibitors recommended as options for treating CKD in adults if they are an add-on to optimised standard care (that is, the highest tolerated licensed dose of an ACE inhibitor or ARB, unless they are contraindicated), and the person has an eGFR of: • 20 ml/min/1.73 m² to less than 45 ml/min/1.73 m² or • 45 ml/min/1.73 m² to 90 ml/min/1.73 m², and either: － an ACR of 22.6 mg/mmol or more, or － type 2 diabetes. See NICE's technology appraisal guidance on: • dapagliflozin (TA1075, 2025) • empagliflozin (TA942, 2023).

REFERENCE:
Not on dialysis, CKD stage 3–5, no iron deficiency: Roxadustat is an option (NICE 1.8.8 / TA807). | On maintenance dialysis: Vadadustat is an option (NICE 1.8.9 / TA1035).

ANSWER:
Insufficient evidence is provided to determine which HIF prolyl hydroxylase inhibitor NICE NG203 specifically recommends for symptomatic anaemia caused by CKD in adults. The passages mention vadadustat and roxadustat, but do not explicitly state a recommendation for one over the other.

---

### R002
QUESTION:
A patient with CKD G3b needs a procedure with iodinated contrast. How should the contrast-associated AKI risk be handled, according to KDIGO 2024?

CONTEXT (6 items):
[C1] KDIGO 2024 | 4.4 Imaging studies
Please contact permissions@lww.com for further information. may be induced through delaying, not performing, or providing suboptimal diagnostic/therapeutic imaging procedures due to fear of contrast-associated complications to people with reduced GFR.811,812 Table 33813 describes the potential causes of CA-AKI identified in available studies that may suggest an approach to people with CKD.

[C2] KDIGO 2024 | 4.4 Imaging studies
The use of iodinated radiocontrast media has been associated with the occurrence of AKI, with varying rates reported in observational studies depending on the population studied, the type, route and dose of agent being used, and the definition of nephrotoxicity. The term “contrast-induced AKI” has been traditionally coined to describe this condition,807 but subsequent research characterizing this entity suggests causal links to be weak,807–809 and the term “contrast-associated AKI (CA-AKI)” has been suggested instead. Although there is potential risk for AKI with contrast administration in people with CKD G4–G5, caution should be exercised in withholding contrast treatment or evaluation of a potentially fatal condition solely based on GFR.810,811 Harm Table 33 | Potential risk factors for contrast-associated acute kidney injury a Concomitant nephrotoxic medications GFR, glomerular filtration rate. Defined as estimated glomerular filtration rate <45 ml/min per 1.73 m² with other risk factors or eGFR <30 ml/min per 1.73 m². Augments risk in people with underlying kidney function impairment. the kidney. Clinical Journal of the American Society of Nephrology, volume 17, issue 8, pages 1234–1242.813 https://journals.lww.com/cjasn/fulltext/2022/08000/radiographic_ of the material in any format is prohibited without written permission from the publisher, Wolters Kluwer Health, Inc.

[C3] KDIGO 2024 PP4.4.1.1 | 4.4.1 Radiocontrast: intra-arterial and intravenous dye studies
Assess the risk for AKI in people with CKD receiving intra-arterial contrast for cardiac procedures using validated tools.

[C4] KDIGO 2024 | 4.4.2 Gadolinium-containing contrast media
People who are at greatest risk for NSF include those with AKI, undergoing KRT, and those with CKD G4–G5. Most unconfounded cases have been associated with American College of Radiology group I gadolinium-based contrast media (e.g., gadodiamide, gadopentetate dimeglumine, and gadoversetamide), and there is additional risk with repeated doses.822,823 Hence, in people with GFR <30 ml/min per 1.73 m², the use of newer linear and macrocyclic gadolinium-based contrast media such as gadobenate dimeglumine, gadobutrol, gadoteridol, gadoterate meglumine, and gadoxetate disodium should be preferred.824,825

[C5] KDIGO 2024 | 
Primary care physicians or other medical specialists who care for people with risk factors for CKD, such as endocrinology, cardiology, or rheumatology, are ideal settings for an intervention that targets people with undetected CKD. Implementing an early detection intervention would be facilitated by integrated healthcare systems and the use of electronic health records. These structures would facilitate the linkage between risk stratification and treatment to have the desired effect of slowing the progression of CKD. The highest priority conditions for CKD detection are hypertension, diabetes, and CVD, including heart failure. For diabetes, the ADA and KDIGO recommend annual screening of people with diabetes for CKD.29 CKD screening should start at diagnosis of T2D because evidence of CKD is often already apparent at this time. For T1D, screening is recommended commencing 5 years after diagnosis. A second important group includes people with recent AKI or acute kidney disease (AKD), particularly multiple episodes of AKI, and those who have been “partially diagnosed” with CKD by either eGFR or albuminuria but cannot be fully staged. Other groups who might be considered for CKD testing are shown in Table 5. This list is not exhaustive and may be modified by local epidemiological considerations.

[C6] KDIGO 2024 | 
Table 4 | Use of GFR and albuminuria staging Patient and family education about CKD and benefit of lifestyle changes • Monitor progression of GFR decline • Referral for kidney transplantation • Dosage and monitoring for medications cleared by the kidney • Determine safety of diagnostic tests or procedures CKD and benefit of lifestyle changes • Monitor progression of GFR decline • Risk for perioperative complications • Fertility and risk of complications of pregnancy • Fertility and risk of complications of pregnancy strategies outcome AKD, acute kidney disease; AKI, acute kidney injury; CKD, chronic kidney disease; CVD, cardiovascular disease; GFR, glomerular filtration rate; HF, heart failure. and transplantation).56 A public health approach toward CKD detection and treatment could reduce inequities in the burden of kidney failure by slowing the rate of progression and the risk of CVD for everyone.57 The possible harm of early detection of CKD is that the new diagnosis may cause anxiety in some people, particularly if the testing is not discussed in advance of the results.

REFERENCE:
Intra-arterial, cardiac procedure: Assess the risk of AKI using validated tools (PP4.4.1.1). | Intravenous, elective investigation: Manage according to the radiology societies' consensus statements for people with GFR < 60 (PP4.4.1.2).

ANSWER:
The passages do not provide specific guidance on handling the contrast-associated AKI risk for a patient with CKD G3b undergoing a procedure with iodinated contrast. The guidelines mention the risk of contrast-associated AKI in patients with CKD G4–G5, but do not provide clear recommendations for G3b patients. There is a recommendation to use validated tools to assess the risk for AKI in people with CKD receiving intra-arterial contrast for cardiac procedures, but no specific advice on how to manage the risk in this particular scenario.

---

### R003
QUESTION:
An adult with anaemia of CKD is not yet on any anaemia treatment. Should an erythropoiesis-stimulating agent be started?

CONTEXT (6 items):
[C1] NICE NG203 1.9.6 | 1.9 Assessing and optimising erythropoiesis in
Agree a treatment plan between the prescriber and the person with anaemia of CKD that ensures ESA therapy is clinically effective, consistent and safe. The plan should be person-centred and include: • continuity of medicine supply • flexibility of where the medicine is delivered and administered • the person's lifestyle and preferences • cost of medicine supply • desire for self-care if appropriate • regular review of the plan in light of changing needs.

[C2] NICE NG203 1.8.1 | 1.8 Managing anaemia
ESA (erythropoietic stimulating agent) therapy should not be started in the presence of absolute iron deficiency without also managing the iron deficiency.

[C3] NICE NG203 1.9.1 | 1.9 Assessing and optimising erythropoiesis in
Offer treatment with ESAs to adults, children and young people with anaemia of CKD who are likely to benefit in terms of quality of life and physical function.

[C4] NICE NG203 1.9.13 | 1.9 Assessing and optimising erythropoiesis in
Do not use age alone to determine treatment of anaemia of CKD.

[C5] NICE NG203 1.9.2 | 1.9 Assessing and optimising erythropoiesis in
Avoid blood transfusions if possible in people with anaemia of CKD in whom kidney transplant is a treatment option.

[C6] NICE NG203 1.9.4 | 1.9 Assessing and optimising erythropoiesis in
Discuss the choice of ESA with the person with anaemia of CKD when starting treatment and at subsequent review, taking into account: • the person's dialysis status • the route of administration • the local availability of ESAs • the lack of evidence comparing the efficacy of ESAs.

REFERENCE:
Iron deficient: Offer iron therapy first, before discussing ESA therapy (oral trial first unless on haemodialysis); then review the response and offer an ESA if still needed (NICE 1.9.21–1.9.22). | Iron replete: Offer an ESA if the person is likely to benefit in quality of life and physical function (NICE 1.9.1).

ANSWER:
Insufficient evidence is provided to determine whether an erythropoiesis-stimulating agent should be started in this case. The guidelines suggest offering ESA therapy to those likely to benefit, but do not provide specific criteria for initiating treatment in the absence of iron deficiency or other factors. Additionally, the guidelines do not address the situation where iron deficiency is not present but the patient is not yet on any anaemia treatment.

---

### R004
QUESTION:
A patient on an ACE inhibitor now has an eGFR of 24 ml/min/1.73 m². Should the ACE inhibitor be stopped?

CONTEXT (0 items):
(no context)

REFERENCE:
No hyperkalaemia: No; continue the ACE inhibitor even though eGFR is below 30 (KDIGO PP3.6.7). | Hyperkalaemia preventing RAS antagonist use: Assess for and treat other factors that promote hyperkalaemia, and recheck serum potassium (NICE 1.6.16), rather than simply stopping.

ANSWER:
According to the NICE NG203 guideline, it is generally recommended to continue ACE inhibitors in patients with CKD as the benefits of blood pressure control and reduced proteinuria often outweigh the risks of further reducing eGFR. However, the KDIGO 2024 guideline does not provide a specific recommendation for eGFR of 24 ml/min/1.73 m² but emphasizes individualized decision-making considering the patient's overall condition. Therefore, the decision should be made on a case-by-case basis, weighing the benefits and risks.

---

### R005
QUESTION:
According to NICE NG203, what should adults be advised about eating before a blood test for eGFRcreatinine, and how quickly should the sample reach the laboratory?

CONTEXT (24 items):
[C1] APPLIES TO THIS CASE: [NICE NG203 1.11.1] grade [2013], p.58: advise on: dietary phosphate intake (Carry out dietary assessment and give individualised information and advice on dietary phosphate management by a specialist renal dietitian)
met: applies to everyone with CKD
text: A specialist renal dietitian, supported by healthcare professionals with the necessary skills and competencies, should carry out a dietary assessment and give individualised information and advice on dietary phosphate management.

[C2] APPLIES TO THIS CASE: [NICE NG203 1.4.7] grade [2008, amended 2014], p.24: advise on: dietary phosphate intake (appropriate to severity of CKD)
met: applies to everyone with CKD
text: Offer dietary advice about potassium, phosphate, calorie and salt intake appropriate to the severity of CKD.

[C3] APPLIES TO THIS CASE: [NICE NG203 1.3.2] grade [2021], p.18: monitor: creatinine-based eGFR (use table 2 minimum frequency, tailored by underlying cause, rate of eGFR decline or ACR rise, comorbidities, treatment changes, intercurrent illness, or conservative management)
met: applies to everyone with CKD
text: Use table 2 to guide the minimum frequency of eGFRcreatinine monitoring, but tailor it according to: • the underlying cause of CKD • the rate of decline in eGFR or increase in ACR (but be aware that CKD progression is often non-linear) • other risk factors, including heart failure, diabetes and hypertension • changes to their treatment (such as renin–angiotensin–aldosterone system [RAAS] antagonists, NSAIDs and diuretics) • intercurrent illness (for example acute kidney injury) • whether they ha

[C4] APPLIES TO THIS CASE: [NICE NG203 1.3.6] grade [2008, amended 2014], p.21: monitor: creatinine-based eGFR (extrapolate current rate of GFR decline when assessing progression and planning interventions, particularly if lifetime KRT may be needed)
met: applies to everyone with CKD
text: When assessing CKD progression, extrapolate the current rate of decline of GFR and take this into account when planning intervention strategies, particularly if it suggests that the person might need renal replacement therapy in their lifetime.

[C5] APPLIES TO THIS CASE: [NICE NG203 1.3.4] grade [2008, amended 2014], p.21: monitor: creatinine-based eGFR (obtain a minimum of 3 GFR estimations over a period of not less than 90 days to identify rate of CKD progression)
met: applies to everyone with CKD
text: Take the following steps to identify the rate of progression of CKD: • Obtain a minimum of 3 GFR estimations over a period of not less than 90 days. • In adults with a new finding of reduced GFR, repeat the GFR within 2 weeks to exclude causes of acute deterioration of GFR. For example, acute kidney injury or starting renin–angiotensin system antagonist therapy.

[C6] APPLIES TO THIS CASE: [NICE NG203 1.11.3] grade [2013], p.59: advise on: dietary phosphate intake (Give information about controlling intake of phosphate-rich foods and phosphate additives while maintaining protein intake at or above minimum recommended level)
met: applies to everyone with CKD
text: Give information about controlling intake of phosphate-rich foods (in particular, foods with a high phosphate content per gram of protein, as well as food and drinks with high levels of phosphate additives) to control serum phosphate, while avoiding malnutrition by maintaining a protein intake at or above the minimum recommended level. For people on dialysis, take into account possible dialysate protein losses.

[C7] APPLIES TO THIS CASE: [NICE NG203 1.11.2] grade [2013], p.58: advise on: dietary phosphate intake (Tailor advice on dietary phosphate management to the person's learning needs and preferences)
met: applies to everyone with CKD
text: Tailor advice on dietary phosphate management to the person's learning needs and preferences, rather than using a generalised or complex multicomponent programme of delivery.

[C8] WOULD APPLY DEPENDING ON UNKNOWN FACTS: [NICE NG203 1.1.21] grade [2021], p.13: test with: creatinine-based eGFR (offer testing for CKD)
met: age_group = adult ✓
text: Offer testing for CKD using eGFRcreatinine and ACR to adults with any of the following risk factors: • diabetes • hypertension • previous episode of acute kidney injury • cardiovascular disease (ischaemic heart disease, chronic heart failure, peripheral vascular disease or cerebral vascular disease) • structural renal tract disease, recurrent renal calculi or prostatic hypertrophy • multisystem diseases with potential kidney involvement, for example, systemic lupus erythematosus • gout • family
applies only if: hypertension = True (not known for this patient)

[C9] WOULD APPLY DEPENDING ON UNKNOWN FACTS: [NICE NG203 1.1.20] grade [2021], p.13: monitor: creatinine-based eGFR (monitor GFR at least annually (long-term chronic use of NSAIDs))
met: applies to everyone with CKD
text: Monitor GFR at least annually in adults, children and young people who are taking medicines that can adversely affect kidney function, such as calcineurin inhibitors (for example, ciclosporin or tacrolimus), lithium or non-steroidal anti-inflammatory drugs (long-term chronic use of NSAIDs).
applies only if: on_nsaid = True (not known for this patient)

[C10] WOULD APPLY DEPENDING ON UNKNOWN FACTS: [NICE NG203 1.3.8] grade [2008], p.22: monitor: creatinine-based eGFR (monitor effects of NSAIDs on GFR, particularly with low baseline GFR or other progression risks; exercise caution with prolonged use)
met: age_group = adult ✓
text: In adults with CKD the chronic use of NSAIDs may be associated with progression and acute use is associated with a reversible decrease in GFR. Exercise caution when giving NSAIDs to people with CKD over prolonged periods of time. Monitor the effects on GFR, particularly in people with a low baseline GFR and/or in the presence of other risks for progression.
applies only if: on_nsaid = True (not known for this patient)

[C11] WOULD APPLY DEPENDING ON UNKNOWN FACTS: [NICE NG203 1.1.3] grade [2008], p.8: test with: creatinine-based eGFR (interpret eGFRcreatinine with caution: reduced muscle mass overestimates, increased muscle mass underestimates GFR)
met: age_group = adult ✓
text: Interpret eGFRcreatinine with caution in adults with extremes of muscle mass, for example, in bodybuilders, people who have had an amputation or people with muscle wasting disorders. (Reduced muscle mass will lead to overestimation and increased muscle mass to underestimation of the GFR.)
applies only if: muscle_mass_extreme = True (not known for this patient)

[C12] DOES NOT APPLY TO THIS PATIENT (a stated fact rules it out): [NICE NG203 1.1.23] p.14: test with: creatinine-based eGFR (consider testing for CKD (structural renal tract disease or recurrent calculi))
does not apply because: requires age_group = child, but the patient has age not stated
text: Consider testing for CKD using eGFRcreatinine and ACR in children and young people with any of the following risk factors: • low birth weight (2,500 g or lower) • diabetes • hypertension • cardiac disease • structural renal tract disease or recurrent renal calculi • multisystem diseases with potential kidney involvement, for example, systemic lupus erythematosus • family history of end-stage renal

[C13] DOES NOT APPLY TO THIS PATIENT (a stated fact rules it out): [NICE NG203 1.1.22] p.14: test with: creatinine-based eGFR (offer testing for CKD (also applies to solitary functioning kidney))
does not apply because: requires age_group = child, but the patient has age not stated
text: Offer testing for CKD using eGFRcreatinine and ACR to children and young people with any of the following risk factors: • previous episode of acute kidney injury • solitary functioning kidney.

[C14] APPLIES ONLY IF (a condition that cannot be checked from the facts): [NICE NG203 1.1.15] grade [2021], p.11: test with: creatinine-based eGFR (offer testing if unexplained proteinuria is an incidental finding on a reagent strip)
met: applies to everyone with CKD
text: If unexplained proteinuria is an incidental finding on a reagent strip, offer testing for CKD using eGFRcreatinine and ACR.
only if: unexplained proteinuria is an incidental finding on a reagent strip

[C15] APPLIES ONLY IF (a condition that cannot be checked from the facts): [NICE NG203 1.1.24] grade [2021], p.14: avoid / do not use: creatinine-based eGFR (do not use age, gender, ethnicity, or obesity (without metabolic syndrome, diabetes, or hypertension) as risk factors indicating testing for CKD)
met: applies to everyone with CKD
text: Do not use any of the following as risk factors indicating testing for CKD in adults, children and young people: • age • gender • ethnicity • obesity in the absence of metabolic syndrome, diabetes or hypertension.
only if: the only reason for testing is age, gender, ethnicity or obesity alone

[C16] APPLIES ONLY IF (a condition that cannot be checked from the facts): [NICE NG203 1.3.4] grade [2008, amended 2014], p.21: test with: creatinine-based eGFR (repeat GFR within 2 weeks in adults with a new finding of reduced GFR to exclude acute deterioration (e.g. AKI or starting RAS antagonist))
met: age_group = adult ✓
text: Take the following steps to identify the rate of progression of CKD: • Obtain a minimum of 3 GFR estimations over a period of not less than 90 days. • In adults with a new finding of reduced GFR, repeat the GFR within 2 weeks to exclude causes of acute deterioration of GFR. For example, acute kidney injury or starting renin–angiotensin system antagonist therapy.
only if: new finding of reduced GFR

[C17] APPLIES ONLY IF (a condition that cannot be checked from the facts): [NICE NG203 1.1.21] grade [2021], p.13: test with: creatinine-based eGFR (offer testing for CKD in adults with multisystem diseases with potential kidney involvement (e.g. SLE) or incidental proteinuria)
met: age_group = adult ✓
text: Offer testing for CKD using eGFRcreatinine and ACR to adults with any of the following risk factors: • diabetes • hypertension • previous episode of acute kidney injury • cardiovascular disease (ischaemic heart disease, chronic heart failure, peripheral vascular disease or cerebral vascular disease) • structural renal tract disease, recurrent renal calculi or prostatic hypertrophy • multisystem diseases with potential kidney involvement, for example, systemic lupus erythematosus • gout • family
only if: multisystem diseases with potential kidney involvement or incidental proteinuria

[C18] ASSUMPTIONS: age_group = adult (assumed: not stated; some guidance differs for children — say so if it applies)

[C19] WHY (guideline rationale): [NICE NG203 rationale, p.10] For children and young people with CKD, there was no evidence for the accuracy of measuring albumin:creatinine ratio (ACR) compared with protein:creatinine ratio (PCR) to quantify proteinuria. The committee discussed the recommendations for adults and agreed that, overall, these fit well with current practice and can be recommended for children and young people as well. The committee discussed the eGFR threshold recommended for quantifying urinary albumin or urinary protein loss in adults without diabetes. They agreed that this threshold is not appropriate for children and young people because any reduction in GFR in this population would prompt measuring proteinuria. Therefore, for children

[C20] WHY (guideline rationale): [NICE NG203 rationale, p.28] New evidence found a UK validation of the 4-variable Kidney Failure Risk Equation for adults, which can be used as one of the referral criteria (5-year risk of needing renal replacement therapy greater than 5%). The results of both the validation study and cost-effectiveness modelling undertaken for the guideline showed using this equation and threshold as a referral criteria (rather than an eGFR threshold) was likely to be both more sensitive and more specific than the criteria in the 2014 NICE guideline, meaning people who will progress to needing renal replacement therapy are identified earlier, and there are fewer unnecessary referrals to secondary care. The benefits of this approach ove

[C21] WHY (guideline rationale): [NICE NG203 rationale, p.63] Therefore, before offering phosphate binders it is important to provide dietary advice and ensure people are on the dialysis regime that works best for them. The committee made a recommendation for research to address the lack of evidence in adults not on dialysis. Full details of the evidence and the committee's discussion are in evidence review L: use of phosphate binders.

[C22] WHY (guideline rationale): [NICE NG203 rationale, p.20] Most of the evidence showed that with eGFR decline, the risk of kidney disease progression and mortality increases, and this risk increases with the rate of eGFR decline. The committee agreed this is observed in clinical practice and any person presenting with an increase in eGFR decline would be monitored more frequently. The committee reviewed the recommendations and agreed that they are consistent with the evidence and clinical practice. They agreed to clarify monitoring by stating that repeat assessment is to be agreed with each person with or at risk of CKD. The committee agreed that the frequency of monitoring they recommended was a minimum level and that more frequent monitoring would

[C23] OTHER RETRIEVED GUIDELINE TEXT (not checked against this patient; use only as background): [NICE NG203 1.1.4, p.8] Advise adults not to eat any meat in the 12 hours before having a blood test for eGFRcreatinine. Avoid delaying the despatch of blood samples to ensure that they are received and processed by the laboratory within 12 hours of venepuncture.

[C24] OTHER RETRIEVED GUIDELINE TEXT (not checked against this patient; use only as background): [NICE NG203 1.1.8, p.8] Confirm an eGFR result of less than 60 ml/min/1.73 m² in an adult not previously tested by repeating the test within 2 weeks. Allow for biological and analytical variability of serum creatinine (±5%) when interpreting changes in eGFR.

REFERENCE:
Advise not to eat any meat in the 12 hours before the test, and make sure the sample is received and processed by the laboratory within 12 hours of venepuncture.

ANSWER:
According to NICE NG203, adults should not eat any meat in the 12 hours before having a blood test for eGFRcreatinine [NICE NG203 1.1.4, p.8]. The sample should be received and processed by the laboratory within 12 hours of venepuncture to avoid delays [NICE NG203 1.1.4, p.8]. Dietary advice about controlling phosphate intake is recommended for everyone with chronic kidney disease [NICE NG203 1.11.1, p.58; NICE NG203 1.11.2, p.58; NICE NG203 1.11.3, p.59], but this advice should be tailored to the individual's learning needs and preferences [NICE NG203 1.11.2, p.58].
