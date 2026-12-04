# Condition-Aware Clarification Engine for Clinical Guideline Reasoning

> **Working Title:** *A Condition-Aware Clarification Engine for Reconciling Conflicting Clinical Guideline Recommendations*

A research-oriented clinical guideline reasoning project focused on identifying **why** recommendations from different clinical guidelines appear to disagree, determining which **patient-specific applicability conditions** distinguish them, and asking the **minimum useful clarification question(s)** needed to establish which recommendation applies.

> [!NOTE]
> This prototype is a **research-oriented guideline evidence assistant**, not an autonomous diagnostic or treatment system. It is designed to preserve genuine clinical uncertainty and abstain when source evidence is insufficient.

---

## Motivation & Research Gap

A November 2026 systematic scoping review of 160 publications on patient-specific, guideline-grounded LLM systems (`DOI: 10.3390/make8110376`) highlighted a major gap between mentioning patient-specific factors and explicitly reasoning over them:

| Capability | Studies with Explicit Support |
| :--- | ---: |
| Patient-specific applicability factors mentioned | 91.8% |
| Explicit applicability logic | 19.0% |
| Recommendation-linked source traces | 33.5% |
| Semantic source-support assessment | 5.1% |

*(Note: Review statistics must be verified against the original publication before final thesis/paper submission.)*

Rather than merely retrieving multiple recommendations or displaying apparently conflicting statements, this project targets that gap by explicitly extracting, comparing, and clarifying recommendation applicability conditions.

---

## Research Questions

### Central Research Question
> Can a condition-aware clinical guideline reasoning system identify the applicability conditions responsible for inter-guideline recommendation disagreements and generate minimal, evidence-grounded clarification questions to determine which recommendations apply to a patient?

### Supporting Research Questions
- **RQ1:** How accurately can recommendation applicability conditions be extracted and represented from clinical guidelines?
- **RQ2:** Can the system distinguish apparent conflicts caused by different applicability conditions from genuine disagreements under comparable conditions?
- **RQ3:** Can it identify the missing patient information that best distinguishes competing recommendations?
- **RQ4:** Can it generate clarification questions that are relevant, answerable, and minimal?
- **RQ5:** Does clarification improve the accuracy of selecting applicable recommendations compared with presenting both recommendations without asking questions?

---

## System Behavior & Architecture

### Disagreement Classification
The engine distinguishes five situations rather than treating every difference as a contradiction:

| Situation | Meaning | Expected System Behavior |
| :--- | :--- | :--- |
| **Applicability difference** | Recommendations apply to different patient groups or conditions | Explain differing conditions and ask for missing patient info |
| **Evidence difference** | Sources rely on different evidence certainty, strength, or benefit-risk judgments | Explain evidence and decision differences |
| **Context difference** | Recommendations assume different settings, jurisdictions, or circumstances | Identify the contextual distinction |
| **Temporal difference** | A newer recommendation replaces or modifies an older one | Identify the newer version and explain the change |
| **Genuine disagreement** | Recommendations differ despite comparable applicability conditions | Present the disagreement and uncertainty; do not force resolution |

### Reasoning Pipeline
```text
Clinical guideline sources
  └─> Guideline ingestion & recommendation extraction
        └─> Structured recommendation & applicability-condition representation
              └─> Cross-source condition comparison & conflict classification
                    └─> Missing-information identification & question ranking
                          └─> Targeted clarification question -> User response
                                └─> Applicability re-evaluation & evidence-grounded citations
```

### Component Responsibilities
> **Core Principle:** The **KG** decides *what* needs clarification; the **LLM** decides *how* to ask it.

| Component | Responsibility |
| :--- | :--- |
| **KG** | Represent conditions and recommendation relationships |
| **Clarification engine** | Identify decision-relevant missing branches |
| **Question selector** | Prioritize the minimum necessary questions |
| **LLM** | Express selected questions naturally |
| **Applicability evaluator** | Reassess recommendations after answers |

### Scope Boundaries
- **In Scope:** Recommendation & applicability-condition extraction, cross-source comparison, 5-way disagreement classification, missing-info ranking, minimal clarification-question generation, post-answer re-evaluation, and source/version traceability.
- **Supporting Infrastructure:** Clinical knowledge graph, vector retrieval / GraphRAG, provenance/version management (and optional incremental updates).
- **Out of Scope:** Autonomous diagnosis/prescribing, replacing clinician judgment, or inventing resolutions when guidelines genuinely disagree.

---

## Experimental Setup & Baselines

All systems are evaluated on the **same official clinical guideline corpus** (e.g., KDIGO, NICE, IDSA/ATS — *not* USMLE/MedQA or Wikipedia for core KG rules), a **30-case guideline-derived partial-vignette benchmark** (starting from a 10-case pilot), and controlled LLM/retrieval settings:

| System | Description | Purpose |
| :--- | :--- | :--- |
| **B1** | Vector RAG | Conventional retrieval baseline |
| **B2** | Conventional GraphRAG | Tests structured relationship retrieval |
| **B3** | Static conflict-aware GraphRAG | Tests condition-aware conflict detection & clarification |
| **B4** | Incremental guideline-update GraphRAG *(optional)* | Supporting comparison for guideline versioning |
| **B5** | **Proposed clarification system** | Condition-aware conflict reasoning, targeted clarification, and evidence-grounded re-evaluation |

- **Primary Comparison:** **B2 vs. B3 vs. B5**
- **Evaluation Protocol:** Objective metrics (extraction P/R/F1, conflict classification P/R/F1, question minimality, post-clarification applicability accuracy, citation correctness, false resolution rate, appropriate abstention rate) are computed deterministically against text-grounded guideline truth (`data/benchmark_48.json`); free-text quality (explanation faithfulness, question usefulness) is graded across all 48 cases via a **1–5 author rubric** (plus an optional single cheap/free LLM or local Ollama faithfulness check).
- **Data & Normalization Rule:** Core KG rules come strictly from official guidelines; UMLS or a frozen local Wikipedia snapshot may be used *only* for synonym/term normalization.

---

## Project Documents

- **[plan.md](file:///d:/PROJECTS/PROJECTS/THESIS/MY-WORK/plan.md)** — Synthesized execution plan, summary of scope refinements, immediate Milestone 0 checklist, and 8-phase roadmap (6–8 months).
- **[everything i gotta do.MD](file:///d:/PROJECTS/PROJECTS/THESIS/MY-WORK/everything%20i%20gotta%20do.MD)** — Full specification of the Condition-Aware Clarification Engine, architecture, research questions, novelty assessment, and literature list.
- **[SUGGESTED-WORK.TXT](file:///d:/PROJECTS/PROJECTS/THESIS/MY-WORK/SUGGESTED-WORK.TXT)** — Earlier draft roadmap combining incremental GraphRAG maintenance with conflict/clarification reasoning.

---

## Current Status & Next Steps

Currently in **Milestone 0 (Pre-Implementation Feasibility)**:
1. Verify the November 2026 systematic scoping review statistics (`DOI: 10.3390/make8110376`).
2. Build the literature review matrix across the core references.
3. Evaluate **Community-Acquired Pneumonia (CAP)** vs. **Chronic Kidney Disease (CKD)** for dataset feasibility.
4. Assemble and expert-check **10 pilot cross-guideline disagreement cases** before scaling to 30 cases and implementing the pipeline.
