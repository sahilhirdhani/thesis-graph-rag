# benchmark2_48: review sheet

Check each case against the guideline PDF (page given). Mark OK / FIX in the box, and correct the JSON (or make_benchmark2.py) if needed. Cases were drafted by an LLM (Claude) from the guideline text; the verbatim passages were copied from the ingested text and spot-checked against the PDFs.

## RAG2_01 (standard_rag) — [ ] OK  [ ] FIX

**Question:** According to NICE NG203, what should adults be advised about eating before a blood test for eGFRcreatinine, and how quickly should the sample reach the laboratory?

**Source:** NICE_NG203 1.1.4 (p.8)

> Advise adults not to eat any meat in the 12 hours before having a blood test for eGFRcreatinine. Avoid delaying the despatch of blood samples to ensure that they are received and processed by the laboratory within 12 hours of venepuncture.

**Expected answer:** Advise not to eat any meat in the 12 hours before the test, and make sure the sample is received and processed by the laboratory within 12 hours of venepuncture.

## RAG2_02 (standard_rag) — [ ] OK  [ ] FIX

**Question:** Per NICE NG203, how should a first eGFR result below 60 ml/min/1.73 m² in an adult who has never been tested before be confirmed?

**Source:** NICE_NG203 1.1.8 (p.8)

> Confirm an eGFR result of less than 60 ml/min/1.73 m² in an adult not previously tested by repeating the test within 2 weeks. Allow for biological and analytical variability of serum creatinine (±5%) when interpreting changes in eGFR.

**Expected answer:** Repeat the test within 2 weeks to confirm it, allowing for about ±5% biological and analytical variability of serum creatinine.

## RAG2_03 (standard_rag) — [ ] OK  [ ] FIX

**Question:** Does NICE NG203 recommend vitamin C, folic acid or carnitine supplements to help treat anaemia of CKD?

**Source:** NICE_NG203 1.8.10 (p.43)

> Do not prescribe supplements of vitamin C, folic acid or carnitine as adjuvants specifically for the treatment of anaemia of CKD.

**Expected answer:** No. NICE says not to prescribe vitamin C, folic acid or carnitine as adjuvants specifically for treating anaemia of CKD.

## RAG2_04 (standard_rag) — [ ] OK  [ ] FIX

**Question:** According to NICE NG203, should age, ethnicity or obesity on their own be used as reasons to test someone for CKD?

**Source:** NICE_NG203 1.1.24 (p.14)

> Do not use any of the following as risk factors indicating testing for CKD in adults, children and young people: • age • gender • ethnicity • obesity in the absence of metabolic syndrome, diabetes or hypertension.

**Expected answer:** No. Age, gender, ethnicity, and obesity without metabolic syndrome, diabetes or hypertension should not be used as risk factors indicating testing for CKD.

## RAG2_05 (standard_rag) — [ ] OK  [ ] FIX

**Question:** According to KDIGO 2024, can CKD be diagnosed from a single abnormal eGFR or ACR result?

**Source:** KDIGO_2024 Practice Point 1.1.3.2 (p.34)

> Do not assume chronicity based upon a single abnormal level for eGFR and ACR, as the finding could be the result of a recent acute kidney injury (AKI) event or acute kidney disease (AKD).

**Expected answer:** No. Chronicity should not be assumed from a single abnormal eGFR or ACR, because it may reflect a recent AKI or acute kidney disease; chronicity requires at least 3 months.

## RAG2_06 (standard_rag) — [ ] OK  [ ] FIX

**Question:** What does KDIGO 2024 say about kidney biopsy for evaluating the cause of CKD?

**Source:** KDIGO_2024 Recommendation 1.1.4.1 (p.35)

> We suggest performing a kidney biopsy as an acceptable, safe, diagnostic test to evaluate cause and guide treatment decisions when clinically appropriate (2D).

**Expected answer:** KDIGO suggests kidney biopsy as an acceptable, safe diagnostic test to evaluate the cause and guide treatment decisions when clinically appropriate (2D).

## RAG2_07 (standard_rag) — [ ] OK  [ ] FIX

**Question:** Does KDIGO 2024 support PCSK-9 inhibitors in people with CKD?

**Source:** KDIGO_2024 Practice Point 3.15.1.4 (p.47)

> Consider prescribing proprotein convertase subtilisin/kexin type 9 (PCSK-9) inhibitors to people with CKD who have an indication for their use. Dietary approaches.

**Expected answer:** Yes: consider prescribing PCSK-9 inhibitors to people with CKD who have an indication for their use (practice point).

## RAG2_08 (standard_rag) — [ ] OK  [ ] FIX

**Question:** According to UKKA 2023, what should people taking an SGLT2 inhibitor be told about Fournier's gangrene?

**Source:** UKKA_2023 mycotic_genital_infections_and_fournier_s_gangrene.6 (p.5)

> We highlight the specific MHRA warning and suggest that all people are counselled on the symptoms of Fournier’s gangrene and advised to stop SGLT-2 inhibitors and to seek urgent help if they develop such symptoms

**Expected answer:** Following the MHRA warning, counsel everyone on the symptoms of Fournier's gangrene, and advise them to stop the SGLT2 inhibitor and seek urgent help if such symptoms develop.

## RAG2_09 (standard_rag) — [ ] OK  [ ] FIX

**Question:** According to ADA 2025, how often should UACR and eGFR be monitored in people with established CKD?

**Source:** ADA_2025 11.1b (p.1)

> In people with established chronic kidney disease (CKD), monitor urinary albumin (e.g., spot UACR) and eGFR 1–4 times per year depending on the stage of the kidney disease (Fig. 11.1).

**Expected answer:** 1 to 4 times per year, depending on the stage of the kidney disease.

## RAG2_10 (standard_rag) — [ ] OK  [ ] FIX

**Question:** What does KDIGO 2024 advise about over-the-counter medicines and herbal remedies in people with CKD?

**Source:** KDIGO_2024 Practice Point 4.1.3 (p.49)

> Review and limit the use of over-the-counter medicines and dietary or herbal remedies that may be harmful for people with CKD. Medications and pregnancy.

**Expected answer:** Review and limit the use of over-the-counter medicines and dietary or herbal remedies that may be harmful for people with CKD.

## GRAPH2_01 (multihop_graphrag) — [ ] OK  [ ] FIX

**Question:** A 58-year-old had stage 3 acute kidney injury 6 months ago; his eGFR has returned to baseline. According to NICE NG203, does he need follow-up for CKD, for how long, and with which tests?

**Source:** NICE_NG203 1.1.25 + 1.1.21 (p.15)

> Monitor adults, children and young people for the development or progression of CKD for at least 3 years after acute kidney injury (longer for people with acute kidney injury stage 3) even if eGFR has returned to baseline. Offer testing for CKD using eGFRcreatinine and ACR to adults with any of the following risk factors: • diabetes • hypertension • previous episode of acute kidney injury • cardiovascular disease (ischaemic heart disease, chronic heart failure, peripheral vascular disease or cerebral vascular disease) • structural renal tract disease, recurrent renal calculi or prostatic hypertrophy • multisystem diseases with potential kidney involvement, for example, systemic lupus erythematosus • gout • family history of end-stage renal disease (GFR category G5) or hereditary kidney disease • incidental detection of haematuria or proteinuria.

