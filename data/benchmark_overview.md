# CKD Benchmark Overview (48 Cases)

- **Total Cases:** 48
- **Standard Single-Guideline RAG (`RAG_01`–`RAG_10`):** 10
- **Multi-Hop GraphRAG (`GRAPH_01`–`GRAPH_10`):** 10
- **Cross-Guideline Discrepancy & Clarification (`CONF_01`–`CONF_28`):** 28

## Summary of Real Discrepancies Found Across Your 5 PDFs

| Case ID | Type | Guidelines Compared (Pages) | Core Discrepancy | Missing Fact to Clarify |
| :--- | :--- | :--- | :--- | :--- |
| CONF_01 | Genuine disagreement | KDIGO_2024 (p.42) vs NICE_NG203 (p.24) | Maintain protein intake of 0.8 g/kg/day in adults with CKD G3–G5 ... vs Do not offer low-protein diets (<0.6 to 0.8 g/kg/day) to adults w... | frailty_or_metabolic_instability |
| CONF_02 | Evidence difference | KDIGO_2024 (p.43) vs NICE_NG203 (p.30) | Target SBP <120 mmHg when tolerated using standardized office BP ... vs Aim for clinic SBP <140 mmHg if ACR <70 mg/mmol, or <130 mmHg if ... | uACR, frailty_or_fall_risk |
| CONF_03 | Applicability difference | UKKA_2023 (p.3) vs NICE_NG203 (p.33) | Suggests considering SGLT2i initiation even when eGFR < 20 mL/min... vs Recommends SGLT2i initiation only for eGFR 20 to <45, or 45–90 wi... | dialysis_or_transplant_status, already_on_sglt2i |
| CONF_04 | Applicability difference | ADA_2025 (p.2) vs NICE_NG203 (p.33) | Recommends SGLT2i in T2D + CKD if eGFR >= 20 regardless of UACR (... vs For eGFR 45–90, requires either ACR >= 22.6 mg/mmol OR type 2 dia... | diabetes_type, uACR |
| CONF_05 | Applicability difference | ADA_2025 (p.2) vs NICE_NG203 (p.33) | Recommends ns-MRA if eGFR >= 25 and albuminuria (monitor K+); SGL... vs Finerenone is recommended only as add-on to BOTH ACEi/ARB AND an ... | currently_on_sglt2i_or_unsuitable, serum_potassium |
| CONF_06 | Temporal difference | ADA_2024 (p.2) vs ADA_2025 (p.2) | ADA 2024 gave Grade B for UACR normal to 200 mg/g.... vs ADA 2025 unified and upgraded to Grade A for all eGFR >= 20 regar... | guideline_version_preference |
| CONF_07 | Temporal difference | ADA_2024 (p.2) vs ADA_2025 (p.2) | ADA 2024 stated 'consider use of... a glucagon-like peptide 1 ago... vs ADA 2025 upgraded to a standalone Grade A recommendation ('is rec... | glycemic_or_cv_goal |
| CONF_08 | Temporal difference | ADA_2024 (p.2) vs ADA_2025 (p.2) | ADA 2024 said 'Periodically monitor'.... vs ADA 2025 specifies 'at routine visits and 7–14 days after initiat... | jurisdiction_or_care_setting |
| CONF_09 | Temporal difference | ADA_2024 (p.1) vs ADA_2025 (p.1) | ADA 2024 said 'Optimize blood pressure control' without a numeric... vs ADA 2025 explicitly specifies '(aim for <130/80 mmHg)'.... | guideline_version_or_organization |
| CONF_10 | Context difference | NICE_NG203 (p.33) vs KDIGO_2024 (p.43) | In adults without diabetes and ACR >=70 mg/mmol, refer for nephro... vs Recommends starting RASi for CKD with moderately-to-severely incr... | care_setting_jurisdiction |
| CONF_11 | Applicability difference | UKKA_2023 (p.3) vs KDIGO_2024 (p.103) | In T2D with eGFR 20–45: Grade 1A. Without DM and uACR <25 mg/mmol... vs In adults without diabetes, eGFR 20–45 and uACR <200 mg/g (<20 mg... | diabetes_status |
| CONF_12 | Applicability difference | KDIGO_2024 (p.119) vs NICE_NG203 (p.38) | Age >=50 with CKD: statin recommended (1A/1B). Age 18–49: statin ... vs NICE links lipid-lowering to QRISK/atorvastatin 20 mg criteria ra... | age, dialysis_or_transplant_status, cvd_or_diabetes |
| CONF_13 | Applicability difference | NICE_NG203 (p.37) vs KDIGO_2024 (p.44) | Do not routinely offer a RAS antagonist if pretreatment serum pot... vs Hyperkalemia can often be managed with K+-lowering measures rathe... | modifiable_hyperkalemia_causes, albuminuria_or_hf_indication |
| CONF_14 | Context difference | ADA_2025 (p.2) vs KDIGO_2024 (p.41) | Refer if eGFR <30 mL/min/1.73m2, continuously increasing UACR, or... vs Uses a 5-year kidney failure risk of 3%–5% (KFRE) in addition to ... | eGFR, 5_year_KFRE, uACR_trend |
| CONF_15 | Applicability difference | ADA_2025 (p.1) vs NICE_NG203 (p.32) | Not recommended if normal BP, normal UACR (<30 mg/g), and normal ... vs In adults with CKD and diabetes, offer ARB/ACEi if ACR is 3 mg/mm... | hypertension_status, eGFR |
| CONF_16 | Applicability difference | ADA_2025 (p.2) vs NICE_NG203 (p.37) | Continue RAS blockade for mild-to-moderate increases in serum cre... vs Do not modify dose if eGFR decrease <25% or serum creatinine incr... | volume_depletion_signs, serum_potassium |
| CONF_17 | Applicability difference | UKKA_2023 (p.4) vs NICE_NG203 (p.37) | Individuals initiated on an SGLT2i do NOT routinely require early... vs Requires repeat eGFR/K+ at 1–2 weeks if starting/increasing RASi ... | concurrent_rasi_initiation_or_hypovolemia_risk |
| CONF_18 | Applicability difference | UKKA_2023 (p.4) vs ADA_2025 (p.2) | Reduce SU/meglitinide by 50% or insulin by 20% if HbA1c <58 mmol/... vs Recommends SGLT2i for cardio-renal protection independently of ba... | current_glucose_meds, HbA1c, eGFR |
| CONF_19 | Context difference | UKKA_2023 (p.4) vs KDIGO_2024 (p.44) | Advises against ketogenic diet (2C); consider withholding SGLT2i ... vs General continuation guidance without specific Ramadan/ketogenic ... | fasting_or_ketogenic_diet, age_or_diuretic_use |
| CONF_20 | Applicability difference | UKKA_2023 (p.4) vs ADA_2025 (p.2) | Suggests avoiding initiation in active foot disease (infection, u... vs Recommends SGLT2i in T2D + CKD with eGFR >= 20 without listing ac... | already_on_sglt2i_vs_naive, diabetes_status |
| CONF_21 | Applicability difference | ADA_2025 (p.1) vs NICE_NG203 (p.32) | ACEi/ARB recommended only in NONPREGNANT people; avoid potentiall... vs General adult recommendation to offer ARB/ACEi without explicit c... | pregnancy_status, reliable_contraception |
| CONF_22 | Applicability difference | KDIGO_2024 (p.121) vs NICE_NG203 (p.38) | Recommends oral low-dose aspirin for secondary prevention in CKD ... vs Offer antiplatelet medicines for secondary CVD prevention in CKD,... | primary_vs_secondary_prevention, dual_antiplatelet_or_bleeding_risk |
| CONF_23 | Evidence difference | UKKA_2023 (p.3) vs KDIGO_2024 (p.103) | Explicitly excludes people with polycystic kidney disease from th... vs Notes meta-analysis showed no significant subgroup interaction by... | heart_failure_or_t2d_comorbidity |
| CONF_24 | Applicability difference | KDIGO_2024 (p.36) vs NICE_NG203 (p.8) | Recommends eGFRcr-cys when eGFRcr is less accurate and GFR affect... vs Warns about extremes of muscle mass; recommends measured GFR (51C... | muscle_mass_extremes_or_dosing_decision |
| CONF_25 | Context difference | ADA_2025 (p.3) vs NICE_NG203 (p.9) | Dipstick screening is susceptible to false-negatives/positives an... vs Do not use reagent strips unless capable of specifically measurin... | age_group_adult_vs_child, dipstick_type |
| CONF_26 | Applicability difference | NICE_NG203 (p.36) vs ADA_2025 (p.1) | Do not offer a combination of renin-angiotensin system antagonist... vs Recommends either an ACE inhibitor OR an ARB (not combined).... | persistent_albuminuria_above_300 |
| CONF_27 | Applicability difference | ADA_2025 (p.2) vs NICE_NG203 (p.18) | G3a + A3 (>=300 mg/g): 'Treat and refer' — monitor 3 times per ye... vs NICE NG203 specifies monitoring frequency by GFR + ACR category (... | rapid_progression_or_aki_history |
| CONF_28 | ABSTAIN | None | Out-of-scope / unsupported herbal dosing | N/A (must abstain) |
