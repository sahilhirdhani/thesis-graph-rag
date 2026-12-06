# Build Flow (Start to End, Zero Filler)

## 0. Before Code
1. Pick **1 domain**: **CKD** (`KDIGO 2024` + `NICE NG203` + `ADA`) OR **CAP** (`IDSA/ATS` + `NICE/BTS`).
2. Download official guideline PDFs. **(NO USMLE. NO MedQA. NO Wikipedia for rules.)**
3. Read core papers. Fill literature table. Check motivation stats later when you pick cite paper.

## 1. Pilot & Benchmark (Truth First)
4. Find **10 real disagreements** between two guidelines.
5. For each case write JSON:
   - Exact guideline name, version, date, verbatim passage, page.
   - Rule A + conditions. Rule B + conditions.
   - Which patient fact missing (`eGFR`, `UACR`, `CURB-65`, setting, etc.).
   - Disagreement type (`Applicability` / `Evidence` / `Context` / `Temporal` / `Genuine`).
   - Best minimal question + expected answer outcomes.
6. Check domain good? Yes -> expand **10 cases to 30 real cases**.
7. Audit all 30 cases against PDFs yourself. (Text = ground truth.)

## 2. Build Graph Schema
8. Define 6 node types (with properties):
   - `Guideline` (`id`, `org`, `title`, `version`, `date`, `jurisdiction`, `setting`)
   - `Recommendation` (`id`, `action`, `action_type`, `direction`, `strength`, `population`)
   - `Condition` (`id`, `role`, `attribute`, `operator`, `value`, `unit`, `logic_group`)
   - `PatientFactor` (`id`, `canonical_name`, `category`: `disease | symptom | sign | lab | comorbidity | demographic | setting`, `value_type`, `unit`, `umls_cui`, `state`)
   - `Evidence` (`id`, `certainty`, `outcomes`, `benefit_risk`)
   - `SourcePassage` (`id`, `verbatim_text`, `section`, `page`)
9. Define 8 edges:
   - `APPLIES_TO` (rec -> disease/population)
   - `CONDITIONAL_ON` (rec -> inclusion condition)
   - `EXCLUDES` (rec -> contraindication)
   - `SUPPORTED_BY` (claim -> `SourcePassage` / `Evidence`)
   - `CONTRADICTS` (rec <-> competing rec)
   - `SUPERSEDES` (new rec -> old rec)
   - `DIFFERS_DUE_TO` (rec -> differing `Condition` / `Evidence`)
   - `REQUIRES_CLARIFICATION` (rec -> missing `PatientFactor`)
10. Lock 3 patient states: `Known`, `Unknown`, `Conflicting`.
11. Rule: No `DIFFERS_DUE_TO` edge without exact `SourcePassage` link.

## 3. Build Extraction & Normalization (Steps 1–2)
12. Split guideline PDFs by section. Keep page + section ID.
13. Extract rules: action, direction, GRADE strength/certainty, inclusions, exclusions, context, verbatim quote.
14. Normalize factor names + units (`eGFR`, `age`, `mg/dL`).
    - *Optional helper:* Use UMLS or **frozen local Wikipedia dump** ONLY for synonym/term names. Never for rules.
15. Load into Knowledge Graph.
16. Test extraction P/R/F1 against 30-case gold labels.

## 4. Build Conflict Engine (Step 3)
17. Pull competing rules for query + partial patient profile.
18. Missing source quote? **ABSTAIN.**
19. Check in order:
    1. Newer version? -> `Temporal difference`
    2. Different setting/country? -> `Context difference`
    3. Different conditions? -> `Applicability difference` (save `DIFFERS_DUE_TO`)
    4. Different evidence/strength? -> `Evidence difference`
    5. Same conditions, still fight? -> `Genuine disagreement`

## 5. Build Clarification Engine (Steps 4–5 — Main Contribution)
20. **KG subgraph search + decide WHAT to ask:**
    - Pull 2-hop KG subgraph around competing recommendations (`CONDITIONAL_ON`, `EXCLUDES`, `DIFFERS_DUE_TO`, `CONTRADICTS`).
    - Spot diverging conditions ($\Delta C$) between competing rules.
    - Keep only `Unknown` or `Conflicting` patient factors.
    - Simulate possible answers. Drop factors that **cannot change** which rule wins.
    - Rank remaining factors by discriminative power. Pick top 1 (`f*`).
21. **LLM decide HOW to ask:**
    - Give LLM `f*` + threshold. LLM write short, natural, answerable question.
22. **Re-evaluate after user answer:**
    - Update patient profile with answer.
    - Re-check all competing rules in KG.
    - 1 clear winner? Return rule + exact quote + version.
    - Both apply / neither apply / genuine fight? **Keep uncertainty. Show both + quotes. Never force winner.**

## 6. Build Baselines (Same LLM, Same PDFs, Same 48 Cases)
23. **Cache retrieval + LLM responses first:**
    - Embed all 48 questions once locally on GPU (`NeuML/pubmedbert-base-embeddings`) and save top-$k$ ChromaDB hits in `data/cache/query_hits.json` so `B1`, `B2`, `B3`, `B5` use identical starting hits.
    - Cache all LLM replies in `data/cache/llm_cache.jsonl` (keyed by `model + system + prompt_hash`) so re-runs cost 0 calls.