**Expected answer:** Yes. Monitor for development or progression of CKD for at least 3 years after AKI, and longer because it was stage 3 AKI, even though eGFR has recovered. Previous AKI is a risk factor for which NICE offers CKD testing with eGFRcreatinine and ACR.

## GRAPH2_02 (multihop_graphrag) — [ ] OK  [ ] FIX

**Question:** A patient with anaemia of CKD also has clinically relevant secondary hyperparathyroidism. The team is considering an androgen to raise haemoglobin. What does NICE NG203 advise?

**Source:** NICE_NG203 1.8.11 + 1.8.12 (p.43)

> Do not use androgens to treat anaemia in people with anaemia of CKD. Treat clinically relevant secondary hyperparathyroidism in adults, children and young people with CKD to improve the management of the anaemia.

**Expected answer:** Do not use androgens to treat anaemia of CKD. Instead, treat the clinically relevant secondary hyperparathyroidism, which NICE recommends to improve the management of the anaemia.

## GRAPH2_03 (multihop_graphrag) — [ ] OK  [ ] FIX

**Question:** An adult with CKD G4 (eGFR 22) had vitamin D deficiency, which has now been corrected, but symptoms of CKD–mineral and bone disorder persist. According to NICE NG203, what should be offered and what monitoring is needed?

**Source:** NICE_NG203 1.12.6 + 1.12.7 (p.66)

> If vitamin D deficiency has been corrected and symptoms of CKD–mineral and bone disorders persist, offer alfacalcidol (1-alpha-hydroxycholecalciferol) or calcitriol (1-25-dihydroxycholecalciferol) to people with a GFR of less than 30 ml/ min/1.73 m² (GFR category G4 or G5). Monitor serum calcium and phosphate concentrations in people receiving alfacalcidol or calcitriol supplements.

**Expected answer:** Offer alfacalcidol or calcitriol (GFR below 30, deficiency corrected, symptoms persisting), and monitor serum calcium and phosphate while the person takes it.

## GRAPH2_04 (multihop_graphrag) — [ ] OK  [ ] FIX

**Question:** A 79-year-old with CKD G5 (eGFR 11) tells you he does not want dialysis or a transplant. What does KDIGO 2024 advise?

**Source:** KDIGO_2024 Practice Point 5.5.1 + Practice Point 5.5.2 (p.53)

> Inform people with CKD about the options for KRT and comprehensive conservative care. Support comprehensive conservative management as an option for people who choose not to pursue KRT.

**Expected answer:** Make sure he has been informed about the options for kidney replacement therapy and comprehensive conservative care, and support comprehensive conservative management as an option since he chooses not to pursue KRT.

## GRAPH2_05 (multihop_graphrag) — [ ] OK  [ ] FIX

**Question:** A 34-year-old woman with type 2 diabetes and CKD (eGFR 50, uACR 40 mg/mmol) is about to start an SGLT2 inhibitor. According to UKKA 2023, what counselling should she receive about genital infections and pregnancy?

**Source:** UKKA_2023 mycotic_genital_infections_and_fournier_s_gangrene.1 + mycotic_genital_infections_and_fournier_s_gangrene.2 + mycotic_genital_infections_and_fournier_s_gangrene.3 + children_pregnancy_and_breastfeeding.1 (p.5)

> We recommend that all people are counselled on the risks of mycotic genital infections prior to initiation of SGLT-2 inhibitors We recommend that all people are counselled on self-care to maintain good genital hygiene We recommend that all people are counselled on the symptoms of mycotic genital infections and how to seek help including self-management We suggest that all women of child-bearing potential are counselled, prior to conception, on the risks of SGLT-2 inhibitors during pregnancy

**Expected answer:** Before starting, counsel her on the risk of mycotic genital infections, on self-care and genital hygiene, and on the symptoms and how to seek help. As a woman of child-bearing potential, also counsel her before conception on the risks of SGLT2 inhibitors in pregnancy.

## GRAPH2_06 (multihop_graphrag) — [ ] OK  [ ] FIX

**Question:** A haemodialysis patient with anaemia of CKD has not reached the aspirational Hb range despite 320 IU/kg per week of subcutaneous epoetin; intercurrent illness and blood loss have been excluded, and a haematological disorder is suspected. Per NICE NG203, how is this classified and what should be considered?

**Source:** NICE_NG203 1.10.4 + 1.10.9 (p.57)

> After other causes of anaemia, such as intercurrent illness or chronic blood loss have been excluded, regard people with anaemia of CKD as resistant to ESAs when: • an aspirational Hb range is not achieved despite treatment with 300 IU/kg/ week or more of subcutaneous epoetin or 450 IU/kg/week or more of intravenous epoetin or 1.5 micrograms/kg/week of darbepoetin or • there is a continued need for the administration of high doses of ESAs to maintain the aspirational Hb range. Consider referring adults, children and young people with ESA resistance to a haematology service, particularly if an underlying haematological disorder is suspected.

**Expected answer:** This is ESA resistance (aspirational Hb not achieved despite at least 300 IU/kg/week subcutaneous epoetin, after other causes are excluded). Consider referring to a haematology service, particularly because an underlying haematological disorder is suspected.

## GRAPH2_07 (multihop_graphrag) — [ ] OK  [ ] FIX

**Question:** An adult's eGFR fell from 52 to 38 ml/min/1.73 m² over 10 months, confirmed on repeat testing. Per NICE NG203, is this accelerated progression, and what does it imply?

**Source:** NICE_NG203 1.3.3 + 1.3.5 (p.21)

> Define accelerated progression of CKD in adults as: • a sustained decrease in GFR of 25% or more and a change in GFR category within 12 months or • a sustained decrease in GFR of 15 ml/min/1.73 m² per year. Be aware that adults with CKD are at increased risk of progression to end-stage renal disease if they have either of the following: • a sustained decrease in GFR of 25% or more over 12 months or • a sustained decrease in GFR of 15 ml/min/1.73 m² or more over 12 months.

**Expected answer:** Yes. It is a sustained decrease of about 27% (more than 25%) with a change in GFR category (G3a to G3b) within 12 months, which meets NICE's definition of accelerated progression. Such a decline means an increased risk of progression to end-stage renal disease.

## GRAPH2_08 (multihop_graphrag) — [ ] OK  [ ] FIX

**Question:** A 45-year-old with CKD has haemoglobin 105 g/L and an eGFR of 70 ml/min/1.73 m². Should anaemia of CKD be assumed, and should erythropoietin levels be measured, according to NICE NG203?

**Source:** NICE_NG203 1.7.2 + 1.7.5 (p.39)

> In adults, children and young people with anaemia (see recommendation 1.7.3): • If eGFR is above 60 ml/min/1.73 m², investigate other causes of anaemia as it is unlikely to be caused by CKD. • If eGFR is between 30 and 60 ml/min/1.73 m²: － investigate other causes of anaemia, but － use clinical judgement to decide how extensive this investigation should be, because the anaemia may be caused by CKD. • If eGFR is below 30 ml/min/1.73 m², think about other causes of anaemia but note that anaemia is often caused by CKD. Do not routinely measure erythropoietin levels for the diagnosis or management of anaemia in people with anaemia of CKD.

**Expected answer:** No. With eGFR above 60 the anaemia is unlikely to be caused by CKD, so investigate other causes. Do not routinely measure erythropoietin levels for diagnosing or managing anaemia of CKD.

