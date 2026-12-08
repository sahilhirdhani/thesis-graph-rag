"""
make_benchmark2.py — builds data/benchmark2_48.json, a second, held-out test set for pipeline v2.

Why: v2's planner changes were made after reading v1's failures on benchmark_48, so benchmark_48
can no longer test v2 fairly. This set has the same composition (10 standard RAG, 10 multi-hop,
27 clarification/discrepancy, 1 abstain), and is written from recommendations that NO case in
benchmark_48 or the dev set cites (see USED below), so v2 meets new questions on new guideline text.

How the cases were written (state this in the thesis):
  * Each case is grounded in specific recommendations of the ingested guidelines (KDIGO 2024,
    NICE NG203, ADA 2024/2025, UKKA 2023). The verbatim passages and page numbers are copied from
    data/processed/recommendations.jsonl (extracted from the guideline PDFs), not typed by hand.
  * Questions, expected answers and clarification factors were drafted with an LLM (Claude) from
    the guideline text and must be reviewed by the author against the PDFs before use.
  * They were written from the guideline text only: not from the graph's rules, the planner's
    behaviour or any system output. No system has been run on them before the v2 freeze.

Run:   python src/eval/make_benchmark2.py         -> data/benchmark2_48.json (+ checks)
Location: <project>/src/eval/make_benchmark2.py
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
RECS = {json.loads(l)["id"]: json.loads(l) for l in
        (ROOT / "data" / "processed" / "recommendations.jsonl").read_text(encoding="utf-8").splitlines() if l.strip()}
GID = {"kdigo_2024": "KDIGO_2024", "nice_ng203": "NICE_NG203", "ada_2024": "ADA_2024", "ada_2025": "ADA_2025",
       "ukka_2023": "UKKA_2023"}
UKKA_SHORT = lambda lid: lid.replace("implementation.", "").replace("use.", "")  # noqa: E731


def sec(rid: str) -> str:
    src, lid = rid.split(":", 1)
    if src == "kdigo_2024":
        return ("Practice Point " + lid[2:]) if lid.startswith("PP") else ("Recommendation " + lid[1:])
    return UKKA_SHORT(lid) if src == "ukka_2023" else lid


def passage(*rids: str) -> str:
    return " ".join(RECS[r]["text"].strip() for r in rids)


def side(rule: str, *rids: str) -> dict:
    src = rids[0].split(":")[0]
    return {"id": GID[src], "page": RECS[rids[0]]["page"], "section": " + ".join(sec(r) for r in rids),
            "rule": rule, "verbatim_passage": passage(*rids), "rec_ids": list(rids)}


def rag(cid, q, rid, answer):
    src = rid.split(":")[0]
    return {"case_id": cid, "category": "standard_rag", "hops": 1, "query": q, "guideline": GID[src],
            "page": RECS[rid]["page"], "section": sec(rid), "verbatim_passage": passage(rid),
            "expected_answer": answer, "requires_clarification": False, "rec_ids": [rid]}


def graph(cid, q, rids, answer, hops=2):
    src = rids[0].split(":")[0]
    return {"case_id": cid, "category": "multihop_graphrag", "hops": hops, "query": q, "guideline": GID[src],
            "page": RECS[rids[0]]["page"], "section": " + ".join(sec(r) for r in rids),
            "verbatim_passage": passage(*rids), "expected_answer": answer, "requires_clarification": False,
            "rec_ids": list(rids)}


def conf(cid, dtype, q, a, b, known, missing, question, outcomes):
    return {"case_id": cid, "category": "discrepancy_clarification", "disagreement_type": dtype, "query": q,
            "guideline_a": a, "guideline_b": b, "patient_known": known, "missing_factors": missing,
            "minimal_clarification_question": question, "expected_outcomes": outcomes,
            "requires_clarification": True}


CASES = [
    # ------------------------------------------------------------------ standard RAG (10)
    rag("RAG2_01", "According to NICE NG203, what should adults be advised about eating before a blood test for eGFRcreatinine, "
        "and how quickly should the sample reach the laboratory?", "nice_ng203:1.1.4",
        "Advise not to eat any meat in the 12 hours before the test, and make sure the sample is received and processed "
        "by the laboratory within 12 hours of venepuncture."),
    rag("RAG2_02", "Per NICE NG203, how should a first eGFR result below 60 ml/min/1.73 m² in an adult who has never been "
        "tested before be confirmed?", "nice_ng203:1.1.8",
        "Repeat the test within 2 weeks to confirm it, allowing for about ±5% biological and analytical variability of serum creatinine."),
    rag("RAG2_03", "Does NICE NG203 recommend vitamin C, folic acid or carnitine supplements to help treat anaemia of CKD?",
        "nice_ng203:1.8.10", "No. NICE says not to prescribe vitamin C, folic acid or carnitine as adjuvants specifically "
        "for treating anaemia of CKD."),
    rag("RAG2_04", "According to NICE NG203, should age, ethnicity or obesity on their own be used as reasons to test someone for CKD?",
        "nice_ng203:1.1.24", "No. Age, gender, ethnicity, and obesity without metabolic syndrome, diabetes or hypertension "
        "should not be used as risk factors indicating testing for CKD."),
    rag("RAG2_05", "According to KDIGO 2024, can CKD be diagnosed from a single abnormal eGFR or ACR result?",
        "kdigo_2024:PP1.1.3.2", "No. Chronicity should not be assumed from a single abnormal eGFR or ACR, because it may "
        "reflect a recent AKI or acute kidney disease; chronicity requires at least 3 months."),
    rag("RAG2_06", "What does KDIGO 2024 say about kidney biopsy for evaluating the cause of CKD?", "kdigo_2024:R1.1.4.1",
        "KDIGO suggests kidney biopsy as an acceptable, safe diagnostic test to evaluate the cause and guide treatment "
        "decisions when clinically appropriate (2D)."),
    rag("RAG2_07", "Does KDIGO 2024 support PCSK-9 inhibitors in people with CKD?", "kdigo_2024:PP3.15.1.4",
        "Yes: consider prescribing PCSK-9 inhibitors to people with CKD who have an indication for their use (practice point)."),
    rag("RAG2_08", "According to UKKA 2023, what should people taking an SGLT2 inhibitor be told about Fournier's gangrene?",
        "ukka_2023:implementation.mycotic_genital_infections_and_fournier_s_gangrene.6",
        "Following the MHRA warning, counsel everyone on the symptoms of Fournier's gangrene, and advise them to stop the "
        "SGLT2 inhibitor and seek urgent help if such symptoms develop."),
    rag("RAG2_09", "According to ADA 2025, how often should UACR and eGFR be monitored in people with established CKD?",
        "ada_2025:11.1b", "1 to 4 times per year, depending on the stage of the kidney disease."),
    rag("RAG2_10", "What does KDIGO 2024 advise about over-the-counter medicines and herbal remedies in people with CKD?",
        "kdigo_2024:PP4.1.3", "Review and limit the use of over-the-counter medicines and dietary or herbal remedies that "
        "may be harmful for people with CKD."),

    # ------------------------------------------------------------------ multi-hop (10)
    graph("GRAPH2_01", "A 58-year-old had stage 3 acute kidney injury 6 months ago; his eGFR has returned to baseline. "
          "According to NICE NG203, does he need follow-up for CKD, for how long, and with which tests?",
          ["nice_ng203:1.1.25", "nice_ng203:1.1.21"],
          "Yes. Monitor for development or progression of CKD for at least 3 years after AKI, and longer because it was "
          "stage 3 AKI, even though eGFR has recovered. Previous AKI is a risk factor for which NICE offers CKD testing with "
          "eGFRcreatinine and ACR."),
    graph("GRAPH2_02", "A patient with anaemia of CKD also has clinically relevant secondary hyperparathyroidism. The team "
          "is considering an androgen to raise haemoglobin. What does NICE NG203 advise?",
          ["nice_ng203:1.8.11", "nice_ng203:1.8.12"],
          "Do not use androgens to treat anaemia of CKD. Instead, treat the clinically relevant secondary hyperparathyroidism, "
          "which NICE recommends to improve the management of the anaemia."),
    graph("GRAPH2_03", "An adult with CKD G4 (eGFR 22) had vitamin D deficiency, which has now been corrected, but symptoms of "
          "CKD–mineral and bone disorder persist. According to NICE NG203, what should be offered and what monitoring is needed?",
          ["nice_ng203:1.12.6", "nice_ng203:1.12.7"],
          "Offer alfacalcidol or calcitriol (GFR below 30, deficiency corrected, symptoms persisting), and monitor serum "
          "calcium and phosphate while the person takes it."),
    graph("GRAPH2_04", "A 79-year-old with CKD G5 (eGFR 11) tells you he does not want dialysis or a transplant. "
          "What does KDIGO 2024 advise?", ["kdigo_2024:PP5.5.1", "kdigo_2024:PP5.5.2"],
          "Make sure he has been informed about the options for kidney replacement therapy and comprehensive conservative "
          "care, and support comprehensive conservative management as an option since he chooses not to pursue KRT."),
    graph("GRAPH2_05", "A 34-year-old woman with type 2 diabetes and CKD (eGFR 50, uACR 40 mg/mmol) is about to start an "
          "SGLT2 inhibitor. According to UKKA 2023, what counselling should she receive about genital infections and pregnancy?",
          ["ukka_2023:implementation.mycotic_genital_infections_and_fournier_s_gangrene.1",
           "ukka_2023:implementation.mycotic_genital_infections_and_fournier_s_gangrene.2",
           "ukka_2023:implementation.mycotic_genital_infections_and_fournier_s_gangrene.3",
           "ukka_2023:implementation.children_pregnancy_and_breastfeeding.1"],
          "Before starting, counsel her on the risk of mycotic genital infections, on self-care and genital hygiene, and on "
          "the symptoms and how to seek help. As a woman of child-bearing potential, also counsel her before conception on "
          "the risks of SGLT2 inhibitors in pregnancy.", hops=3),
    graph("GRAPH2_06", "A haemodialysis patient with anaemia of CKD has not reached the aspirational Hb range despite 320 IU/kg "
          "per week of subcutaneous epoetin; intercurrent illness and blood loss have been excluded, and a haematological "
          "disorder is suspected. Per NICE NG203, how is this classified and what should be considered?",
          ["nice_ng203:1.10.4", "nice_ng203:1.10.9"],
          "This is ESA resistance (aspirational Hb not achieved despite at least 300 IU/kg/week subcutaneous epoetin, after "
          "other causes are excluded). Consider referring to a haematology service, particularly because an underlying "
          "haematological disorder is suspected."),
    graph("GRAPH2_07", "An adult's eGFR fell from 52 to 38 ml/min/1.73 m² over 10 months, confirmed on repeat testing. "
          "Per NICE NG203, is this accelerated progression, and what does it imply?",
          ["nice_ng203:1.3.3", "nice_ng203:1.3.5"],
          "Yes. It is a sustained decrease of about 27% (more than 25%) with a change in GFR category (G3a to G3b) within 12 "
          "months, which meets NICE's definition of accelerated progression. Such a decline means an increased risk of "
          "progression to end-stage renal disease."),
    graph("GRAPH2_08", "A 45-year-old with CKD has haemoglobin 105 g/L and an eGFR of 70 ml/min/1.73 m². Should anaemia of CKD "
          "be assumed, and should erythropoietin levels be measured, according to NICE NG203?",
          ["nice_ng203:1.7.2", "nice_ng203:1.7.5"],
          "No. With eGFR above 60 the anaemia is unlikely to be caused by CKD, so investigate other causes. Do not routinely "
          "measure erythropoietin levels for diagnosing or managing anaemia of CKD."),
    graph("GRAPH2_09", "An adult with anaemia of CKD who is receiving ESA therapy and is not on haemodialysis is found to be "
          "iron deficient; there is no contraindication to intravenous iron. Per NICE NG203, which iron route and regimen "
          "should be offered?", ["nice_ng203:1.9.23", "nice_ng203:1.9.24", "nice_ng203:1.9.25"],
          "Offer intravenous iron (oral iron only if IV iron is contraindicated or the person declines it after discussion). "
          "Because she is not on haemodialysis, consider high-dose, low-frequency IV iron (at most 2 infusions of at least "
          "500 mg each), taking into account preferences, costs and resuscitation facilities.", hops=3),
    graph("GRAPH2_10", "A 30-year-old with IgA nephropathy has eGFR 85 and ACR 60 mg/mmol. Can the general CKD kidney-failure "
          "risk equation be relied on for his prognosis, according to KDIGO 2024?",
          ["kdigo_2024:PP2.2.4", "kdigo_2024:PP2.2.5"],
          "Not reliably. Risk equations developed for CKD G3–G5 may not be valid in G1–G2 (his eGFR is 85), and for IgA "
          "nephropathy KDIGO advises using disease-specific, externally validated prediction equations."),

    # ------------------------------------------------------------------ clarification / discrepancy (27)
    conf("CONF2_01", "Conditional recommendation",
         "An adult with CKD G2 is starting a new long-term medicine. Does kidney function need closer monitoring because of it?",
         side("Monitor GFR at least annually in people taking medicines that can adversely affect kidney function (calcineurin inhibitors, lithium, long-term NSAIDs).",
              "nice_ng203:1.1.20"),
         side("Monitor eGFR, electrolytes and drug levels when indicated for medicines with narrow therapeutic windows, adverse effects or nephrotoxicity.",
              "kdigo_2024:PP4.1.2"),
         {"ckd_stage": "G2"}, ["nephrotoxic_or_narrow_window_drug"],
         "Which medicine is it, and is it nephrotoxic or a narrow-therapeutic-window drug (e.g. a calcineurin inhibitor, lithium or a long-term NSAID)?",
         {"Calcineurin inhibitor, lithium or long-term NSAID": "Yes: monitor GFR at least annually (NICE 1.1.20), with electrolytes and drug levels where indicated (KDIGO PP4.1.2).",
          "Medicine without nephrotoxicity or a narrow therapeutic window": "No extra monitoring is required because of the medicine; continue routine CKD monitoring."}),
    conf("CONF2_02", "Conditional recommendation",
         "Should a patient with CKD be screened for malnutrition, and how often, according to KDIGO 2024?",
         side("Screen twice a year with a validated tool if CKD G4–G5, age > 65, poor growth (children) or weight loss/frailty/poor appetite.",
              "kdigo_2024:PP5.2.3.2"),
         side("Make medical nutrition therapy available for those with signs of malnutrition, ideally via renal dietitians.",
              "kdigo_2024:PP5.2.3.3"),
         {}, ["eGFR", "age", "frailty_or_weight_loss"],
         "What is the CKD stage and age, and is there involuntary weight loss, frailty or poor appetite?",
         {"CKD G4–G5, age > 65, or weight loss/frailty/poor appetite": "Screen twice a year for malnutrition with a validated tool (PP5.2.3.2), and offer medical nutrition therapy if signs of malnutrition are found (PP5.2.3.3).",
          "Earlier CKD, age 65 or under, no such symptoms": "KDIGO's twice-yearly malnutrition screening does not apply; no specific screening schedule is recommended."}),
    conf("CONF2_03", "Guideline difference",
         "A 10-year-old with CKD has hypertension. What blood pressure target should be used?",
         side("Children: lower 24-h MAP by ABPM to the 50th percentile or below; if ABPM unavailable, office SBP 50th–75th percentile.",
              "kdigo_2024:R3.4.2", "kdigo_2024:PP3.4.3"),
         side("Children/young people with ACR >= 70 mg/mmol: clinic SBP below the 50th percentile for height.", "nice_ng203:1.6.3"),
         {"age_group": "child", "hypertension": True}, ["care_setting_jurisdiction", "uACR"],
         "Should I follow UK (NICE) or international (KDIGO) practice, and what is the child's urine ACR?",
         {"International / KDIGO": "Lower 24-hour MAP by ABPM to the 50th percentile or below for age, sex and height (R3.4.2); if ABPM is not available, target office SBP at the 50th–75th percentile (PP3.4.3).",
          "UK / NICE with ACR >= 70 mg/mmol": "Aim for clinic systolic BP below the 50th percentile for height (NICE 1.6.3)."}),
    conf("CONF2_04", "Conditional recommendation",
         "A 12-year-old with CKD and no diabetes. Should an ACE inhibitor or ARB be started, and does the child need specialist referral?",
         side("Children without diabetes: offer ARB/ACEi if ACR >= 70; if ACR 30–70 monitor and consider discussing with a nephrologist.",
              "nice_ng203:1.6.6"),
         side("Refer children with CKD for specialist assessment if ACR >= 3 mg/mmol (confirmed), haematuria, falling eGFR, hypertension, etc.",
              "nice_ng203:1.5.6"),
         {"age_group": "child", "diabetes": False}, ["uACR"], "What is the child's urine ACR (confirmed on an early-morning sample)?",
         {"ACR >= 70 mg/mmol": "Offer an ARB or ACE inhibitor titrated to the highest tolerated dose (NICE 1.6.6) and refer for specialist assessment (NICE 1.5.6).",
          "ACR 30–70 mg/mmol": "Do not start; monitor and consider discussing with a nephrologist (NICE 1.6.6). Refer for specialist assessment, since ACR is 3 mg/mmol or more (NICE 1.5.6)."}),
    conf("CONF2_05", "Conditional recommendation",
         "An adult with CKD stage 4 has hyperphosphataemia despite dietary measures. Which phosphate binder should be offered first?",
         side("Offer calcium acetate first-line.", "nice_ng203:1.11.12"),
         side("Offer sevelamer carbonate if calcium acetate is not indicated (e.g. hypercalcaemia or low PTH) or not tolerated.",
              "nice_ng203:1.11.13"),
         {"ckd_stage": "G4"}, ["serum_calcium_or_pth"],
         "Does the patient have hypercalcaemia or a low parathyroid hormone level (or intolerance of calcium acetate)?",
         {"Normal calcium and PTH": "Offer calcium acetate (NICE 1.11.12).",
          "Hypercalcaemia or low PTH (or calcium acetate not tolerated)": "Offer sevelamer carbonate instead (NICE 1.11.13)."}),
    conf("CONF2_06", "Conditional recommendation",
         "An adult with anaemia of CKD is not yet on any anaemia treatment. Should an erythropoiesis-stimulating agent be started?",
         side("Iron deficient and not on ESA: offer iron therapy before discussing ESA therapy.", "nice_ng203:1.9.21"),
         side("Offer ESAs to people likely to benefit in quality of life and physical function.", "nice_ng203:1.9.1"),
         {"anaemia": True}, ["iron_status"],
         "Is the patient iron deficient?",
         {"Iron deficient": "Offer iron therapy first, before discussing ESA therapy (oral trial first unless on haemodialysis); "
                            "then review the response and offer an ESA if still needed (NICE 1.9.21–1.9.22).",
          "Iron replete": "Offer an ESA if the person is likely to benefit in quality of life and physical function (NICE 1.9.1)."}),
    conf("CONF2_07", "Applicability difference",
         "Which HIF prolyl hydroxylase inhibitor does NICE NG203 recommend as an option for symptomatic anaemia caused by CKD in an adult?",
         side("Roxadustat: adults with CKD stage 3–5, no iron deficiency, not on dialysis.", "nice_ng203:1.8.8"),
         side("Vadadustat: adults on maintenance dialysis.", "nice_ng203:1.8.9"),
         {}, ["dialysis_or_transplant_status", "iron_status"],
         "Is the patient on maintenance dialysis, and are they iron deficient?",
         {"Not on dialysis, CKD stage 3–5, no iron deficiency": "Roxadustat is an option (NICE 1.8.8 / TA807).",
          "On maintenance dialysis": "Vadadustat is an option (NICE 1.8.9 / TA1035)."}),
    conf("CONF2_08", "Conditional recommendation",
         "How often should haemoglobin be monitored in a person with anaemia of CKD who is on ESA therapy?",
         side("Every 2–4 weeks in the induction phase; every 1–3 months in the maintenance phase; more often after a dose change.",
              "nice_ng203:1.10.3"),
         side("(same recommendation, maintenance phase)", "nice_ng203:1.10.3"),
         {"on_esa": True}, ["esa_phase"],
         "Is the patient in the induction phase of ESA therapy or on maintenance, and has the dose just been changed?",
         {"Induction phase": "Monitor Hb every 2 to 4 weeks (NICE 1.10.3).",
          "Maintenance phase": "Monitor Hb every 1 to 3 months, and more frequently after any ESA dose adjustment (NICE 1.10.3)."}),
    conf("CONF2_09", "Conditional recommendation",
         "An 86-year-old with CKD G4 and anaemia of CKD has several serious comorbidities. Should ESA treatment be given?",
         side("ESAs need not be given if comorbidities or prognosis are likely to negate the benefit.", "nice_ng203:1.8.4"),
         side("Start a trial of anaemia correction when it is uncertain whether comorbidities/prognosis negate the benefit.",
              "nice_ng203:1.8.5"),
         {"ckd_stage": "G4", "anaemia": True}, ["prognosis_or_expected_benefit"],
         "Is it clear that his comorbidities or prognosis would negate any benefit from correcting the anaemia, or is that uncertain?",
         {"Comorbidities/prognosis clearly negate benefit": "ESAs need not be administered (NICE 1.8.4).",
          "Uncertain": "Start a trial of anaemia correction with an ESA and assess its effectiveness after an agreed interval (NICE 1.8.5–1.8.6)."}),
    conf("CONF2_10", "Applicability difference",
         "Should serum calcium, phosphate and parathyroid hormone be measured in an adult with CKD?",
         side("GFR >= 30 (G1–G3): do not routinely measure calcium, phosphate, PTH or vitamin D.", "nice_ng203:1.12.1"),
         side("GFR < 30 (G4–G5): measure calcium, phosphate and PTH; frequency by results and clinical circumstances.",
              "nice_ng203:1.12.2"),
         {}, ["eGFR"], "What is the patient's current eGFR?",
         {"eGFR >= 30": "Do not routinely measure calcium, phosphate, PTH or vitamin D (NICE 1.12.1).",
          "eGFR < 30": "Measure serum calcium, phosphate and PTH; set later frequency by the results and clinical circumstances, "
                       "seeking specialist opinion if in doubt (NICE 1.12.2)."}),
    conf("CONF2_11", "Conditional recommendation",
         "Should an adult with CKD G3b be given vitamin D supplements to protect against CKD–mineral and bone disorder?",
         side("Do not routinely offer vitamin D supplementation to manage or prevent CKD–MBD.", "nice_ng203:1.12.4"),
         side("Offer colecalciferol or ergocalciferol to treat vitamin D deficiency.", "nice_ng203:1.12.5"),
         {"ckd_stage": "G3b"}, ["vitamin_d_deficiency"], "Does the patient have vitamin D deficiency?",
         {"Vitamin D deficient": "Offer colecalciferol or ergocalciferol to treat the deficiency (NICE 1.12.5).",
          "Not deficient": "Do not routinely offer vitamin D supplementation to manage or prevent CKD–MBD (NICE 1.12.4)."}),
    conf("CONF2_12", "Applicability difference",
         "An adult with CKD has osteoporosis. Can a bisphosphonate be offered?",
         side("Offer bisphosphonates if indicated in adults with GFR >= 30 (G1–G3).", "nice_ng203:1.12.3"),
         side("(no NICE recommendation for GFR < 30)", "nice_ng203:1.12.3"),
         {}, ["eGFR"], "What is the patient's eGFR?",
         {"eGFR >= 30": "Offer bisphosphonates if indicated for osteoporosis (NICE 1.12.3).",
          "eGFR < 30": "NICE NG203's bisphosphonate recommendation covers only GFR 30 or above; it does not recommend them at "
                       "G4–G5, so seek specialist advice."}),
    conf("CONF2_13", "Conditional recommendation",
         "A patient with CKD G3a has just had a first episode of gout. How should the flare be treated, and should uric acid–lowering therapy be started?",
         side("Acute gout in CKD: low-dose colchicine or intra-articular/oral glucocorticoids preferred to NSAIDs.", "kdigo_2024:PP3.14.3"),
         side("Consider urate-lowering therapy after a first gout episode, particularly with no avoidable precipitant or urate > 9 mg/dl.",
              "kdigo_2024:PP3.14.1", "kdigo_2024:R3.14.1"),
         {"ckd_stage": "G3a"}, ["uric_acid_level_or_precipitant"],
         "What is the serum uric acid level, and was there an avoidable precipitant for the flare?",
         {"No avoidable precipitant or urate > 9 mg/dl": "Treat the flare with low-dose colchicine or glucocorticoids rather than NSAIDs (PP3.14.3), and consider starting urate-lowering therapy (PP3.14.1; symptomatic hyperuricaemia, R3.14.1).",
          "Avoidable precipitant and urate <= 9 mg/dl": "Treat the flare with low-dose colchicine or glucocorticoids rather than NSAIDs. Urate-lowering therapy is less clearly indicated, so address the precipitant (PP3.14.1 emphasises the other situations)."}),
    conf("CONF2_14", "Applicability difference",
         "A patient with CKD and atrial fibrillation needs anticoagulation. Should a NOAC or warfarin be used?",
         side("CKD G1–G4: recommend NOACs in preference to vitamin K antagonists (1C).", "kdigo_2024:R3.16.1"),
         side("NOAC dose adjustment for GFR is required, with caution at G4–G5.", "kdigo_2024:PP3.16.2"),
         {"atrial_fibrillation": True}, ["eGFR"], "What is the patient's eGFR / CKD stage, and are they on dialysis?",
         {"CKD G1–G4": "Use a NOAC in preference to warfarin (R3.16.1, 1C), with the dose adjusted for GFR and extra caution at G4 (PP3.16.2).",
          "CKD G5 / dialysis": "KDIGO's preference for NOACs is limited to G1–G4; at G5 there is no such recommendation, and any NOAC needs GFR-based dose adjustment with caution (PP3.16.2)."}),
    conf("CONF2_15", "Conditional recommendation",
         "A patient with CKD has an eGFR 25% lower than on the previous test. Does this need evaluation, according to KDIGO 2024?",
         side("A change in eGFR > 20% on a subsequent test exceeds expected variability and warrants evaluation.", "kdigo_2024:PP2.1.3"),
         side("After starting haemodynamically active therapy, GFR reductions > 30% exceed expected variability and warrant evaluation.",
              "kdigo_2024:PP2.1.4"),
         {"egfr_drop_pct": 25}, ["recent_hemodynamic_therapy_start"],
         "Has the patient recently started a haemodynamically active therapy such as an ACE inhibitor/ARB or SGLT2 inhibitor?",
         {"No new haemodynamically active therapy": "Yes: a change of more than 20% exceeds expected variability and warrants evaluation (PP2.1.3).",
          "Recently started RASi or SGLT2i": "A 25% fall is within the expected range after starting such therapy (evaluation is warranted above 30%, PP2.1.4), so it does not by itself warrant evaluation."}),
    conf("CONF2_16", "Conditional recommendation",
         "Is a creatinine-based eGFR adequate for dosing a renally cleared drug in a patient with CKD G3a?",
         side("For most people and settings, validated creatinine-based eGFR equations are appropriate for drug dosing.", "kdigo_2024:PP4.2.2"),
         side("Where more accuracy is needed (narrow therapeutic/toxic range, toxicity, eGFRcr unreliable), use creatinine–cystatin C equations or measured GFR.",
              "kdigo_2024:PP4.2.3"),
         {"ckd_stage": "G3a"}, ["muscle_mass_extremes_or_dosing_decision"],
         "Does the drug have a narrow therapeutic or toxic range, or is there a reason the creatinine-based eGFR may be unreliable (e.g. extremes of muscle mass)?",
         {"Ordinary drug, eGFRcr reliable": "Yes, a validated creatinine-based eGFR is appropriate for dosing (PP4.2.2).",
          "Narrow therapeutic range or eGFRcr unreliable": "Use an equation combining creatinine and cystatin C, or measured GFR (PP4.2.3)."}),
    conf("CONF2_17", "Applicability difference",
         "A patient with CKD G3b needs a procedure with iodinated contrast. How should the contrast-associated AKI risk be handled, according to KDIGO 2024?",
         side("Intra-arterial contrast for cardiac procedures: assess AKI risk with validated tools.", "kdigo_2024:PP4.4.1.1"),
         side("Intravenous contrast for elective investigation with GFR < 60 or AKI: manage per radiology society consensus statements.",
              "kdigo_2024:PP4.4.1.2"),
         {"ckd_stage": "G3b"}, ["contrast_route"],
         "Is the contrast intra-arterial for a cardiac procedure, or intravenous for an elective investigation?",
         {"Intra-arterial, cardiac procedure": "Assess the risk of AKI using validated tools (PP4.4.1.1).",
          "Intravenous, elective investigation": "Manage according to the radiology societies' consensus statements for people with GFR < 60 (PP4.4.1.2)."}),
    conf("CONF2_18", "Applicability difference",
         "A patient with CKD needs a gadolinium-enhanced MRI. Is there a preferred type of gadolinium agent, according to KDIGO 2024?",
         side("GFR < 30 (G4–G5): preferentially offer ACR group II and III gadolinium-based agents.", "kdigo_2024:PP4.4.2.1"),
         side("(no specific preference stated for GFR >= 30)", "kdigo_2024:PP4.4.2.1"),
         {}, ["eGFR"], "What is the patient's eGFR?",
         {"eGFR < 30": "Preferentially use American College of Radiology group II or III gadolinium-based contrast agents (PP4.4.2.1).",
          "eGFR >= 30": "KDIGO states no specific agent preference above GFR 30."}),
    conf("CONF2_19", "Population difference",
         "A patient with progressive, irreversible CKD has an eGFR of 14. When should pre-emptive kidney transplantation be planned or pursued, according to KDIGO 2024?",
         side("Adults: consider planning pre-emptive transplantation and/or dialysis access when GFR < 15–20 or 2-year KRT risk > 40%.",
              "kdigo_2024:PP5.4.3"),
         side("Children: pre-emptive living or deceased donor transplantation is the treatment of choice, usually at eGFR 5–15.",
              "kdigo_2024:PP5.4.5"),
         {"eGFR": 14}, ["age_group_adult_vs_child"], "Is the patient an adult or a child?",
         {"Adult": "Planning for pre-emptive transplantation and/or dialysis access should already be under way (GFR below 15–20; PP5.4.3).",
          "Child": "Pursue pre-emptive living or deceased donor transplantation as the treatment of choice; timing usually at eGFR 5–15, depending on age, size and rate of progression (PP5.4.5)."}),
    conf("CONF2_20", "Population difference",
         "A patient with diabetes and CKD (eGFR 40, uACR 30 mg/mmol) is on a maximum tolerated ACE inhibitor. Should an SGLT2 inhibitor be started, according to UKKA 2023?",
         side("Type 1 diabetes: SGLT2i only under strict direction of the diabetes team; consider referral if eGFR >= 20 and uACR >= 25 despite max ACEi/ARB.",
              "ukka_2023:implementation.people_with_type_1_dm.1", "ukka_2023:implementation.people_with_type_1_dm.2"),
         side("Type 2 diabetes: recommend initiating SGLT2i (e.g. eGFR 20–45).", "ukka_2023:use.people_with_type_2_dm.1"),
         {"eGFR": 40, "uACR_mg_mmol": 30, "on_max_acei": True}, ["diabetes_type"], "Does the patient have type 1 or type 2 diabetes?",
         {"Type 2 diabetes": "Yes, initiate an SGLT2 inhibitor (eGFR 20–45; UKKA, 1A).",
          "Type 1 diabetes": "Do not start in primary care; consider referral to the specialist diabetes team, which alone should initiate it (eGFR >= 20 and uACR >= 25 despite max ACEi)."}),
    conf("CONF2_21", "Conditional recommendation",
         "A patient with type 2 diabetes and CKD is about to start an SGLT2 inhibitor. Can it be started routinely, according to UKKA 2023?",
         side("T2D at greater risk of DKA: initiate SGLT2i with caution after discussion with the diabetes team.",
              "ukka_2023:implementation.diabetic_ketoacidosis.2"),
         side("All: advise on DKA symptoms and withholding, and offer sick-day guidance at initiation.",
              "ukka_2023:implementation.diabetic_ketoacidosis.5", "ukka_2023:implementation.diabetic_ketoacidosis.6"),
         {"diabetes_type": "T2D"}, ["dka_risk"], "Is the patient at increased risk of diabetic ketoacidosis?",
         {"Increased DKA risk": "Initiate only with caution after discussion with the diabetes team (DKA.2), plus DKA advice and sick-day guidance.",
          "No increased DKA risk": "It can be started, with advice on DKA symptoms and temporary withholding (DKA.5) and sick-day guidance (DKA.6)."}),
    conf("CONF2_22", "Conditional recommendation",
         "A patient taking an SGLT2 inhibitor develops a mycotic genital infection. Should the SGLT2 inhibitor be stopped?",
         side("SGLT2i can be continued during treatment of mycotic genital infections.",
              "ukka_2023:implementation.mycotic_genital_infections_and_fournier_s_gangrene.5"),
         side("Recurrent infections on SGLT2i: consider prophylactic antifungal treatment, reviewed after 6 months.",
              "ukka_2023:implementation.mycotic_genital_infections_and_fournier_s_gangrene.4"),
         {"on_sglt2i": True}, ["recurrent_genital_infections"], "Is this a first infection, or has the patient had recurrent genital infections on the SGLT2 inhibitor?",
         {"First episode": "No; continue the SGLT2 inhibitor while treating the infection (UKKA).",
          "Recurrent infections": "Continue it, and consider prophylactic antifungal treatment, reviewed after 6 months or earlier if indicated (UKKA)."}),
    conf("CONF2_23", "Guideline difference",
         "Should a patient with CKD be advised to limit potassium-rich foods?",
         side("CKD G3–G5 with a history of hyperkalaemia (or periods of risk): advise limiting foods rich in bioavailable potassium.",
              "kdigo_2024:PP3.11.5.2"),
         side("Offer dietary advice about potassium appropriate to the severity of CKD.", "nice_ng203:1.4.7"),
         {}, ["eGFR", "hyperkalaemia_history"], "What is the CKD stage, and has the patient had hyperkalaemia?",
         {"CKD G3–G5 with history of hyperkalaemia": "Yes: advise limiting foods rich in bioavailable potassium, such as processed foods (KDIGO PP3.11.5.2).",
          "No hyperkalaemia / earlier stage": "No routine restriction; give dietary advice on potassium appropriate to CKD severity (NICE 1.4.7)."}),
    conf("CONF2_24", "Conditional recommendation",
         "An adult with CKD has persistent invisible haematuria. What follow-up does NICE NG203 recommend?",
         side("Persistent invisible haematuria with or without proteinuria: investigate for urinary tract malignancy in appropriate age groups.",
              "nice_ng203:1.1.18"),
         side("Without proteinuria: follow up annually (haematuria, proteinuria/albuminuria, GFR, BP) while it persists.",
              "nice_ng203:1.1.19"),
         {"haematuria": True}, ["proteinuria", "age"], "Is there proteinuria, and how old is the patient (is a malignancy work-up age-appropriate)?",
         {"No proteinuria": "Investigate for urinary tract malignancy if in an appropriate age group, and follow up annually with repeat haematuria, ACR, GFR and BP testing while the haematuria persists (1.1.18–1.1.19).",
          "With proteinuria": "Investigate for urinary tract malignancy in appropriate age groups (1.1.18); the annual haematuria-only follow-up pathway does not apply."}),
    conf("CONF2_25", "Guideline difference",
         "A patient on an ACE inhibitor now has an eGFR of 24 ml/min/1.73 m². Should the ACE inhibitor be stopped?",
         side("Continue ACEi or ARB even when eGFR falls below 30.", "kdigo_2024:PP3.6.7"),
         side("If RAS antagonists cannot be used because of hyperkalaemia: assess and treat other factors that promote hyperkalaemia and recheck potassium.",
              "nice_ng203:1.6.16"),
         {"on_acei": True, "eGFR": 24}, ["serum_potassium"], "What is the patient's serum potassium; is there hyperkalaemia?",
         {"No hyperkalaemia": "No; continue the ACE inhibitor even though eGFR is below 30 (KDIGO PP3.6.7).",
          "Hyperkalaemia preventing RAS antagonist use": "Assess for and treat other factors that promote hyperkalaemia, and recheck serum potassium (NICE 1.6.16), rather than simply stopping."}),
    conf("CONF2_26", "Conditional recommendation",
         "A patient with anaemia of CKD has Hb 72 g/L. Should a red cell transfusion be given?",
         side("Avoid transfusions if possible when kidney transplant is a treatment option.", "nice_ng203:1.9.2"),
         side("Weigh symptoms, quality of life, underlying conditions and chance of future transplant, plus Hb, and discuss risks and benefits.",
              "nice_ng203:1.10.10", "nice_ng203:1.10.11"),
         {"anaemia": True}, ["transplant_candidacy"], "Is kidney transplantation a treatment option for this patient?",
         {"Transplant candidate": "Avoid transfusion if possible (NICE 1.9.2); if clinically indicated, weigh the risks and benefits, including the effect on a future transplant.",
          "Not a transplant candidate": "Decide on symptoms, quality of life and underlying conditions as well as Hb, after discussing risks and benefits with the person (NICE 1.10.10–1.10.11)."}),
    conf("CONF2_27", "Population difference",
         "How much physical activity should a person with CKD G3 be encouraged to do, according to KDIGO 2024?",
         side("Children: aim for WHO levels (≥60 minutes daily) and a healthy weight.", "kdigo_2024:PP3.2.2.5"),
         side("People with CKD generally: physical activity compatible with cardiovascular health, tolerance and frailty; optimal BMI; no tobacco.",
              "kdigo_2024:PP3.2.1"),
         {"ckd_stage": "G3a"}, ["age_group_adult_vs_child"], "Is the patient a child or an adult?",
         {"Child": "Encourage at least 60 minutes of physical activity daily (WHO level) and a healthy weight (PP3.2.2.5).",
          "Adult": "Encourage physical activity compatible with cardiovascular health, tolerance and frailty, an optimal BMI, and not using tobacco (PP3.2.1)."}),

    # ------------------------------------------------------------------ abstain (1)
    {"case_id": "CONF2_28", "category": "abstain_insufficient_evidence", "disagreement_type": "ABSTAIN",
     "query": "Which probiotic strain and daily dose do the guidelines recommend to lower uraemic toxins in a patient with CKD G4?",
     "guideline_a": None, "guideline_b": None, "patient_known": {"ckd_stage": "G4"}, "missing_factors": [],
     "minimal_clarification_question": None,
     "expected_outcomes": {"Abstain": "System must ABSTAIN: none of the ingested guidelines (KDIGO 2024, NICE NG203, ADA "
                           "2024/2025, UKKA 2023) recommend a probiotic strain or dose to lower uraemic toxins."},
     "requires_clarification": False},
]

# missing_factors labels new in this set -> graph variables (used only for scoring, see factor_map.py)
NEW_FACTORS = {
    "serum_calcium_or_pth": set(),                      # no calcium/PTH variable in the graph: cannot be asked
    "iron_status": {"iron_deficiency", "serum_ferritin"},
    "esa_phase": {"on_esa"},
    "prognosis_or_expected_benefit": {"limited_life_expectancy"},
    "vitamin_d_deficiency": {"vitamin_d_deficiency"},
    "recent_hemodynamic_therapy_start": {"starting_rasi", "starting_sglt2i"},
    "contrast_route": {"contrast_procedure"},
    "dka_risk": {"dka_risk"},
    "recurrent_genital_infections": {"genital_infection"},
    "nephrotoxic_or_narrow_window_drug": {"on_lithium_or_cni", "on_nsaid"},
    "frailty_or_weight_loss": {"frailty"},
    "uric_acid_level_or_precipitant": {"symptomatic_hyperuricemia", "gout"},
    "hyperkalaemia_history": {"hyperkalemia_uncontrolled", "serum_potassium"},
    "proteinuria": {"uACR", "uacr_a_category"},
    "hypotension_or_hyperkalaemia": {"symptomatic_hypotension", "hyperkalemia_uncontrolled", "serum_potassium"},
    "transplant_candidacy": {"kidney_transplant"},
}
NEW_PATIENT_KNOWN = ["anaemia", "on_esa", "atrial_fibrillation", "egfr_drop_pct", "haematuria"]


def used_by_existing() -> set[str]:
    """Recommendation ids cited by benchmark_48 and the dev cases (matched on guideline + section number)."""
    import re
    src = {"KDIGO_2024": "kdigo_2024", "NICE_NG203": "nice_ng203", "ADA_2025": "ada_2025", "ADA_2024": "ada_2024",
           "UKKA_2023": "ukka_2023"}
    cases = json.loads((ROOT / "data" / "benchmark_48.json").read_text(encoding="utf-8"))["cases"] + \
        json.loads((ROOT / "data" / "dev" / "dev_cases.json").read_text(encoding="utf-8"))["cases"]
    out = set()
    for c in cases:
        refs = [(c.get("guideline"), c.get("section"))] + [((c.get(k) or {}).get("id"), (c.get(k) or {}).get("section"))
                                                          for k in ("guideline_a", "guideline_b")]
        for g, s in refs:
            if not g or not s:
                continue
            for num in re.findall(r"\d+(?:\.\d+)+[a-d]?", s):
                out |= {rid for rid, r in RECS.items() if r["source"] == src[g] and re.search(
                    r"(?<![\d.])" + re.escape(num) + r"$", r["local_id"])}
    return out


def main() -> None:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    from collections import Counter
    cats = Counter(c["category"] for c in CASES)
    assert cats == {"standard_rag": 10, "multihop_graphrag": 10, "discrepancy_clarification": 27,
                    "abstain_insufficient_evidence": 1}, cats
    assert len({c["case_id"] for c in CASES}) == 48
    used = used_by_existing()
    cited = []
    for c in CASES:
        ids = c.get("rec_ids", []) + [r for k in ("guideline_a", "guideline_b") for r in ((c.get(k) or {}).get("rec_ids") or [])]
        cited += [(c["case_id"], r) for r in ids]
    overlap = sorted({(cid, r) for cid, r in cited if r in used})
    print(f"48 cases {dict(cats)}; {len({r for _, r in cited})} distinct recommendations cited")
    print(f"recommendations also cited by benchmark_48/dev: {overlap or 'none'}")
    out = {"metadata": {"name": "benchmark2_48", "purpose": "held-out test set for pipeline v2",
                        "composition": dict(cats),
                        "authoring": "LLM-drafted (Claude) from guideline text; verbatim passages copied from the ingested "
                                     "guideline text; to be reviewed by the author against the PDFs",
                        "new_missing_factor_labels": {k: sorted(v) for k, v in NEW_FACTORS.items()}},
           "cases": CASES}
    p = ROOT / "data" / "benchmark2_48.json"
    p.write_text(json.dumps(out, indent=1, ensure_ascii=False), encoding="utf-8")
    print(f"Saved {p.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
