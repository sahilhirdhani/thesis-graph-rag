# Condition-Aware Clarification Engine for Clinical Guideline Reasoning

## Research Direction

**Working Title:** *A Condition-Aware Clarification Engine for Reconciling Conflicting Clinical Guideline Recommendations*

**Primary Research Contribution:** A clarification engine that identifies why recommendations from different clinical guidelines appear to disagree, determines which patient-specific applicability conditions distinguish them, and asks the minimum useful question(s) needed to establish which recommendation applies.

This research is deliberately focused on the **condition-aware clarification engine**.

Incremental guideline updates, knowledge graphs and retrieval-augmented generation are supporting infrastructure—not the primary novelty claim.

---

## 1. Motivation and Research Gap

A November 2026 systematic scoping review examined 160 publications on patient-specific, guideline-grounded LLM systems.

The figures reported in the review are:

| Capability                                       | Studies with explicit support |
| ------------------------------------------------ | ----------------------------: |
| Patient-specific applicability factors mentioned |                         91.8% |
| Explicit applicability logic                     |                         19.0% |
| Recommendation-linked source traces              |                         33.5% |
| Semantic source-support assessment               |                          5.1% |

The review identifies a gap between retrieving guideline information and explicitly determining whether a recommendation applies to a particular patient.

This project targets that gap. Rather than merely retrieving multiple recommendations or displaying apparently conflicting statements, the system should:

1. Extract the applicability conditions attached to each recommendation.
2. Compare those conditions across sources.
3. Explain whether the disagreement is caused by different populations, severity, comorbidities, care settings, geography, evidence certainty or guideline versions.
4. Identify which missing patient information would distinguish the competing recommendations.
5. Ask a targeted clarification question.
6. Reassess applicability after the answer.
7. Preserve genuine uncertainty when the sources disagree under comparable conditions.

The review statistics must be checked against the original publication before being used in the final thesis or paper.

---

## 2. Central Research Question

> Can a condition-aware clinical guideline reasoning system identify the applicability conditions responsible for inter-guideline recommendation disagreements and generate minimal, evidence-grounded clarification questions to determine which recommendations apply to a patient?

### Supporting Research Questions

- **RQ1:** How accurately can recommendation applicability conditions be extracted and represented from clinical guidelines?
- **RQ2:** Can the system distinguish apparent conflicts caused by different applicability conditions from genuine disagreements under comparable conditions?
- **RQ3:** Can it identify the missing patient information that best distinguishes competing recommendations?
- **RQ4:** Can it generate clarification questions that are relevant, answerable and minimal?
- **RQ5:** Does clarification improve the accuracy of selecting applicable recommendations compared with presenting both recommendations without asking questions?

---

## 3. Scope and System Boundaries

### In Scope

- Guideline recommendation extraction.
- Explicit representation of patient and clinical applicability conditions.
- Cross-source comparison of recommendation conditions.
- Classification and explanation of disagreements.
- Identification of missing differentiating information.
- Generation and ranking of clarification questions.
- Re-evaluation of recommendation applicability after clarification.
- Evidence-grounded explanations with source and version traceability.

### Supporting Infrastructure

- Clinical knowledge graph.
- Vector retrieval and GraphRAG.
- Guideline version and provenance management.
- Optional incremental updates to guideline knowledge.

These components support the clarification engine. They should not dilute the central research contribution.

### Out of Scope

- Autonomous diagnosis or treatment.
- Replacing clinician judgment.
- Inventing a resolution when guidelines genuinely disagree.
- Treating an LLM-generated explanation as clinically validated without source support or expert review.

The prototype is a research-oriented guideline evidence assistant, not an autonomous prescriber.

---

## 4. Proposed System Behaviour

The system should distinguish at least five situations:

| Situation                | Meaning                                                                                         | Expected System Behaviour                                           |
| ------------------------ | ----------------------------------------------------------------------------------------------- | ------------------------------------------------------------------- |
| Applicability difference | Recommendations apply to different patient groups or conditions                                 | Explain the differing conditions and ask for missing information    |
| Evidence difference      | Sources rely on different evidence certainty, recommendation strength or benefit-risk judgments | Explain the evidence and decision differences                       |
| Context difference       | Recommendations assume different settings, jurisdictions or clinical circumstances              | Identify the contextual distinction                                 |
| Temporal difference      | A newer recommendation replaces or modifies an older one                                        | Identify the newer version and explain the change                   |
| Genuine disagreement     | Recommendations differ despite comparable applicability conditions                              | Present the disagreement and uncertainty; do not force a resolution |

### Example Interaction