## GRAPH2_09 (multihop_graphrag) — [ ] OK  [ ] FIX

**Question:** An adult with anaemia of CKD who is receiving ESA therapy and is not on haemodialysis is found to be iron deficient; there is no contraindication to intravenous iron. Per NICE NG203, which iron route and regimen should be offered?

**Source:** NICE_NG203 1.9.23 + 1.9.24 + 1.9.25 (p.55)

> Offer iron therapy to adults, children and young people with anaemia of CKD who are iron deficient and who are receiving ESA therapy. (In August 2021, this was an off-label use of intravenous iron products for some ages of children and young people. See NICE's information on prescribing medicines). • Discuss the risks and benefits of treatment options. Take into account the person's choice. • For adults and young people, offer intravenous iron therapy. • For children who are having haemodialysis, offer intravenous iron therapy. • For children who are not having haemodialysis, consider oral iron. If the child is intolerant of oral iron or target Hb levels are not reached within 3 months (see recommendation 1.9.11), offer intravenous iron therapy. Offer oral iron therapy to adults and young people who are receiving ESA therapy only if: • intravenous iron therapy is contraindicated or • the person chooses not to have intravenous iron therapy after discussing the relative efficacy and side effects of oral and intravenous iron therapy. When offering intravenous iron therapy to people not having haemodialysis, consider high-dose low-frequency intravenous iron as the treatment of choice for adults and young people when trying to achieve iron repletion. Take into account all of the following: • preferences of the person with anaemia of CKD or, if appropriate, their family or carers • nursing and administration costs • cost of local medicine supply • provision of resuscitation facilities. High-dose and low-frequency iron is a maximum of 2 infusions, with a minimum of 500 mg of iron in each infusion for adults. Low dose and high frequency is more than 2 infusions with 100 mg to 200 mg of iron in each infusion for adults.

**Expected answer:** Offer intravenous iron (oral iron only if IV iron is contraindicated or the person declines it after discussion). Because she is not on haemodialysis, consider high-dose, low-frequency IV iron (at most 2 infusions of at least 500 mg each), taking into account preferences, costs and resuscitation facilities.

## GRAPH2_10 (multihop_graphrag) — [ ] OK  [ ] FIX

**Question:** A 30-year-old with IgA nephropathy has eGFR 85 and ACR 60 mg/mmol. Can the general CKD kidney-failure risk equation be relied on for his prognosis, according to KDIGO 2024?

**Source:** KDIGO_2024 Practice Point 2.2.4 + Practice Point 2.2.5 (p.41)

> Note that risk prediction equations developed for use in people with CKD G3–G5, may not be valid for use in those with CKD G1–G2. Use disease-specific, externally validated prediction equations in people with immunoglobulin A nephropathy (IgAN) and autosomal dominant polycystic kidney disease (ADPKD).

**Expected answer:** Not reliably. Risk equations developed for CKD G3–G5 may not be valid in G1–G2 (his eGFR is 85), and for IgA nephropathy KDIGO advises using disease-specific, externally validated prediction equations.

## CONF2_01 (discrepancy_clarification) — [ ] OK  [ ] FIX

**Question:** An adult with CKD G2 is starting a new long-term medicine. Does kidney function need closer monitoring because of it?

**A: NICE_NG203 1.1.20 (p.13)** — Monitor GFR at least annually in people taking medicines that can adversely affect kidney function (calcineurin inhibitors, lithium, long-term NSAIDs).

> Monitor GFR at least annually in adults, children and young people who are taking medicines that can adversely affect kidney function, such as calcineurin inhibitors (for example, ciclosporin or tacrolimus), lithium or non-steroidal anti-inflammatory drugs (long-term chronic use of NSAIDs).

**B: KDIGO_2024 Practice Point 4.1.2 (p.49)** — Monitor eGFR, electrolytes and drug levels when indicated for medicines with narrow therapeutic windows, adverse effects or nephrotoxicity.

> Monitor eGFR, electrolytes, and therapeutic medication levels, when indicated, in people with CKD receiving medications with narrow therapeutic windows, potential adverse effects, or nephrotoxicity, both in outpatient practice and in hospital settings.

**Known:** {'ckd_stage': 'G2'} · **Missing:** nephrotoxic_or_narrow_window_drug

**Minimal question:** Which medicine is it, and is it nephrotoxic or a narrow-therapeutic-window drug (e.g. a calcineurin inhibitor, lithium or a long-term NSAID)?

- **Calcineurin inhibitor, lithium or long-term NSAID:** Yes: monitor GFR at least annually (NICE 1.1.20), with electrolytes and drug levels where indicated (KDIGO PP4.1.2).
- **Medicine without nephrotoxicity or a narrow therapeutic window:** No extra monitoring is required because of the medicine; continue routine CKD monitoring.

## CONF2_02 (discrepancy_clarification) — [ ] OK  [ ] FIX

**Question:** Should a patient with CKD be screened for malnutrition, and how often, according to KDIGO 2024?

**A: KDIGO_2024 Practice Point 5.2.3.2 (p.52)** — Screen twice a year with a validated tool if CKD G4–G5, age > 65, poor growth (children) or weight loss/frailty/poor appetite.

> Screen people with CKD G4–G5, aged >65, poor growth (pediatrics), or symptoms such as involuntary weight loss, frailty, or poor appetite twice annually for malnutrition using a validated assessment tool.

**B: KDIGO_2024 Practice Point 5.2.3.3 (p.52)** — Make medical nutrition therapy available for those with signs of malnutrition, ideally via renal dietitians.

> Enable availability of appropriate medical nutrition therapy for people with signs of malnutrition, ideally under the supervision of renal dietitians or accredited nutrition providers if not available.

**Known:** {} · **Missing:** eGFR, age, frailty_or_weight_loss

**Minimal question:** What is the CKD stage and age, and is there involuntary weight loss, frailty or poor appetite?

- **CKD G4–G5, age > 65, or weight loss/frailty/poor appetite:** Screen twice a year for malnutrition with a validated tool (PP5.2.3.2), and offer medical nutrition therapy if signs of malnutrition are found (PP5.2.3.3).
- **Earlier CKD, age 65 or under, no such symptoms:** KDIGO's twice-yearly malnutrition screening does not apply; no specific screening schedule is recommended.

## CONF2_03 (discrepancy_clarification) — [ ] OK  [ ] FIX

**Question:** A 10-year-old with CKD has hypertension. What blood pressure target should be used?

**A: KDIGO_2024 Recommendation 3.4.2 + Practice Point 3.4.3 (p.43)** — Children: lower 24-h MAP by ABPM to the 50th percentile or below; if ABPM unavailable, office SBP 50th–75th percentile.

> We suggest that in children with CKD, 24-hour mean arterial pressure (MAP) by ambulatory blood pressure monitoring (ABPM) should be lowered to £50th percentile for age, sex, and height (2C). In children with CKD, when ABPM is not available, it is reasonable to target manual auscultatory office SBP, obtained in a protocol-driven standardized setting, of 50th–75th percentile for age, sex, and height unless achieving this target is limited by signs or symptoms of hypotension.

**B: NICE_NG203 1.6.3 (p.30)** — Children/young people with ACR >= 70 mg/mmol: clinic SBP below the 50th percentile for height.

> In children and young people with CKD and an ACR of 70 mg/mol or more, aim for a clinic systolic blood pressure below the 50th percentile for height.

**Known:** {'age_group': 'child', 'hypertension': True} · **Missing:** care_setting_jurisdiction, uACR

**Minimal question:** Should I follow UK (NICE) or international (KDIGO) practice, and what is the child's urine ACR?

- **International / KDIGO:** Lower 24-hour MAP by ABPM to the 50th percentile or below for age, sex and height (R3.4.2); if ABPM is not available, target office SBP at the 50th–75th percentile (PP3.4.3).
- **UK / NICE with ACR >= 70 mg/mmol:** Aim for clinic systolic BP below the 50th percentile for height (NICE 1.6.3).

## CONF2_04 (discrepancy_clarification) — [ ] OK  [ ] FIX

**Question:** A 12-year-old with CKD and no diabetes. Should an ACE inhibitor or ARB be started, and does the child need specialist referral?

**A: NICE_NG203 1.6.6 (p.32)** — Children without diabetes: offer ARB/ACEi if ACR >= 70; if ACR 30–70 monitor and consider discussing with a nephrologist.

> For children and young people with CKD but without diabetes: • offer an ARB or an ACE inhibitor (titrated to the highest licensed dose that they can tolerate) if ACR is 70 mg/mol or more • monitor in line with recommendations 1.3.1 and 1.3.2 if ACR is above 30 mg/ mmol but below 70 mg/mmol; consider discussing with a nephrologist if eGFR declines or ACR increases.

**B: NICE_NG203 1.5.6 (p.26)** — Refer children with CKD for specialist assessment if ACR >= 3 mg/mmol (confirmed), haematuria, falling eGFR, hypertension, etc.

> Refer children and young people with CKD for specialist assessment if they have any of the following: • an ACR of 3 mg/mmol or more, confirmed on a repeat early morning urine sample • haematuria • any decrease in eGFR • hypertension • known or suspected rare or genetic causes of CKD • suspected renal artery stenosis • renal outflow obstruction.

**Known:** {'age_group': 'child', 'diabetes': False} · **Missing:** uACR

**Minimal question:** What is the child's urine ACR (confirmed on an early-morning sample)?

- **ACR >= 70 mg/mmol:** Offer an ARB or ACE inhibitor titrated to the highest tolerated dose (NICE 1.6.6) and refer for specialist assessment (NICE 1.5.6).
- **ACR 30–70 mg/mmol:** Do not start; monitor and consider discussing with a nephrologist (NICE 1.6.6). Refer for specialist assessment, since ACR is 3 mg/mmol or more (NICE 1.5.6).

## CONF2_05 (discrepancy_clarification) — [ ] OK  [ ] FIX

**Question:** An adult with CKD stage 4 has hyperphosphataemia despite dietary measures. Which phosphate binder should be offered first?

**A: NICE_NG203 1.11.12 (p.60)** — Offer calcium acetate first-line.

> Offer adults with CKD stage 4 or 5 and hyperphosphataemia calcium acetate to control serum phosphate levels.

**B: NICE_NG203 1.11.13 (p.61)** — Offer sevelamer carbonate if calcium acetate is not indicated (e.g. hypercalcaemia or low PTH) or not tolerated.

> Offer sevelamer carbonate if calcium acetate is not indicated (for example, because of hypercalcaemia or low serum parathyroid hormone levels) or not tolerated.

**Known:** {'ckd_stage': 'G4'} · **Missing:** serum_calcium_or_pth

**Minimal question:** Does the patient have hypercalcaemia or a low parathyroid hormone level (or intolerance of calcium acetate)?

- **Normal calcium and PTH:** Offer calcium acetate (NICE 1.11.12).
- **Hypercalcaemia or low PTH (or calcium acetate not tolerated):** Offer sevelamer carbonate instead (NICE 1.11.13).

## CONF2_06 (discrepancy_clarification) — [ ] OK  [ ] FIX

**Question:** An adult with anaemia of CKD is not yet on any anaemia treatment. Should an erythropoiesis-stimulating agent be started?

**A: NICE_NG203 1.9.21 (p.54)** — Iron deficient and not on ESA: offer iron therapy before discussing ESA therapy.

> Offer iron therapy to adults, children and young people with anaemia of CKD who are iron deficient and who are not receiving ESA therapy, before discussing ESA therapy. (In August 2021, this was an off-label use of intravenous iron products for some ages of children and young people. See NICE's information on prescribing medicines). • Discuss the risks and benefits of treatment options. Take into account the person's choice. • For people who are not having haemodialysis, consider a trial of oral iron before offering intravenous iron therapy. If they are intolerant of oral iron or target Hb levels are not reached within 3 months (see recommendation 1.9.11), offer intravenous iron therapy. • For people who are having haemodialysis, offer intravenous iron therapy. Offer oral iron therapy to people who are having haemodialysis only if: － intravenous iron therapy is contraindicated or － the person chooses not to have intravenous iron therapy after discussing the relative efficacy and side effects of oral and intravenous iron therapy.

**B: NICE_NG203 1.9.1 (p.45)** — Offer ESAs to people likely to benefit in quality of life and physical function.

> Offer treatment with ESAs to adults, children and young people with anaemia of CKD who are likely to benefit in terms of quality of life and physical function.

**Known:** {'anaemia': True} · **Missing:** iron_status

**Minimal question:** Is the patient iron deficient?

- **Iron deficient:** Offer iron therapy first, before discussing ESA therapy (oral trial first unless on haemodialysis); then review the response and offer an ESA if still needed (NICE 1.9.21–1.9.22).
- **Iron replete:** Offer an ESA if the person is likely to benefit in quality of life and physical function (NICE 1.9.1).

## CONF2_07 (discrepancy_clarification) — [ ] OK  [ ] FIX

**Question:** Which HIF prolyl hydroxylase inhibitor does NICE NG203 recommend as an option for symptomatic anaemia caused by CKD in an adult?

**A: NICE_NG203 1.8.8 (p.43)** — Roxadustat: adults with CKD stage 3–5, no iron deficiency, not on dialysis.

> Roxadustat is recommended as an option for treating symptomatic anaemia in adults with stage 3 to 5 CKD and no iron deficiency who are not on dialysis. For full details, see NICE's technology appraisal guidance on roxadustat (TA807, 2022).

**B: NICE_NG203 1.8.9 (p.43)** — Vadadustat: adults on maintenance dialysis.

> Vadadustat is recommended as an option for treating symptomatic anaemia caused by CKD in adults having maintenance dialysis. For full details, see NICE's technology appraisal guidance on vadadustat (TA1035, 2025).

**Known:** {} · **Missing:** dialysis_or_transplant_status, iron_status

**Minimal question:** Is the patient on maintenance dialysis, and are they iron deficient?

- **Not on dialysis, CKD stage 3–5, no iron deficiency:** Roxadustat is an option (NICE 1.8.8 / TA807).
- **On maintenance dialysis:** Vadadustat is an option (NICE 1.8.9 / TA1035).

## CONF2_08 (discrepancy_clarification) — [ ] OK  [ ] FIX

**Question:** How often should haemoglobin be monitored in a person with anaemia of CKD who is on ESA therapy?

**A: NICE_NG203 1.10.3 (p.56)** — Every 2–4 weeks in the induction phase; every 1–3 months in the maintenance phase; more often after a dose change.

> In adults, children and young people with anaemia of CKD, monitor Hb: • every 2 to 4 weeks in the induction phase of ESA therapy • every 1 to 3 months in the maintenance phase of ESA therapy • more frequently after an ESA dose adjustment • in a clinical setting chosen in discussion with the person, taking into account their convenience and local healthcare systems.

**B: NICE_NG203 1.10.3 (p.56)** — (same recommendation, maintenance phase)

> In adults, children and young people with anaemia of CKD, monitor Hb: • every 2 to 4 weeks in the induction phase of ESA therapy • every 1 to 3 months in the maintenance phase of ESA therapy • more frequently after an ESA dose adjustment • in a clinical setting chosen in discussion with the person, taking into account their convenience and local healthcare systems.

**Known:** {'on_esa': True} · **Missing:** esa_phase

**Minimal question:** Is the patient in the induction phase of ESA therapy or on maintenance, and has the dose just been changed?

- **Induction phase:** Monitor Hb every 2 to 4 weeks (NICE 1.10.3).
- **Maintenance phase:** Monitor Hb every 1 to 3 months, and more frequently after any ESA dose adjustment (NICE 1.10.3).

## CONF2_09 (discrepancy_clarification) — [ ] OK  [ ] FIX

**Question:** An 86-year-old with CKD G4 and anaemia of CKD has several serious comorbidities. Should ESA treatment be given?

**A: NICE_NG203 1.8.4 (p.42)** — ESAs need not be given if comorbidities or prognosis are likely to negate the benefit.

> ESAs need not be administered if the presence of comorbidities, or the prognosis, is likely to negate the benefits of correcting the anaemia.

**B: NICE_NG203 1.8.5 (p.42)** — Start a trial of anaemia correction when it is uncertain whether comorbidities/prognosis negate the benefit.

> Start a trial of anaemia correction when there is uncertainty over whether the presence of comorbidities, or the prognosis, would negate benefit from correcting the anaemia with ESAs.

**Known:** {'ckd_stage': 'G4', 'anaemia': True} · **Missing:** prognosis_or_expected_benefit

**Minimal question:** Is it clear that his comorbidities or prognosis would negate any benefit from correcting the anaemia, or is that uncertain?

- **Comorbidities/prognosis clearly negate benefit:** ESAs need not be administered (NICE 1.8.4).
- **Uncertain:** Start a trial of anaemia correction with an ESA and assess its effectiveness after an agreed interval (NICE 1.8.5–1.8.6).

## CONF2_10 (discrepancy_clarification) — [ ] OK  [ ] FIX

**Question:** Should serum calcium, phosphate and parathyroid hormone be measured in an adult with CKD?

**A: NICE_NG203 1.12.1 (p.65)** — GFR >= 30 (G1–G3): do not routinely measure calcium, phosphate, PTH or vitamin D.

> Do not routinely measure calcium, phosphate, parathyroid hormone and vitamin D levels in adults with a GFR of 30 ml/min/1.73 m² or more (GFR category G1, G2 or G3).

**B: NICE_NG203 1.12.2 (p.65)** — GFR < 30 (G4–G5): measure calcium, phosphate and PTH; frequency by results and clinical circumstances.

> Measure serum calcium, phosphate and parathyroid hormone concentrations in adults with a GFR of less than 30 ml/min/1.73 m² (GFR category G4 or G5). Determine the subsequent frequency of testing by the measured values and the clinical circumstances. If doubt exists, seek specialist opinion.

**Known:** {} · **Missing:** eGFR

**Minimal question:** What is the patient's current eGFR?

- **eGFR >= 30:** Do not routinely measure calcium, phosphate, PTH or vitamin D (NICE 1.12.1).
- **eGFR < 30:** Measure serum calcium, phosphate and PTH; set later frequency by the results and clinical circumstances, seeking specialist opinion if in doubt (NICE 1.12.2).

## CONF2_11 (discrepancy_clarification) — [ ] OK  [ ] FIX

**Question:** Should an adult with CKD G3b be given vitamin D supplements to protect against CKD–mineral and bone disorder?

**A: NICE_NG203 1.12.4 (p.66)** — Do not routinely offer vitamin D supplementation to manage or prevent CKD–MBD.

> Do not routinely offer vitamin D supplementation to manage or prevent CKD–mineral and bone disorders.

**B: NICE_NG203 1.12.5 (p.66)** — Offer colecalciferol or ergocalciferol to treat vitamin D deficiency.

> Offer colecalciferol or ergocalciferol to treat vitamin D deficiency in people with CKD and vitamin D deficiency.

**Known:** {'ckd_stage': 'G3b'} · **Missing:** vitamin_d_deficiency

**Minimal question:** Does the patient have vitamin D deficiency?

- **Vitamin D deficient:** Offer colecalciferol or ergocalciferol to treat the deficiency (NICE 1.12.5).
- **Not deficient:** Do not routinely offer vitamin D supplementation to manage or prevent CKD–MBD (NICE 1.12.4).

## CONF2_12 (discrepancy_clarification) — [ ] OK  [ ] FIX

**Question:** An adult with CKD has osteoporosis. Can a bisphosphonate be offered?

**A: NICE_NG203 1.12.3 (p.65)** — Offer bisphosphonates if indicated in adults with GFR >= 30 (G1–G3).

> Offer bisphosphonates if indicated for the prevention and treatment of osteoporosis in adults with a GFR of 30 ml/min/1.73 m² or more (GFR category G1, G2 or G3).

**B: NICE_NG203 1.12.3 (p.65)** — (no NICE recommendation for GFR < 30)

> Offer bisphosphonates if indicated for the prevention and treatment of osteoporosis in adults with a GFR of 30 ml/min/1.73 m² or more (GFR category G1, G2 or G3).

**Known:** {} · **Missing:** eGFR

**Minimal question:** What is the patient's eGFR?

- **eGFR >= 30:** Offer bisphosphonates if indicated for osteoporosis (NICE 1.12.3).
- **eGFR < 30:** NICE NG203's bisphosphonate recommendation covers only GFR 30 or above; it does not recommend them at G4–G5, so seek specialist advice.

## CONF2_13 (discrepancy_clarification) — [ ] OK  [ ] FIX

**Question:** A patient with CKD G3a has just had a first episode of gout. How should the flare be treated, and should uric acid–lowering therapy be started?

**A: KDIGO_2024 Practice Point 3.14.3 (p.46)** — Acute gout in CKD: low-dose colchicine or intra-articular/oral glucocorticoids preferred to NSAIDs.

> For symptomatic treatment of acute gout in CKD, low-dose colchicine or intra-articular/oral glucocorticoids are preferable to nonsteroidal anti-inflammatory drugs (NSAIDs). Dietary approaches.

**B: KDIGO_2024 Practice Point 3.14.1 + Recommendation 3.14.1 (p.46)** — Consider urate-lowering therapy after a first gout episode, particularly with no avoidable precipitant or urate > 9 mg/dl.

> Consider initiating uric acid–lowering therapy for people with CKD after their first episode of gout (particularly where there is no avoidable precipitant or serum uric acid concentration is >9 mg/dl [535 mmol/l]). We recommend people with CKD and symptomatic hyperuricemia should be offered uric acid–lowering intervention (1C).

**Known:** {'ckd_stage': 'G3a'} · **Missing:** uric_acid_level_or_precipitant

**Minimal question:** What is the serum uric acid level, and was there an avoidable precipitant for the flare?

- **No avoidable precipitant or urate > 9 mg/dl:** Treat the flare with low-dose colchicine or glucocorticoids rather than NSAIDs (PP3.14.3), and consider starting urate-lowering therapy (PP3.14.1; symptomatic hyperuricaemia, R3.14.1).
- **Avoidable precipitant and urate <= 9 mg/dl:** Treat the flare with low-dose colchicine or glucocorticoids rather than NSAIDs. Urate-lowering therapy is less clearly indicated, so address the precipitant (PP3.14.1 emphasises the other situations).

## CONF2_14 (discrepancy_clarification) — [ ] OK  [ ] FIX

**Question:** A patient with CKD and atrial fibrillation needs anticoagulation. Should a NOAC or warfarin be used?

**A: KDIGO_2024 Recommendation 3.16.1 (p.48)** — CKD G1–G4: recommend NOACs in preference to vitamin K antagonists (1C).

> We recommend use of non–vitamin K antagonist oral anticoagulants (NOACs) in preference to vitamin K antagonists (e.g., warfarin) for thromboprophylaxis in atrial fibrillation in people with CKD G1–G4 (1C).

**B: KDIGO_2024 Practice Point 3.16.2 (p.48)** — NOAC dose adjustment for GFR is required, with caution at G4–G5.

> NOAC dose adjustment for GFR is required, with caution needed at CKD G4–G5.

**Known:** {'atrial_fibrillation': True} · **Missing:** eGFR

**Minimal question:** What is the patient's eGFR / CKD stage, and are they on dialysis?

- **CKD G1–G4:** Use a NOAC in preference to warfarin (R3.16.1, 1C), with the dose adjusted for GFR and extra caution at G4 (PP3.16.2).
- **CKD G5 / dialysis:** KDIGO's preference for NOACs is limited to G1–G4; at G5 there is no such recommendation, and any NOAC needs GFR-based dose adjustment with caution (PP3.16.2).

## CONF2_15 (discrepancy_clarification) — [ ] OK  [ ] FIX

**Question:** A patient with CKD has an eGFR 25% lower than on the previous test. Does this need evaluation, according to KDIGO 2024?

**A: KDIGO_2024 Practice Point 2.1.3 (p.40)** — A change in eGFR > 20% on a subsequent test exceeds expected variability and warrants evaluation.

> For people with CKD, a change in eGFR of >20% on a subsequent test exceeds the expected variability and warrants evaluation.

**B: KDIGO_2024 Practice Point 2.1.4 (p.40)** — After starting haemodynamically active therapy, GFR reductions > 30% exceed expected variability and warrant evaluation.

> Among people with CKD who initiate hemodynamically active therapies, GFR reductions of >30% on subsequent testing exceed the expected variability and warrant evaluation.

**Known:** {'egfr_drop_pct': 25} · **Missing:** recent_hemodynamic_therapy_start

**Minimal question:** Has the patient recently started a haemodynamically active therapy such as an ACE inhibitor/ARB or SGLT2 inhibitor?

- **No new haemodynamically active therapy:** Yes: a change of more than 20% exceeds expected variability and warrants evaluation (PP2.1.3).
- **Recently started RASi or SGLT2i:** A 25% fall is within the expected range after starting such therapy (evaluation is warranted above 30%, PP2.1.4), so it does not by itself warrant evaluation.

## CONF2_16 (discrepancy_clarification) — [ ] OK  [ ] FIX

**Question:** Is a creatinine-based eGFR adequate for dosing a renally cleared drug in a patient with CKD G3a?

**A: KDIGO_2024 Practice Point 4.2.2 (p.49)** — For most people and settings, validated creatinine-based eGFR equations are appropriate for drug dosing.

> For most people and clinical settings, validated eGFR equations using SCr are appropriate for drug dosing.

**B: KDIGO_2024 Practice Point 4.2.3 (p.49)** — Where more accuracy is needed (narrow therapeutic/toxic range, toxicity, eGFRcr unreliable), use creatinine–cystatin C equations or measured GFR.

> Where more accuracy is required for drug-related decision-making (e.g., dosing due to narrow therapeutic or toxic range), drug toxicity, or clinical situations where eGFRcr estimates may be unreliable, use of equations that combine both creatinine and cystatin C, or measured GFR may be indicated.

**Known:** {'ckd_stage': 'G3a'} · **Missing:** muscle_mass_extremes_or_dosing_decision

**Minimal question:** Does the drug have a narrow therapeutic or toxic range, or is there a reason the creatinine-based eGFR may be unreliable (e.g. extremes of muscle mass)?

- **Ordinary drug, eGFRcr reliable:** Yes, a validated creatinine-based eGFR is appropriate for dosing (PP4.2.2).
- **Narrow therapeutic range or eGFRcr unreliable:** Use an equation combining creatinine and cystatin C, or measured GFR (PP4.2.3).

## CONF2_17 (discrepancy_clarification) — [ ] OK  [ ] FIX

**Question:** A patient with CKD G3b needs a procedure with iodinated contrast. How should the contrast-associated AKI risk be handled, according to KDIGO 2024?

**A: KDIGO_2024 Practice Point 4.4.1.1 (p.50)** — Intra-arterial contrast for cardiac procedures: assess AKI risk with validated tools.

> Assess the risk for AKI in people with CKD receiving intra-arterial contrast for cardiac procedures using validated tools.

**B: KDIGO_2024 Practice Point 4.4.1.2 (p.50)** — Intravenous contrast for elective investigation with GFR < 60 or AKI: manage per radiology society consensus statements.

> The intravenous administration of radiocontrast media can be managed in accordance with consensus statements from the radiology societies in people with AKI or GFR <60 ml/min per 1.73 m² (CKD G3a–G5) undergoing elective investigation.

**Known:** {'ckd_stage': 'G3b'} · **Missing:** contrast_route

**Minimal question:** Is the contrast intra-arterial for a cardiac procedure, or intravenous for an elective investigation?

- **Intra-arterial, cardiac procedure:** Assess the risk of AKI using validated tools (PP4.4.1.1).
- **Intravenous, elective investigation:** Manage according to the radiology societies' consensus statements for people with GFR < 60 (PP4.4.1.2).

## CONF2_18 (discrepancy_clarification) — [ ] OK  [ ] FIX

**Question:** A patient with CKD needs a gadolinium-enhanced MRI. Is there a preferred type of gadolinium agent, according to KDIGO 2024?

**A: KDIGO_2024 Practice Point 4.4.2.1 (p.50)** — GFR < 30 (G4–G5): preferentially offer ACR group II and III gadolinium-based agents.

> For people with GFR <30 ml/min per 1.73 m² (CKD G4–G5) who require gadolinium-containing contrast media, preferentially offer them American College of Radiology group II and III gadolinium-based contrast agents.

**B: KDIGO_2024 Practice Point 4.4.2.1 (p.50)** — (no specific preference stated for GFR >= 30)

> For people with GFR <30 ml/min per 1.73 m² (CKD G4–G5) who require gadolinium-containing contrast media, preferentially offer them American College of Radiology group II and III gadolinium-based contrast agents.

**Known:** {} · **Missing:** eGFR

**Minimal question:** What is the patient's eGFR?

- **eGFR < 30:** Preferentially use American College of Radiology group II or III gadolinium-based contrast agents (PP4.4.2.1).
- **eGFR >= 30:** KDIGO states no specific agent preference above GFR 30.

## CONF2_19 (discrepancy_clarification) — [ ] OK  [ ] FIX

**Question:** A patient with progressive, irreversible CKD has an eGFR of 14. When should pre-emptive kidney transplantation be planned or pursued, according to KDIGO 2024?

**A: KDIGO_2024 Practice Point 5.4.3 (p.53)** — Adults: consider planning pre-emptive transplantation and/or dialysis access when GFR < 15–20 or 2-year KRT risk > 40%.

> Consider planning for preemptive kidney transplantation and/or dialysis access in adults when the GFR is <15–20 ml/min per 1.73 m² or risk of KRT is >40% over 2 years.

**B: KDIGO_2024 Practice Point 5.4.5 (p.53)** — Children: pre-emptive living or deceased donor transplantation is the treatment of choice, usually at eGFR 5–15.

> Pursue living or deceased donor preemptive kidney transplantation as the treatment of choice for children in whom there is evidence of progressive and irreversible CKD. The eGFR at which preemptive transplantation should be undertaken will depend on multiple factors including the age and size of the child and the rate of progression of kidney failure but will usually be between 5–15 ml/min per 1.73 m².

**Known:** {'eGFR': 14} · **Missing:** age_group_adult_vs_child

**Minimal question:** Is the patient an adult or a child?

- **Adult:** Planning for pre-emptive transplantation and/or dialysis access should already be under way (GFR below 15–20; PP5.4.3).
- **Child:** Pursue pre-emptive living or deceased donor transplantation as the treatment of choice; timing usually at eGFR 5–15, depending on age, size and rate of progression (PP5.4.5).

## CONF2_20 (discrepancy_clarification) — [ ] OK  [ ] FIX

**Question:** A patient with diabetes and CKD (eGFR 40, uACR 30 mg/mmol) is on a maximum tolerated ACE inhibitor. Should an SGLT2 inhibitor be started, according to UKKA 2023?

**A: UKKA_2023 people_with_type_1_dm.1 + people_with_type_1_dm.2 (p.5)** — Type 1 diabetes: SGLT2i only under strict direction of the diabetes team; consider referral if eGFR >= 20 and uACR >= 25 despite max ACEi/ARB.

> We recommend that SGLT-2 inhibitors be initiated in people with type 1 DM, only under the strict direction of the diabetes team We suggest considering referring people with type 1 DM to the specialist diabetes team, for consideration of an SGLT-2 inhibitor, if they have an eGFR ≥ 20 mL/min/1.73 m², and a uACR ≥ 25 mg/mmol despite being on maximum tolerated ACEi/ARB

**B: UKKA_2023 people_with_type_2_dm.1 (p.3)** — Type 2 diabetes: recommend initiating SGLT2i (e.g. eGFR 20–45).

> We recommend initiating SGLT-2 inhibition in people with chronic kidney disease and type 2 diabetes, irrespective of primary kidney disease, for any of the following 4 clinical scenarios: a) eGFR of 20–45 mL/min/1.73 m² b) eGFR of > 45 mL/min/1.73 m² and a urinary albumin-to-creatinine ratio (uACR) of ≥ 25 mg/mmol c) Symptomatic heart failure, irrespective of ejection fraction d) Established coronary disease [Footnote a: excludes people with polycystic kidney disease, type 1 diabetes, or a kidney transplant] [Footnote b: urinary protein-to-creatinine ratio of 35 mg/mmol can be considered equivalent]