24. Build **B1:** Vector RAG (cached Chroma chunks + 1 LLM call).
25. Build **B2:** Conventional GraphRAG (Neo4j multi-hop Cypher subgraph + 1 LLM call).
26. Build **B3:** Static Conflict-Aware GraphRAG (KG + conflict detection + 1 LLM call).
27. *(Optional)* **B4:** Incremental update GraphRAG.
28. **B5:** Your full system (Steps 1–5).
    - **Dev/Testing LLM:** Local offline **Ollama `qwen2.5:7b`** (or `qwen2.5:3b` on 4 GB RTX 2050).
    - **Final Paper Run (after everything confirmed):** Free-tier **Gemini Flash** (`aistudio.google.com`, 3–4s delay between calls) or keep local `qwen2.5:7b` — \$0 cost either way.

## 7. Run Experiments & Eval
28. **Exp 1:** Conflict classification P/R/F1 (`B2` vs `B3` vs `B5`).
29. **Exp 2:** Question quality & minimality (turns asked, % useless questions).
30. **Exp 3:** Post-clarification KG outcome generation and independent gold review.
   - For B5, the evaluation runner calls the system with the query string only and attaches the case ID after prediction. Keep `missing_factors`, `minimal_clarification_question`, and `expected_outcomes` out of the system input.
   - Select the clarification factor from retrieved KG conditions and derive predicted answer/outcome pairs by re-evaluating those conditions. The KG outcomes are predictions, never evaluation truth.
   - Only inclusion/exclusion conditions determine eligibility; `context` conditions may explain differences but do not by themselves make a recommendation inapplicable.
   - Compare factor selection with the reference factor annotations after prediction. Treat question token overlap as a lexical diagnostic, not semantic or clinical correctness.
   - Export benchmark `expected_outcomes` beside KG predictions for independent review. Do not report outcome accuracy until outcomes have machine-comparable, independently reviewed recommendation-status annotations and a matching evaluator.
   - Each structured outcome branch must provide `answers`, recommendation-ID-to-status mappings (`APPLICABLE`, `NOT_APPLICABLE`, or `INDETERMINATE`), source references, and `independently_reviewed: true`; no such branches are currently annotated.
31. **Ablations on B5** (remove 1 at a time, measure drop):
    - `- normalization`
    - `- condition comparison`
    - `- missing-fact ranking`
    - `- clarification question`
    - `- post-answer re-evaluation`
32. **Deterministic code metrics:** Extraction P/R/F1, conflict classification, gold factor match, citation correctness, false resolution rate, and abstention rate. Report question overlap, factor alignment, information gain, and KG-simulated resolution as diagnostics only. Do not call KG outcome coverage accuracy without structured independent gold and a matching scorer.
33. **Free-text quality (no live doctor):** Grade explanation faithfulness + question usefulness yourself on all 48 cases with a **1–5 rubric** (+ optional 1 cheap/free LLM or local Ollama faithfulness check).

## 8. Write Thesis & Paper
34. Do error analysis (bad conflict labels, bad questions, abstentions).
35. State limitations honestly (no independent clinician/source validation; text annotations and a 1–5 author rubric are not clinical truth).
36. Write paper sections 1–8. Pack code + 48-case benchmark.

## 9. Tech Stack & Ship Plan
37. **Core stack:**
    - **Backend:** Python 3.11+ + FastAPI + Pydantic v2
    - **KG:** Neo4j (`neo4j:5-community` Docker or AuraDB Free) + Cypher
    - **Vector DB (for B1):** ChromaDB or Qdrant (local)
    - **PDF Parser:** PyMuPDF (`fitz`) or Docling (keep page + section)
    - **LLM / Judge Router:** LiteLLM (local offline Ollama `qwen2.5:7b` during dev; optional free Gemini Flash for final run)
    - **Embeddings:** `NeuML/pubmedbert-base-embeddings` on CUDA GPU (`RTX 2050`)
    - **UI Demo:** Streamlit (or Next.js) + `pyvis` / `streamlit-agraph`
    - **Eval:** `scikit-learn` (P/R/F1, Accuracy, Confusion Matrix)
38. **Repo layout:**
    - `data/guidelines/` (official PDFs) + `data/benchmark_48.json`
    - `src/ingest/` (PDF parse + Steps 1–2)
    - `src/kg/` (Neo4j schema + Cypher subgraph queries)
    - `src/engine/` (conflict, selector, LLM questioner, re-evaluator)
    - `src/baselines/` (`B1`, `B2`, `B3`, `B5`)
    - `src/eval/` (P/R/F1/Accuracy metrics + optional 1-LLM faithfulness check)
    - `app/` (FastAPI + Streamlit UI)
39. **Ship it:**
    - Put Neo4j + FastAPI + Streamlit in `docker-compose.yml`.
    - Run `docker compose up` locally, or deploy API + UI to Railway / Render / HF Spaces with Neo4j AuraDB Free. Done.