*Illustrative only; not medical advice.*

Two guideline sources contain different recommendations:

- Source A recommends action X when condition A is satisfied.
- Source B recommends action Y when condition B is satisfied.

The system should not immediately label them contradictory. It should compare the eligibility conditions and determine whether the patient's status with respect to condition A or B is known.

If the differentiating information is missing, it asks a targeted question such as:

> Does the patient meet condition A?

After receiving the answer, it re-evaluates which recommendation's applicability criteria are satisfied and returns the relevant source passages.

If both recommendations remain applicable, neither applies, or the sources genuinely disagree, the system should state that uncertainty rather than manufacture a single answer.

---

## 5. Proposed Architecture

```text
Clinical guideline sources
          |
          v
Guideline ingestion and recommendation extraction
          |
          v
Structured recommendation representation
          |
          v
Applicability-condition extraction and normalization
          |
          v
Condition-aware comparison across sources
          |
          v
Conflict / disagreement classification
          |
          v
Missing-information identification
          |
          v
Clarification-question selection and generation
          |
          v
User response
          |
          v
Applicability re-evaluation
          |
          v
Evidence-grounded explanation and source citations
```

A knowledge graph and retrieval layer can support the pipeline by preserving relationships, source passages, versions and provenance.

### Component Responsibilities (Separation of Concerns)

> **Core Design Principle:** Make the **KG** responsible for deciding *what* needs clarification, and the **LLM** responsible for deciding *how* to ask it.

| Component | Responsibility |
| :--- | :--- |
| **KG** | Represent conditions and recommendation relationships |
| **Clarification engine** | Identify decision-relevant missing branches |
| **Question selector** | Prioritize the minimum necessary questions |
| **LLM** | Express selected questions naturally |
| **Applicability evaluator** | Reassess recommendations after answers |

### 5.1 Recommendation Representation

Each recommendation should capture, where available:

- Source organization and guideline title.
- Guideline version and publication/effective date.
- Jurisdiction and care setting.
- Target population.
- Recommended action or intervention.
- Eligibility and applicability conditions.
- Exclusions and contraindications.
- Disease severity and relevant comorbidities.
- Evidence certainty.
- Recommendation strength.
- Relevant outcomes and benefit-risk assumptions.
- Exact supporting passage, page, section and source reference.

### 5.2 Suggested Graph Entities

| Entity         | Purpose                                     |
| -------------- | ------------------------------------------- |
| Guideline      | Organization, title, version and date       |
| Recommendation | Recommended action and direction            |
| Condition      | Eligibility or applicability requirement    |
| Patient factor | Patient information relevant to a condition |
| Evidence       | Supporting evidence and certainty           |
| Source passage | Exact text supporting an extracted claim    |

### 5.3 Suggested Graph Relationships

- `APPLIES_TO`
- `CONDITIONAL_ON`
- `EXCLUDES`
- `SUPPORTED_BY`
- `CONTRADICTS`
- `SUPERSEDES`
- `DIFFERS_DUE_TO`
- `REQUIRES_CLARIFICATION`

Relationships such as `DIFFERS_DUE_TO` must be supported by identifiable source conditions. They must not be asserted solely because an LLM believes two recommendations differ.

---

## 6. Research Phases and Roadmap

Estimated duration: **approximately 6–8 months** for a solo M.Tech research project. The timeline is indicative and should be adjusted after dataset feasibility is established.

### Phase 1 — Literature Review and Gap Validation

**Duration: 2–3 weeks**

Study:

- Patient-specific guideline applicability.
- Clinical guideline representation.
- Recommendation conflict detection.
- Clinical knowledge graphs and GraphRAG.
- Clarification and follow-up question generation.
- Evidence certainty and recommendation strength.

Tasks:

1. Build a literature matrix.
2. Record each paper's task, architecture, dataset, evaluation and limitations.
3. Identify overlap with the proposed clarification engine.
4. Refine the research question and novelty claim.

**Deliverable:** Literature review matrix and a defensible research-gap statement.

### Phase 2 — Benchmark and Dataset Construction

**Duration: 3–5 weeks**

Start with a small pilot benchmark:

| Case Type                          | Initial Target |
| ---------------------------------- | -------------: |
| Cross-guideline disagreement cases |             30 |

Each case should contain:

- Original guideline passages and source citations.
- Guideline organization, version and date.
- Extracted recommendations.
- Applicability conditions for each recommendation.
- The reason for apparent disagreement, if identifiable.
- Missing information that distinguishes the recommendations.
- A reference clarification question.
- Expected applicability outcome after each possible answer.
- Expert-validation status.