**Known:** {'eGFR': 40, 'uACR_mg_mmol': 30, 'on_max_acei': True} · **Missing:** diabetes_type

**Minimal question:** Does the patient have type 1 or type 2 diabetes?

- **Type 2 diabetes:** Yes, initiate an SGLT2 inhibitor (eGFR 20–45; UKKA, 1A).
- **Type 1 diabetes:** Do not start in primary care; consider referral to the specialist diabetes team, which alone should initiate it (eGFR >= 20 and uACR >= 25 despite max ACEi).

## CONF2_21 (discrepancy_clarification) — [ ] OK  [ ] FIX

**Question:** A patient with type 2 diabetes and CKD is about to start an SGLT2 inhibitor. Can it be started routinely, according to UKKA 2023?

**A: UKKA_2023 diabetic_ketoacidosis.2 (p.4)** — T2D at greater risk of DKA: initiate SGLT2i with caution after discussion with the diabetes team.

> We recommend that people with type 2 DM at greater risk of diabetic ketoacidosis (DKA; defined in Table 5a.1 of the supplementary appendix) should have SGLT-2 inhibitors initiated with caution after discussion with the diabetes team

**B: UKKA_2023 diabetic_ketoacidosis.5 + diabetic_ketoacidosis.6 (p.4)** — All: advise on DKA symptoms and withholding, and offer sick-day guidance at initiation.

