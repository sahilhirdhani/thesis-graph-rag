# Thesis Execution Plan: Condition-Aware Clarification Engine for Clinical Guideline Reasoning

This plan synthesizes the evolution from [SUGGESTED-WORK.TXT](file:///d:/PROJECTS/PROJECTS/THESIS/MY-WORK/SUGGESTED-WORK.TXT) to [everything%20i%20gotta%20do.MD](file:///d:/PROJECTS/PROJECTS/THESIS/MY-WORK/everything%20i%20gotta%20do.MD) and lays out a concrete, phase-by-phase execution roadmap.

---

## 1. Summary of Changes Between the Two Documents

The core shift from `SUGGESTED-WORK.TXT` to `everything i gotta do.MD` is a **deliberate narrowing and sharpening of the thesis identity**: moving away from a dual-contribution system (incremental GraphRAG maintenance + conflict/clarification) to a single, defensible primary contribution—the **Condition-Aware Clarification Engine**.

| Dimension | `SUGGESTED-WORK.TXT` (Earlier Draft) | `everything i gotta do.MD` (Refined Direction) |
| :--- | :--- | :--- |
| **Working Title** | *An Incremental and Conflict-Aware GraphRAG Framework for Evolving Clinical Guidelines...* | *A Condition-Aware Clarification Engine for Reconciling Conflicting Clinical Guideline Recommendations* |
| **Primary Contribution** | Dual focus: Semantic incremental KG updates (C1) + Condition-aware conflict & clarification (C2, C3) | Single focus: **Condition-aware clarification engine** (extracting/comparing conditions, identifying missing facts, asking minimal questions, re-evaluating applicability) |
| **Role of GraphRAG & Versioning** | Core technical contribution (Phase 4: Semantic Delta Engine) | **Supporting infrastructure only** (not the primary novelty claim) |
| **Estimated Duration** | 7–9 months | **6–8 months** |
| **Benchmark Size & Scope** | 60 cases (30 guideline revision cases + 30 cross-guideline disagreement cases) | **30 cross-guideline disagreement cases** (pilot starts with 10) |
| **Phase 4 Focus** | Guideline ingestion & semantic delta engine (4–5 weeks) | **Applicability-condition extraction** (3–4 weeks) |
| **Phase 6 Focus** | Interactive clarification engine (3–4 weeks) | **Clarification-question engine** (4–5 weeks, elevated to primary contribution) |
| **Primary Baselines** | B1–B5 (comparing full combined incremental + conflict + clarification system) | **B2 vs B3 vs B5** (B4 incremental-update GraphRAG retained only as optional supporting comparison) |
| **Essential Experiments** | 1. Update experiment, 2. Conflict experiment, 3. Clarification experiment | 1. Conflict classification, 2. Clarification quality, 3. Post-clarification applicability |
| **Ablation Targets** | Remove semantic delta, conflict reasoning, clarification, dependency re-evaluation | Remove condition normalization, explicit condition comparison, missing-info ranking, clarification generation, post-answer re-evaluation |
| **Literature List** | 12 references (includes 2026 Pharmacotherapy Safety GraphRAG; names Gancheva 2026) | 11 references (drops Pharmacotherapy Safety paper; groups versioning refs as supporting; flags 2026 review stats for verification) |
| **New Additions** | — | Explicit RQ1–RQ5, In/Out-of-Scope boundaries, Novelty Assessment table, Formal Contribution Statement |

---

## 2. Finalized Research Identity & Questions

### Central Research Question
> Can a condition-aware clinical guideline reasoning system identify the applicability conditions responsible for inter-guideline recommendation disagreements and generate minimal, evidence-grounded clarification questions to determine which recommendations apply to a patient?

### Supporting Research Questions
- **RQ1 (Extraction):** How accurately can recommendation applicability conditions be extracted and represented from clinical guidelines?
- **RQ2 (Classification):** Can the system distinguish apparent conflicts caused by different applicability conditions from genuine disagreements under comparable conditions?
- **RQ3 (Gap Detection):** Can it identify the missing patient information that best distinguishes competing recommendations?
- **RQ4 (Question Quality):** Can it generate clarification questions that are relevant, answerable, and minimal?
- **RQ5 (Downstream Impact):** Does clarification improve the accuracy of selecting applicable recommendations compared with presenting both recommendations without asking questions?

### Scope Boundaries
- **In Scope:** Recommendation extraction, explicit applicability-condition representation, cross-source condition comparison, 5-way disagreement classification (`Applicability difference`, `Evidence difference`, `Context difference`, `Temporal difference`, `Genuine disagreement`), missing-information ranking, minimal clarification-question generation, post-answer applicability re-evaluation, and source/version-grounded explanations.
- **Supporting Infrastructure:** Clinical knowledge graph, vector retrieval / GraphRAG, provenance/version management (and optional incremental updates if time permits).
- **Out of Scope:** Autonomous diagnosis or prescribing, replacing clinician judgment, forcing a resolution when guidelines genuinely disagree, or treating unverified LLM outputs as clinically validated.

---

## 3. Immediate Action Plan (First Milestone — Weeks 1–3)

Do **not** start coding the full GraphRAG pipeline yet. Complete this feasibility milestone first:

- [ ] **Verify Motivation Stats:** Check the November 2026 systematic scoping review (`DOI: 10.3390/make8110376`) against the original publication to confirm the 160-paper count and percentages (`91.8%` patient-specific factors, `19.0%` explicit applicability logic, `33.5%` source traces, `5.1%` semantic source-support).
- [ ] **Build Literature Matrix:** Review the 11 core references (plus MedRAG / Zamborlini 2016 / Haas 2026 / Sesen 2026) recording each paper's task, architecture, dataset, evaluation, and limitations.
- [ ] **Select & Stress-Test Clinical Domain:** Evaluate **Community-Acquired Pneumonia (CAP)** vs. **Chronic Kidney Disease (CKD)** against five criteria: (1) multiple accessible guidelines, (2) real disagreements, (3) explicit applicability conditions, (4) sufficient source passages, (5) available domain expert(s).
- [ ] **Assemble 10 Pilot Cases:** Collect 10 real cross-guideline disagreement cases (do not invent artificial contradictions). For each, document:
  - Source guidelines, versions, dates, and exact passages.
  - Extracted recommendations and applicability conditions.
  - Missing patient fact(s) distinguishing the recommendations.
  - Reference clarification question and expected post-answer outcomes.
- [ ] **Expert Sanity Check:** Have a clinician or domain expert review a sample of the 10 pilot cases and confirm the domain can support a full **30-case benchmark**.

---

## 4. Full 8-Phase Execution Roadmap (6–8 Months)

### Phase 1 — Literature Review and Gap Validation (2–3 weeks)
- **Focus:** Patient-specific applicability, guideline representation, conflict detection, clinical GraphRAG, clarification-question generation, evidence certainty (GRADE / NHMRC).
- **Deliverable:** Literature review matrix + defensible research-gap statement.

### Phase 2 — Benchmark and Dataset Construction (3–5 weeks)
- **Focus:** Expand the 10-case pilot to **30 manually verified cross-guideline disagreement cases** with source passages, metadata, conditions, disagreement type, reference clarification questions, expected post-answer applicability outcomes, and expert-validation status.
- **Deliverable:** Traceable, expert-reviewed 30-case benchmark.

### Phase 3 — Clinical Recommendation and Condition Schema (2–3 weeks)
- **Focus:** Define structured schema for Guidelines, Recommendations, Conditions, Patient Factors, Evidence, and Source Passages, plus graph relationships (`APPLIES_TO`, `CONDITIONAL_ON`, `EXCLUDES`, `SUPPORTED_BY`, `CONTRADICTS`, `SUPERSEDES`, `DIFFERS_DUE_TO`, `REQUIRES_CLARIFICATION`).
- **Rule:** Every `DIFFERS_DUE_TO` link must be grounded in identifiable source conditions, never asserted purely by an LLM.
- **Deliverable:** Schema/ontology, rules for unknown/missing/conflicting patient facts, and a sample populated graph.

### Phase 4 — Applicability-Condition Extraction (3–4 weeks)
- **Focus:** Build and evaluate the extraction pipeline for recommendation statements, eligibility criteria, exclusions/contraindications, severity/comorbidity/setting context, evidence certainty, recommendation strength, and exact passage provenance.
- **Deliverable:** Extraction pipeline + measured precision, recall, and F1 against human annotations.

### Phase 5 — Condition-Aware Conflict Engine (4–5 weeks)
- **Focus:** Compare recommendations across sources, align/normalize comparable conditions, identify differing conditions, classify into the 5 disagreement categories, generate evidence-linked explanations, and **abstain** when source evidence is insufficient.
- **Deliverable:** Conflict classification and condition-level explanation module.

### Phase 6 — Clarification-Question Engine *(Primary Contribution)* (4–5 weeks)
- **Design Principle:** The **KG** decides *what* needs clarification; the **LLM** decides *how* to ask it.
- **Component Split:**
  - **KG:** Represent conditions and recommendation relationships.
  - **Clarification engine:** Identify decision-relevant missing branches.
  - **Question selector:** Prioritize the minimum necessary questions.
  - **LLM:** Express selected questions naturally.
  - **Applicability evaluator:** Reassess recommendations after answers.
- **Focus:**
  1. Identify conditions distinguishing competing recommendations.
  2. Check which patient facts are already known vs. missing/uncertain.
  3. Rank missing facts by their ability to distinguish competing recommendations.
  4. Generate a concise, answerable, minimal question (avoiding questions that cannot change the outcome).
  5. Re-evaluate recommendation applicability after the answer, preserving genuine uncertainty when neither/both apply or sources genuinely disagree.
- **Deliverable:** Clarification engine + benchmark evaluation.

### Phase 7 — Baselines and Experimental Evaluation (4–5 weeks)
- **Focus:** Run all systems on the identical corpus, benchmark cases, and LLM/retrieval settings:
  - **B1 — Vector RAG** (chunking + embeddings + LLM)
  - **B2 — Conventional GraphRAG** (KG + graph retrieval + LLM)
  - **B3 — Static conflict-aware GraphRAG** (GraphRAG + condition-aware conflict detection & clarification)
  - **B4 — Incremental guideline-update GraphRAG** *(optional supporting comparison)*
  - **B5 — Proposed clarification system** (condition-aware conflict reasoning + targeted clarification + evidence-grounded applicability re-evaluation)
- **Primary Comparison:** **B2 vs. B3 vs. B5**.
- **Three Essential Experiments:**
  1. *Conflict Classification:* Apparent condition-based conflicts vs. genuine disagreements.
  2. *Clarification Quality:* Minimality, relevance, and answerability of generated questions.
  3. *Post-Clarification Applicability:* Recommendation selection accuracy after receiving the user's answer.
- **Ablation Study (remove one at a time from B5):** Condition normalization, explicit condition comparison, missing-information ranking, clarification-question generation, post-answer applicability re-evaluation.
- **Deliverable:** Reproducible experimental results, ablations, and error analysis.

### Phase 8 — Validation, Thesis, and Paper (3–4 weeks)
- **Focus:** Clinician/domain-expert review of system outputs, error analysis of false conflict classifications and poor questions, documenting abstention behavior and limitations, writing the thesis, and drafting the research paper.
- **Deliverable:** Completed thesis and paper submission draft.

---

## 5. Evaluation Metrics Summary

| Component | Target Metrics |
| :--- | :--- |
| **Recommendation & Condition Extraction** | Precision, Recall, F1 |
| **Conflict Classification** | Precision, Recall, F1, per-class performance |
| **Conflict Explanation** | Expert-rated correctness, source support |
| **Missing-Information Identification** | Precision, Recall, relevance |
| **Clarification Questions** | Relevance, minimality, answerability, expert-rated usefulness |
| **Post-Clarification Reasoning** | Applicability accuracy, recommendation-selection accuracy |
| **Evidence Grounding & Safety** | Citation correctness, source-support accuracy, false resolution rate, appropriate abstention rate |