Use real guideline disagreements wherever possible. Do not create artificial contradictions merely to increase dataset size.

**Deliverable:** A manually checked benchmark with traceable source evidence.

### Phase 3 — Clinical Recommendation and Condition Schema

**Duration: 2–3 weeks**

Design the structured representation for recommendations, patient factors, conditions, evidence and provenance.

Tasks:

1. Define the recommendation schema.
2. Define condition types and normalization rules.
3. Represent logical conditions, exclusions and dependencies.
4. Define how unknown, missing and conflicting patient information is represented.
5. Define source traceability requirements.
6. Validate the schema against benchmark examples.

**Deliverable:** Ontology/schema, validation rules and a sample populated graph.

### Phase 4 — Applicability-Condition Extraction

**Duration: 3–4 weeks**

Build a pipeline to extract structured conditions from recommendation passages.

Tasks:

1. Identify recommendation statements.
2. Extract population and eligibility criteria.
3. Extract exclusions and contraindications.
4. Extract severity, comorbidity, setting and other contextual conditions.
5. Extract evidence certainty and recommendation strength.
6. Link every extracted field to its source passage.
7. Validate extracted conditions against human annotations.

**Deliverable:** An extraction pipeline and measured condition-extraction performance.

### Phase 5 — Condition-Aware Conflict Engine

**Duration: 4–5 weeks**

This is a core component of the research.

Tasks:

1. Compare recommendations from different sources.
2. Align equivalent or comparable conditions.
3. Identify conditions that differ.
4. Classify apparent conflicts, evidence differences, context differences, temporal differences and genuine disagreements.
5. Generate evidence-linked explanations.
6. Abstain when the source evidence is insufficient.

**Deliverable:** Conflict classification and condition-level explanation module.

### Phase 6 — Clarification-Question Engine

**Duration: 4–5 weeks**

This is the **primary research contribution**.

Tasks:

1. Identify which applicability conditions distinguish competing recommendations.
2. Determine which relevant patient facts are already known.
3. Identify missing or uncertain patient facts.
4. Rank missing facts by their ability to distinguish the competing recommendations.
5. Generate a concise, answerable question.
6. Avoid asking for information that cannot change the applicability outcome.
7. Re-evaluate the recommendations after the answer.
8. Explain unresolved disagreement or uncertainty.

The research problem is not simply to generate follow-up questions. It is to generate the **minimum useful question that distinguishes competing recommendation applicability conditions**.

**Deliverable:** Clarification engine and benchmark evaluation.

### Phase 7 — Baselines and Experimental Evaluation

**Duration: 4–5 weeks**

Implement and compare the five systems in Section 7.

Tasks:

- Keep the source corpus and evaluation cases consistent.
- Control the underlying LLM and retrieval settings where possible.
- Run all systems on the same benchmark.
- Perform ablation studies.
- Conduct expert review of a representative sample.
- Perform error analysis.

**Deliverable:** Reproducible experimental results and ablation analysis.

### Phase 8 — Validation, Thesis and Paper

**Duration: 3–4 weeks**

Tasks:

1. Validate annotations and system outputs with a clinical/domain expert.
2. Analyze false conflict classifications and poor clarification questions.
3. Report limitations and abstention behaviour.
4. Document architecture and experimental settings.
5. Write the thesis.
6. Prepare the research paper.

**Deliverable:** Completed thesis and paper submission draft.

---

## 7. Experimental Systems and Baselines

Use the same underlying guideline corpus, benchmark cases and LLM settings wherever possible.

| System                                         | Description                                                                                                  | Purpose                                                  |
| ---------------------------------------------- | ------------------------------------------------------------------------------------------------------------ | -------------------------------------------------------- |
| **B1 — Vector RAG**                            | Chunking, embedding, vector retrieval and LLM response                                                       | Conventional retrieval baseline                          |
| **B2 — Conventional GraphRAG**                 | Knowledge graph, graph retrieval and LLM response                                                            | Tests structured relationship retrieval                  |
| **B3 — Static conflict-aware GraphRAG**        | GraphRAG plus condition-aware conflict detection and clarification                                           | Tests the proposed reasoning without incremental updates |
| **B4 — Incremental guideline-update GraphRAG** | GraphRAG with guideline versioning and selective updates                                                     | Supporting architecture comparison                       |
| **B5 — Proposed clarification system**         | Condition-aware conflict reasoning, targeted clarification and evidence-grounded applicability re-evaluation | Tests the primary contribution                           |

The most important comparison for this thesis is **B2 vs B3 vs B5**. B1 provides a conventional baseline, while B4 can be retained as a supporting system if incremental updates are implemented.