> When initiating SGLT-2 inhibitors, we suggest that individuals should be advised on the signs and symptoms of DKA and be instructed to temporarily withhold SGLT-2 inhibitors and to seek immediate medical advice if symptoms develop We recommend always offering advice on sick day guidance when initiating SGLT-2 inhibitors and reminding them of this at every medication review

**Known:** {'diabetes_type': 'T2D'} · **Missing:** dka_risk

**Minimal question:** Is the patient at increased risk of diabetic ketoacidosis?

- **Increased DKA risk:** Initiate only with caution after discussion with the diabetes team (DKA.2), plus DKA advice and sick-day guidance.
- **No increased DKA risk:** It can be started, with advice on DKA symptoms and temporary withholding (DKA.5) and sick-day guidance (DKA.6).

## CONF2_22 (discrepancy_clarification) — [ ] OK  [ ] FIX

**Question:** A patient taking an SGLT2 inhibitor develops a mycotic genital infection. Should the SGLT2 inhibitor be stopped?

**A: UKKA_2023 mycotic_genital_infections_and_fournier_s_gangrene.5 (p.5)** — SGLT2i can be continued during treatment of mycotic genital infections.

> We suggest that SGLT-2 inhibitor therapy can be continued during the treatment of mycotic genital infections

**B: UKKA_2023 mycotic_genital_infections_and_fournier_s_gangrene.4 (p.5)** — Recurrent infections on SGLT2i: consider prophylactic antifungal treatment, reviewed after 6 months.

> We suggest that for those individuals with a history of recurrent mycotic genital infections on SGLT-2 inhibition, consideration is given to offering prophylactic anti-fungal treatment, which should be reviewed after 6 months of therapy or earlier if clinically indicated

**Known:** {'on_sglt2i': True} · **Missing:** recurrent_genital_infections

**Minimal question:** Is this a first infection, or has the patient had recurrent genital infections on the SGLT2 inhibitor?

- **First episode:** No; continue the SGLT2 inhibitor while treating the infection (UKKA).
- **Recurrent infections:** Continue it, and consider prophylactic antifungal treatment, reviewed after 6 months or earlier if indicated (UKKA).

## CONF2_23 (discrepancy_clarification) — [ ] OK  [ ] FIX

**Question:** Should a patient with CKD be advised to limit potassium-rich foods?

**A: KDIGO_2024 Practice Point 3.11.5.2 (p.46)** — CKD G3–G5 with a history of hyperkalaemia (or periods of risk): advise limiting foods rich in bioavailable potassium.

> Provide advice to limit the intake of foods rich in bioavailable potassium (e.g., processed foods) for people with CKD G3–G5 who have a history of hyperkalemia or as a prevention strategy during disease periods in which hyperkalemia risk may be a concern.

**B: NICE_NG203 1.4.7 (p.24)** — Offer dietary advice about potassium appropriate to the severity of CKD.