### Evaluation Metrics

| Component                          | Metrics                                                          |
| ---------------------------------- | ---------------------------------------------------------------- |
| Recommendation extraction          | Precision, recall and F1                                         |
| Applicability-condition extraction | Precision, recall and F1                                         |
| Conflict classification            | Precision, recall, F1 and per-class performance                  |
| Conflict explanation               | Expert-rated correctness and source support                      |
| Missing-information identification | Precision, recall and relevance                                  |
| Clarification questions            | Relevance, minimality, answerability and expert-rated usefulness |
| Post-clarification reasoning       | Applicability accuracy and recommendation-selection accuracy     |
| Evidence grounding                 | Citation correctness and source-support accuracy                 |
| Safety                             | False resolution rate and appropriate abstention rate            |

### Three Essential Experiments

**Experiment 1 — Conflict Classification**

Can the system distinguish apparent conflicts caused by different applicability conditions from genuine disagreements under comparable conditions?

**Experiment 2 — Clarification Quality**

Does the system ask the minimum useful question, rather than asking generic questions or requesting unnecessary patient information?

**Experiment 3 — Post-Clarification Applicability**

After receiving the answer, does the system correctly identify which recommendation's applicability criteria are satisfied?

### Ablation Study

Remove one component at a time:

- Without condition normalization.
- Without explicit condition comparison.
- Without missing-information ranking.
- Without clarification-question generation.
- Without post-answer applicability re-evaluation.

Measure how each removal affects conflict classification, question quality and final applicability accuracy.

---

## 8. Novelty Assessment

Individual elements of this project already have prior research. The thesis must not claim that guideline conflict detection, GraphRAG, patient-specific factors or follow-up questions are entirely new.

| Proposed Capability                               | Existing Research   | Research Opportunity                                                             |
| ------------------------------------------------- | ------------------- | -------------------------------------------------------------------------------- |
| Guideline versioning                              | Established         | Not the primary novelty                                                          |
| Clinical recommendation conflict detection        | Established         | Go beyond detection to condition-level explanation                               |
| Applicability-condition extraction                | Related work exists | Explicit cross-source condition comparison                                       |
| Patient-specific clarification                    | Related work exists | Select questions specifically to distinguish competing recommendation conditions |
| Recommendation re-evaluation after clarification  | Related work exists | Evaluate systematic applicability resolution                                     |
| Integrated condition-aware clarification workflow | Partial overlap     | Primary research opportunity                                                     |

### Proposed Contribution Statement

> We propose a condition-aware clarification engine for clinical guideline reasoning that explicitly compares recommendation applicability conditions across sources, identifies missing patient information that distinguishes competing recommendations, and generates minimal evidence-grounded clarification questions. The system then re-evaluates recommendation applicability using the received information, while preserving uncertainty when the underlying guidelines remain genuinely inconsistent.

This is the central contribution to defend through the literature review and experiments.

---

## 9. Clinical Domain Selection

Potential initial domains:

- **Community-acquired pneumonia (CAP):** investigate guideline differences across organizations, patient groups, severity and care settings.
- **Chronic kidney disease (CKD):** investigate guideline recommendations involving disease stage, laboratory values, comorbidities and treatment eligibility.

Do not choose a domain based only on familiarity. Select it based on whether it provides:

1. Multiple accessible guideline sources.
2. Actual recommendation disagreements.
3. Clearly stated applicability conditions.
4. Sufficient source passages for annotation.
5. Qualified experts who can validate the benchmark.

Start by testing whether 30 genuine disagreement cases can be assembled. If not, reconsider the domain before building the system.

---

## 10. Literature References

The following references form the initial reading list. Verify bibliographic details and publication status before citing them in the final thesis.

### A. Patient-Specific Applicability and Evidence-to-Decision Reasoning

**1. From Guideline Grounding to Trustworthy Clinical Decision Support: A Systematic Scoping Review of Patient-Specific LLM Systems (2026).**

- Reported review of 160 publications.
- Highlights the gap between mentioning patient-specific factors and implementing explicit applicability logic.
- DOI: [10.3390/make8110376](https://doi.org/10.3390/make8110376)

**2. Core GRADE 7 (2025) — Principles for Moving from Evidence to Recommendations and Decisions.**

- Explains how evidence certainty, benefits, harms, burdens and preferences influence recommendations.
- DOI: [10.1136/bmj-2024-083867](https://doi.org/10.1136/bmj-2024-083867)

**3. NHMRC — Evidence to Decision Framework.**

- Useful for modeling population, intervention, setting and evidence-to-decision considerations.
- [Guideline development reference](https://www.nhmrc.gov.au/guidelinesforguidelines/develop/evidence-decision)

### B. Recommendation Conflicts and Guideline Reasoning

**4. Zamborlini et al. (2016) — Inferring Recommendation Interactions in Clinical Guidelines: Case-studies on Multimorbidity.**

- Semantic model for recommendation interactions across clinical guidelines.
- Uses OWL, SWRL and SPARQL.
- DOI: [10.3233/SW-150212](https://doi.org/10.3233/SW-150212)

**5. Haas et al. (2026) — From Divergent Guidelines to Delphi-Ready Items: Tutorial for LLM-Assisted Guideline Harmonization Using Penile Cancer.**

- LLM-assisted extraction and comparison of guideline recommendations.
- Relevant prior art for identifying divergence and ambiguity.
- DOI: [10.2196/96886](https://doi.org/10.2196/96886)

### C. Medical GraphRAG and Clarification

**6. Wu et al. (2025) — Medical Graph RAG: Evidence-Based Medical LLM via Graph Retrieval-Augmented Generation.**

- MedGraphRAG and graph-based medical evidence retrieval.
- ACL 2025.
- DOI: [10.18653/v1/2025.acl-long.1381](https://doi.org/10.18653/v1/2025.acl-long.1381)

**7. Sesen et al. (2026) — Development and Evaluation of RAG and GraphRAG for Guideline-Based Clinical Decision Support in Chronic Kidney Disease.**

- Compares RAG and GraphRAG for guideline-based CKD decision support.
- DOI: [10.1136/bmjdh-2026-000041](https://doi.org/10.1136/bmjdh-2026-000041)

**8. MedRAG (2025) — Enhancing Retrieval-Augmented Generation with Knowledge Graph-Elicited Reasoning for Healthcare Copilot.**

- Relevant to graph-guided reasoning and follow-up questions in medical decision support.
- [arXiv:2502.04413](https://arxiv.org/abs/2502.04413)

### D. Supporting Guideline Versioning and Graph Maintenance

These are supporting references, not the main research focus.

**9. Peleg and Kantor (2003) — Approaches for Guideline Versioning Using GLIF.**

- Early work on tracking changes between clinical guideline versions.
- [PubMed](https://pubmed.ncbi.nlm.nih.gov/14728225/)

**10. Van Assche et al. (2026) — Incremental Knowledge Graph Construction from Heterogeneous Data Sources.**

- Relevant to incremental graph construction.
- DOI: [10.1177/22104968251412270](https://doi.org/10.1177/22104968251412270)

**11. Belhajjame and Mejri (2023) — Online Maintenance of Evolving Knowledge Graphs with RDFS-Based Saturation and Why-Provenance Support.**

- Relevant to incremental graph maintenance and provenance.
- DOI: [10.1016/j.websem.2023.100796](https://doi.org/10.1016/j.websem.2023.100796)

---

## 11. Immediate Action Plan

Do not begin with the full application or a large GraphRAG implementation.

### First Milestone

- [ ] Verify the 2026 systematic review and its reported statistics.
- [ ] Build a literature matrix for the most relevant papers.
- [ ] Identify 10 real cross-guideline disagreement cases.
- [ ] Extract the recommendations and applicability conditions for each case.
- [ ] Identify the missing information that distinguishes the recommendations.
- [ ] Draft the expected clarification question for each case.
- [ ] Ask a domain expert to review a sample.
- [ ] Confirm that the selected clinical domain can support a 30-case benchmark.

### Expected First Deliverable

A small, source-grounded benchmark demonstrating that:

1. Different guideline recommendations can be compared through explicit conditions.
2. Some apparent conflicts can be explained by differences in applicability.
3. Missing patient information can be identified.
4. A targeted question can resolve at least some of those applicability uncertainties.
5. Genuine disagreements can be recognized and left unresolved.

If this pilot works, proceed to the complete benchmark and implementation.

---

## 12. Final Research Positioning

**Primary contribution:** Condition-aware clarification for conflicting clinical guideline recommendations.

**Supporting contributions:** Explicit applicability-condition representation, evidence-grounded conflict explanations and recommendation re-evaluation after clarification.

**Supporting technology:** Clinical knowledge graphs, GraphRAG, structured extraction and guideline provenance/version management.

The thesis should be judged primarily on whether the clarification engine can correctly identify the conditions that distinguish competing recommendations and ask useful questions that improve applicability decisions—not on whether it uses a sophisticated graph database or a large language model.