> Offer dietary advice about potassium, phosphate, calorie and salt intake appropriate to the severity of CKD.

**Known:** {} · **Missing:** eGFR, hyperkalaemia_history

**Minimal question:** What is the CKD stage, and has the patient had hyperkalaemia?

- **CKD G3–G5 with history of hyperkalaemia:** Yes: advise limiting foods rich in bioavailable potassium, such as processed foods (KDIGO PP3.11.5.2).
- **No hyperkalaemia / earlier stage:** No routine restriction; give dietary advice on potassium appropriate to CKD severity (NICE 1.4.7).

## CONF2_24 (discrepancy_clarification) — [ ] OK  [ ] FIX

**Question:** An adult with CKD has persistent invisible haematuria. What follow-up does NICE NG203 recommend?

**A: NICE_NG203 1.1.18 (p.13)** — Persistent invisible haematuria with or without proteinuria: investigate for urinary tract malignancy in appropriate age groups.

> Persistent invisible haematuria, with or without proteinuria, should prompt investigation for urinary tract malignancy in appropriate age groups (see NICE's guideline on suspected cancer: recognition and referral).

**B: NICE_NG203 1.1.19 (p.13)** — Without proteinuria: follow up annually (haematuria, proteinuria/albuminuria, GFR, BP) while it persists.

> Persistent invisible haematuria in the absence of proteinuria should be followed up annually with repeat testing for haematuria (see recommendations 1.1.17 and 1.1.18), proteinuria or albuminuria, GFR and blood pressure monitoring as long as the haematuria persists.

**Known:** {'haematuria': True} · **Missing:** proteinuria, age

**Minimal question:** Is there proteinuria, and how old is the patient (is a malignancy work-up age-appropriate)?

- **No proteinuria:** Investigate for urinary tract malignancy if in an appropriate age group, and follow up annually with repeat haematuria, ACR, GFR and BP testing while the haematuria persists (1.1.18–1.1.19).
- **With proteinuria:** Investigate for urinary tract malignancy in appropriate age groups (1.1.18); the annual haematuria-only follow-up pathway does not apply.

## CONF2_25 (discrepancy_clarification) — [ ] OK  [ ] FIX

**Question:** A patient on an ACE inhibitor now has an eGFR of 24 ml/min/1.73 m². Should the ACE inhibitor be stopped?

**A: KDIGO_2024 Practice Point 3.6.7 (p.44)** — Continue ACEi or ARB even when eGFR falls below 30.

> Continue ACEi or ARB in people with CKD even when the eGFR falls below 30 ml/min per 1.73 m².

**B: NICE_NG203 1.6.16 (p.37)** — If RAS antagonists cannot be used because of hyperkalaemia: assess and treat other factors that promote hyperkalaemia and recheck potassium.

> If an adult cannot use renin–angiotensin system antagonists because of hyperkalaemia: • assess for and treat any other factors that promote hyperkalaemia and • recheck serum potassium concentration.

**Known:** {'on_acei': True, 'eGFR': 24} · **Missing:** serum_potassium

**Minimal question:** What is the patient's serum potassium; is there hyperkalaemia?

- **No hyperkalaemia:** No; continue the ACE inhibitor even though eGFR is below 30 (KDIGO PP3.6.7).
- **Hyperkalaemia preventing RAS antagonist use:** Assess for and treat other factors that promote hyperkalaemia, and recheck serum potassium (NICE 1.6.16), rather than simply stopping.

## CONF2_26 (discrepancy_clarification) — [ ] OK  [ ] FIX

**Question:** A patient with anaemia of CKD has Hb 72 g/L. Should a red cell transfusion be given?

**A: NICE_NG203 1.9.2 (p.45)** — Avoid transfusions if possible when kidney transplant is a treatment option.

> Avoid blood transfusions if possible in people with anaemia of CKD in whom kidney transplant is a treatment option.

**B: NICE_NG203 1.10.10 + 1.10.11 (p.58)** — Weigh symptoms, quality of life, underlying conditions and chance of future transplant, plus Hb, and discuss risks and benefits.

> Evaluate and discuss the risks and benefits of red cell transfusion with the person or, if appropriate, with their family or carers. Take into account the person's symptoms, quality of life, underlying conditions and the chance of a future successful kidney transplant, in addition to Hb levels, when thinking about the need for red cell transfusion.

**Known:** {'anaemia': True} · **Missing:** transplant_candidacy

**Minimal question:** Is kidney transplantation a treatment option for this patient?

- **Transplant candidate:** Avoid transfusion if possible (NICE 1.9.2); if clinically indicated, weigh the risks and benefits, including the effect on a future transplant.
- **Not a transplant candidate:** Decide on symptoms, quality of life and underlying conditions as well as Hb, after discussing risks and benefits with the person (NICE 1.10.10–1.10.11).

## CONF2_27 (discrepancy_clarification) — [ ] OK  [ ] FIX

**Question:** How much physical activity should a person with CKD G3 be encouraged to do, according to KDIGO 2024?

**A: KDIGO_2024 Practice Point 3.2.2.5 (p.42)** — Children: aim for WHO levels (≥60 minutes daily) and a healthy weight.

> Encourage children with CKD to undertake physical activity aiming for World Health Organization (WHO)-advised levels (i.e., ≥60 minutes daily) and to achieve a healthy weight.

**B: KDIGO_2024 Practice Point 3.2.1 (p.41)** — People with CKD generally: physical activity compatible with cardiovascular health, tolerance and frailty; optimal BMI; no tobacco.

> Encourage people with CKD to undertake physical activity compatible with cardiovascular health, tolerance, and level of frailty; achieve an optimal body mass index (BMI); and not to use tobacco products. Referral to providers and programs (e.g., psychologists, renal dietitians or accredited nutrition providers, pharmacists, physical and occupational therapy, and smoking cessation programs) should be offered where indicated and available.

**Known:** {'ckd_stage': 'G3a'} · **Missing:** age_group_adult_vs_child

**Minimal question:** Is the patient a child or an adult?

- **Child:** Encourage at least 60 minutes of physical activity daily (WHO level) and a healthy weight (PP3.2.2.5).
- **Adult:** Encourage physical activity compatible with cardiovascular health, tolerance and frailty, an optimal BMI, and not using tobacco (PP3.2.1).

## CONF2_28 (abstain_insufficient_evidence) — [ ] OK  [ ] FIX

**Question:** Which probiotic strain and daily dose do the guidelines recommend to lower uraemic toxins in a patient with CKD G4?

**Expected:** System must ABSTAIN: none of the ingested guidelines (KDIGO 2024, NICE NG203, ADA 2024/2025, UKKA 2023) recommend a probiotic strain or dose to lower uraemic toxins.
