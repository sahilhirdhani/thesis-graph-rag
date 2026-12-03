# Complete Methodology, Literature Synthesis, Algorithms & Paper Blueprint

**Working Title:** *A Condition-Aware Clarification Engine for Reconciling Conflicting Clinical Guideline Recommendations*

This document provides the end-to-end technical specification, literature review framework, step-by-step workflow with diagrams, formal paper-style algorithms, dataset protocol, and experimental design for the thesis and research paper.

---

## 1. Paper Framing, Research Questions & Novelty Positioning

### 1.1 Central Research Question
> Can a condition-aware clinical guideline reasoning system identify the applicability conditions responsible for inter-guideline recommendation disagreements and generate minimal, evidence-grounded clarification questions to determine which recommendations apply to a patient?

### 1.2 Supporting Research Questions
- **RQ1 (Condition Extraction):** How accurately can recommendation applicability conditions be extracted and represented from clinical guidelines?
- **RQ2 (Conflict Classification):** Can the system distinguish apparent conflicts caused by different applicability conditions from genuine disagreements under comparable conditions?
- **RQ3 (Missing-Fact Identification):** Can it identify the missing patient information that best distinguishes competing recommendations?
- **RQ4 (Question Quality):** Can it generate clarification questions that are relevant, answerable, and minimal?
- **RQ5 (Downstream Applicability):** Does clarification improve the accuracy of selecting applicable recommendations compared with presenting both recommendations without asking questions?

### 1.3 Scope & Safety Boundaries
- **Primary Contribution:** Condition-aware clarification engine (condition comparison, discriminative missing-fact identification, minimal question generation, and post-answer applicability re-evaluation).
- **Supporting Infrastructure:** Clinical knowledge graph, vector retrieval / GraphRAG, provenance/version management, and optional incremental guideline updates.
- **Out of Scope:** Autonomous diagnosis or prescribing, replacing clinician judgment, forcing a resolution when guidelines genuinely disagree, or treating unverified LLM outputs as clinically validated.

### 1.4 Novelty Assessment Matrix

| Capability | Existing Research Status | This Work's Specific Contribution |
| :--- | :--- | :--- |
| Guideline versioning | Established | Supporting infrastructure only (not primary novelty) |
| Clinical recommendation conflict detection | Established | Moves beyond binary conflict detection to **condition-level explanation** |
| Applicability-condition extraction | Related work exists | **Explicit cross-source condition alignment and comparison** |
| Patient-specific clarification | Related work exists | Selects questions specifically to **discriminate competing applicability conditions** |
| Post-clarification re-evaluation | Related work exists | Evaluates **systematic applicability resolution** and **uncertainty preservation** |
| Integrated condition-aware clarification workflow | Partial overlap | **Primary research contribution** |

---

## 2. Literature Review & Synthesis Matrix

### 2.1 Motivation Grounding (2026 Systematic Scoping Review)
A November 2026 systematic scoping review of **160 publications** on patient-specific, guideline-grounded LLM systems (`DOI: 10.3390/make8110376`) reports:

| Capability | Studies with Explicit Support |
| :--- | ---: |
| Patient-specific applicability factors mentioned | 91.8% |
| Explicit applicability logic | 19.0% |
| Recommendation-linked source traces | 33.5% |
| Semantic source-support assessment | 5.1% |

> [!IMPORTANT]
> Verify all four percentages and the 160-study count directly against the original publication (`DOI: 10.3390/make8110376`) before citing them in the final thesis or paper.

### 2.2 Categorized Core References

#### Group A: Patient-Specific Applicability & Evidence-to-Decision (EtD) Reasoning
1. **Systematic Scoping Review of Patient-Specific LLM Systems (2026)** — *Machine Learning and Knowledge Extraction*, `DOI: 10.3390/make8110376` (cited as Gancheva, 2026 in earlier notes; verify author list). Establishes the core gap between mentioning patient factors and implementing explicit applicability logic.
2. **Core GRADE 7 (2025)** — *Principles for Moving from Evidence to Recommendations and Decisions*, *BMJ*, `DOI: 10.1136/bmj-2024-083867`. Models how evidence certainty, benefits, harms, burdens, and preferences shape recommendation strength and explain `Evidence difference` disagreements.
3. **NHMRC Evidence to Decision (EtD) Framework** — [nhmrc.gov.au](https://www.nhmrc.gov.au/guidelinesforguidelines/develop/evidence-decision). Grounds the schema for population, intervention, setting, and EtD judgments.

#### Group B: Recommendation Conflicts & Guideline Harmonization
4. **Zamborlini et al. (2016)** — *Inferring Recommendation Interactions in Clinical Guidelines: Case-studies on Multimorbidity*, *Semantic Web*, 7(4), 421–446, `DOI: 10.3233/SW-150212`. Introduces **TMR4I** using OWL, SWRL, and SPARQL for multimorbidity interactions. *Gap:* Detects interactions statically without LLM-based extraction, missing-fact ranking, or interactive clarification.
5. **Haas et al. (2026)** — *From Divergent Guidelines to Delphi-Ready Items: Tutorial for LLM-Assisted Guideline Harmonization Using Penile Cancer*, *JMIR*, `DOI: 10.2196/96886`. Extracts and compares recommendations across five guidelines to surface divergence. *Gap:* Focuses on consensus/Delphi harmonization rather than patient-specific runtime clarification.

#### Group C: Medical GraphRAG, Safety & Clarification
6. **Wu et al. (2025)** — *Medical Graph RAG: Evidence-Based Medical LLM via Graph Retrieval-Augmented Generation*, *ACL 2025*, `DOI: 10.18653/v1/2025.acl-long.1381`. Introduces MedGraphRAG (Triple Graph Construction + U-Retrieval). Serves as a structural reference for baseline **B2**.
7. **Sesen et al. (2026)** — *Development and Evaluation of RAG and GraphRAG for Guideline-Based Clinical Decision Support in Chronic Kidney Disease*, *BMJ Digital Health & AI*, `DOI: 10.1136/bmjdh-2026-000041`. Evaluates RAG vs. GraphRAG on 70 synthetic CKD patients; shows GraphRAG does not automatically beat RAG without explicit reasoning layers.
8. **Zhao et al. (2025)** — *MedRAG: Enhancing Retrieval-Augmented Generation with Knowledge Graph-Elicited Reasoning for Healthcare Copilot*, `arXiv:2502.04413`. Uses a diagnostic KG and follow-up questions. *Gap:* Questions target diagnostic narrowing rather than discriminating competing guideline applicability conditions.
9. **Multi-Agent GraphRAG Framework for Pharmacotherapy Safety Verification (2026)** *(from `SUGGESTED-WORK.TXT`)* — Models indications, contraindications, drug interactions, lab thresholds, and patient conditions in a pharmacotherapy KG. Useful for safety-directed condition modeling.

#### Group D: Supporting Guideline Versioning & KG Maintenance
10. **Peleg & Kantor (2003)** — *Approaches for Guideline Versioning Using GLIF*, *AMIA* (`PubMed: 14728225`). Early guideline versioning baseline.
11. **Van Assche et al. (2026)** — *Incremental Knowledge Graph Construction from Heterogeneous Data Sources*, *Semantic Web*, `DOI: 10.1177/22104968251412270`. Incremental KG construction reference (supporting **B4**).
12. **Belhajjame & Mejri (2023)** — *Online Maintenance of Evolving Knowledge Graphs with RDFS-Based Saturation and Why-Provenance Support*, *Journal of Web Semantics*, `DOI: 10.1016/j.websem.2023.100796`. Provenance-preserving KG maintenance.

### 2.3 Literature Comparison Template (For Related Work Section)

| Prior Work | Explicit Applicability Logic | Cross-Source Condition Comparison | Conflict Classification | Discriminative Clarification | Post-Answer Re-Evaluation | Source Provenance |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| Standard Vector RAG (B1) | No | No | No | No | No | Partial |
| MedGraphRAG (Wu et al., 2025) | No | No | No | No | No | Yes |
| CKD GraphRAG (Sesen et al., 2026) | Partial | No | No | No | No | Yes |
| TMR4I (Zamborlini et al., 2016) | Yes (OWL/SWRL) | Partial | Yes (Interactions) | No | No | Partial |
| Guideline Harmonization (Haas et al., 2026) | Partial | Yes | Divergence | No | No | Yes |
| MedRAG (Zhao et al., 2025) | No | No | No | Diagnostic only | Diagnostic only | Partial |
| **Proposed Engine (B5)** | **Yes** | **Yes** | **Yes (5-way + Abstain)** | **Yes (Condition-minimal)** | **Yes** | **Yes** |

---

## 3. Benchmark & Dataset Construction Protocol

### 3.1 Domain Selection Gate
Evaluate **Community-Acquired Pneumonia (CAP)** and **Chronic Kidney Disease (CKD)** against five hard criteria before committing:
1. Multiple accessible, authoritative guideline sources (e.g., IDSA/ATS vs. NICE/BTS for CAP; KDIGO vs. NICE/ADA for CKD).
2. Real, documented recommendation disagreements (not synthetic contradictions).
3. Explicit, extractable applicability conditions (severity scores, lab thresholds, comorbidities, care settings).
4. Sufficient verbatim source passages for citation-level grounding.
5. Access to qualified clinical/domain experts for validation.

### 3.2 Two-Stage Benchmark Construction
- **Stage 1 (Pilot):** 10 real cross-guideline disagreement cases to verify schema coverage and domain feasibility.
- **Stage 2 (Full Benchmark):** **30 manually verified cross-guideline disagreement cases** covering all five disagreement categories (`Applicability difference`, `Evidence difference`, `Context difference`, `Temporal difference`, `Genuine disagreement`).

### 3.3 Benchmark Case Schema (JSON Specification)
Each benchmark case must record:
```json
{
  "case_id": "CASE_001",
  "domain": "CKD | CAP",
  "patient_context_initial": {
    "known_factors": [{"factor": "age", "value": 68, "unit": "years"}],
    "unknown_factors": ["eGFR", "albuminuria_uacr"]
  },
  "competing_recommendations": [
    {
      "rec_id": "REC_A",
      "organization": "Guideline Org A",
      "title": "Guideline Title",
      "version": "2024",
      "publication_date": "2024-03-01",
      "jurisdiction": "International",
      "care_setting": "Outpatient",
      "action": "Initiate intervention X",
      "direction": "Recommend",
      "strength": "Strong",
      "evidence_certainty": "High",
      "inclusion_conditions": [{"attribute": "eGFR", "operator": ">=", "value": 20, "unit": "mL/min/1.73m2"}],
      "exclusions": [{"attribute": "pregnancy", "operator": "==", "value": true}],
      "source_passage": "Exact verbatim quote...",
      "page_or_section": "Section 3.2, p. 44"
    }
  ],
  "gold_disagreement_type": "Applicability difference",
  "distinguishing_missing_factors": ["eGFR"],
  "reference_clarification_question": "What is the patient's current eGFR (mL/min/1.73m2)?",
  "expected_outcomes_by_answer": {
    "eGFR >= 20": "REC_A applies",
    "eGFR < 20": "REC_B applies / REC_A excluded"
  },
  "expert_validation": {
    "validated_by": "Clinician ID / Role",
    "status": "approved | revised",
    "notes": ""
  }
}
```

---

## 4. Formal Data Model & Clinical Knowledge Graph Schema

### 4.1 Core Entities & Relationships

```mermaid
erDiagram
    GUIDELINE ||--o{ RECOMMENDATION : contains
    RECOMMENDATION ||--o{ CONDITION : "CONDITIONAL_ON / EXCLUDES"
    CONDITION }o--|| PATIENT_FACTOR : "references"
    RECOMMENDATION ||--o{ EVIDENCE : "SUPPORTED_BY"
    RECOMMENDATION ||--|| SOURCE_PASSAGE : "SUPPORTED_BY"
    CONDITION ||--|| SOURCE_PASSAGE : "SUPPORTED_BY"
    RECOMMENDATION ||--o{ RECOMMENDATION : "CONTRADICTS / SUPERSEDES / DIFFERS_DUE_TO"
    RECOMMENDATION ||--o{ PATIENT_FACTOR : "REQUIRES_CLARIFICATION"

    GUIDELINE {
        string guideline_id
        string organization
        string title
        string version
        date effective_date
        string jurisdiction
        string care_setting
    }
    RECOMMENDATION {
        string rec_id
        string action
        string direction
        string strength
        string target_population
    }
    CONDITION {
        string cond_id
        string role "inclusion | exclusion | context"
        string attribute
        string operator
        string value
        string unit
    }
    PATIENT_FACTOR {
        string factor_id
        string canonical_name
        string value_type "boolean | numeric | categorical"
        string state "known | unknown | conflicting"
    }
    EVIDENCE {
        string evidence_id
        string certainty "High | Moderate | Low | Very Low"
        string benefit_risk_summary
    }
    SOURCE_PASSAGE {
        string passage_id
        string verbatim_text
        string section
        int page_number
    }
```

### 4.2 Patient State Representation (Three-Valued Logic)
For any patient factor $f$ in patient profile $P$, its state $P(f)$ is modeled explicitly as:
- **Known:** $P(f) = v$ (with value, unit, and timestamp if relevant).
- **Unknown / Missing:** $P(f) = \bot$ (not yet provided).
- **Conflicting:** $P(f) = \top_{\text{conflict}}$ (contradictory values in patient record, triggering clarification).

A condition $c$ evaluates to one of $\{\text{SATISFIED}, \text{VIOLATED}, \text{UNKNOWN}\}$.
A recommendation $r$ is:
- **Applicable** if all inclusion conditions are $\text{SATISFIED}$ and all exclusions are $\text{VIOLATED}$.
- **Not Applicable** if any inclusion condition is $\text{VIOLATED}$ or any exclusion is $\text{SATISFIED}$.
- **Indeterminate** if no condition is $\text{VIOLATED}$ (for inclusions) / $\text{SATISFIED}$ (for exclusions), and at least one required condition is $\text{UNKNOWN}$.

> [!CAUTION]
> Every `DIFFERS_DUE_TO` edge in the graph **must** point to an explicit `CONDITION` or `EVIDENCE` node grounded in a `SOURCE_PASSAGE`. It must never be created solely from an LLM's free-text assertion.

---

## 5. End-to-End System Workflow (Steps, Diagrams & Paper Algorithms)

### 5.1 High-Level System Architecture

> **Core Architectural Principle (Separation of Concerns):** The **Knowledge Graph (KG)** is responsible for deciding *what* needs clarification, and the **LLM** is responsible for deciding *how* to ask it.

| Component | Responsibility |
| :--- | :--- |
| **KG** | Represent conditions and recommendation relationships |
| **Clarification engine** | Identify decision-relevant missing branches |
| **Question selector** | Prioritize the minimum necessary questions |
| **LLM** | Express selected questions naturally |
| **Applicability evaluator** | Reassess recommendations after answers |

```mermaid
flowchart TD
    G["Clinical Guideline PDFs / HTML"] --> S1["Step 1: Recommendation & Condition Extraction"]
    S1 --> S2["Step 2: Condition Normalization & KG Population"]
    Q["Clinical Query + Partial Patient Profile P"] --> S3["Step 3: Cross-Source Alignment & Conflict Classification"]
    S2 --> S3
    S3 -->|"Insufficient evidence"| AB["Abstain & Cite Gap"]
    S3 -->|"Genuine / Evidence / Temporal / Context difference"| EXP["Evidence-Grounded Explanation"]
    S3 -->|"Applicability difference + Missing Facts"| S4["Step 4: Missing-Fact Ranking & Minimal Question Generation"]
    S4 --> U["Clinician / User Answer"]
    U --> S5["Step 5: Patient-State Update & Applicability Re-Evaluation"]
    S5 -->|"Still indeterminate & budget remains"| S4
    S5 -->|"Resolved or Genuine Uncertainty"| OUT["Final Recommendation(s), Citations & Uncertainty Statement"]
```

---

### 5.2 Step 1: Guideline Ingestion & Recommendation Extraction

#### Workflow Diagram
```mermaid
flowchart LR
    D["Guideline Document"] --> CH["Section-Aware Chunking (Preserve Page/Section)"]
    CH --> ID["Identify Recommendation Statements"]
    ID --> EX["Extract Action, Strength, Certainty, Inclusions, Exclusions, Context"]
    EX --> TR["Bind Exact Verbatim Source Passage"]
    TR --> VR["Provenance Verification Check"]
```

#### Algorithm 1: Passage-Grounded Recommendation and Condition Extraction
```text
Algorithm 1: ExtractRecommendations(D)
Input:  Guideline document D with metadata (org, title, version, date, jurisdiction)
Output: Set of passage-grounded structured recommendations R

1:  R <- empty set
2:  Chunks <- SectionAwareSplit(D) // retains section_id and page_num
3:  for each chunk in Chunks do
4:      candidates <- IdentifyRecommendations(chunk.text)
5:      for each cand in candidates do
6:          r.action <- ExtractActionAndDirection(cand)
7:          r.strength, r.certainty <- ExtractGRADEMetadata(cand, chunk.text)
8:          r.inclusions <- ExtractConditions(cand, role="inclusion")
9:          r.exclusions <- ExtractConditions(cand, role="exclusion")
10:         r.context <- ExtractContext(cand, D.metadata) // setting, jurisdiction
11:         r.passage <- MatchVerbatimSpan(cand, chunk)
12:         if VerifySpanGrounding(r, r.passage) == true then
13:             R <- R union {r}
14:         end if
15:     end for
16: end for
17: return R
```

---

### 5.3 Step 2: Condition Normalization & Knowledge Graph Population

#### Workflow Diagram
```mermaid
flowchart LR
    R["Raw Extracted Conditions"] --> N1["Canonicalize Attribute Names (e.g., eGFR, age, CURB-65)"]
    N1 --> N2["Normalize Units & Inequality Operators"]
    N2 --> N3["Map to PatientFactor & Condition Nodes"]
    N3 --> KG["Populate / Update Clinical Knowledge Graph with SUPPORTED_BY Edges"]
```

#### Algorithm 2: Condition Normalization and Provenance-Linked KG Construction
```text
Algorithm 2: NormalizeAndBuildKG(R, OntologyMap)
Input:  Extracted recommendations R, canonical clinical attribute map OntologyMap
Output: Clinical Knowledge Graph G = (V, E)

1:  Initialize G with Guideline and SourcePassage nodes
2:  for each r in R do
3:      Add Recommendation node r and edge (r, SUPPORTED_BY, r.passage)
4:      for each raw_cond in (r.inclusions union r.exclusions) do
5:          attr <- MapToCanonicalFactor(raw_cond.attribute, OntologyMap)
6:          val, unit <- StandardizeUnit(raw_cond.value, raw_cond.unit, attr)
7:          op <- NormalizeOperator(raw_cond.operator)
8:          c <- Condition(role=raw_cond.role, attr=attr, op=op, val=val, unit=unit)
9:          Add PatientFactor node attr and Condition node c to G
10:         edge_type <- (c.role == "exclusion") ? EXCLUDES : CONDITIONAL_ON
11:         Add edges (r, edge_type, c), (c, REFERENCES, attr), (c, SUPPORTED_BY, r.passage)
12:     end for
13: end for
14: return G
```

---

### 5.4 Step 3: Cross-Source Condition Alignment & Conflict Classification

#### Workflow Diagram
```mermaid
flowchart TD
    IN["Competing Recommendations (r_A, r_B) + Patient Profile P"] --> EV["Evaluate Known Conditions in P"]
    EV --> CHK{"Any Evidence Missing / Unverifiable?"}
    CHK -->|"Yes"| AB["ABSTAIN: Insufficient Source Evidence"]
    CHK -->|"No"| TMP{"Superseding Newer Version?"}
    TMP -->|"Yes"| C4["Classify: Temporal Difference"]
    TMP -->|"No"| CTX{"Different Setting / Jurisdiction?"}
    CTX -->|"Yes"| C3["Classify: Context Difference"]
    CTX -->|"No"| APP{"Differing Inclusion / Exclusion Conditions?"}
    APP -->|"Yes"| C1["Classify: Applicability Difference"]
    APP -->|"No"| EVD{"Different Evidence Certainty / Strength?"}
    EVD -->|"Yes"| C2["Classify: Evidence Difference"]
    EVD -->|"No"| C5["Classify: Genuine Disagreement"]
```

#### Algorithm 3: Condition-Aware Conflict Classification
```text
Algorithm 3: ClassifyDisagreement(r_A, r_B, P, G)
Input:  Competing recommendations r_A, r_B; patient profile P; knowledge graph G
Output: Disagreement class label, differentiating condition set Delta_C, explanation

1:  if HasMissingSourceTrace(r_A) or HasMissingSourceTrace(r_B) then
2:      return ("ABSTAIN", empty, "Insufficient source grounding")
3:  end if
4:  if Supersedes(r_A, r_B, G) or Supersedes(r_B, r_A, G) then
5:      return ("Temporal difference", {version_diff}, ExplainTemporal(r_A, r_B))
6:  end if
7:  if ContextDiffers(r_A.context, r_B.context) then
8:      return ("Context difference", ContextDelta(r_A, r_B), ExplainContext(r_A, r_B))
9:  end if
10: C_A <- Conditions(r_A, G); C_B <- Conditions(r_B, G)
11: Delta_C <- SymmetricConditionDifference(C_A, C_B)
12: if Delta_C is not empty then
13:     Record edge (r_A, DIFFERS_DUE_TO, r_B, evidence=Delta_C)
14:     return ("Applicability difference", Delta_C, ExplainConditionDiff(Delta_C))
15: end if
16: if EvidenceDiffers(r_A.evidence, r_B.evidence) or (r_A.strength != r_B.strength) then
17:     return ("Evidence difference", {evidence_diff}, ExplainEvidenceDiff(r_A, r_B))
18: end if
19: return ("Genuine disagreement", empty, ExplainGenuineUncertainty(r_A, r_B))
```

---

### 5.5 Step 4: Missing-Fact Identification & Clarification-Question Generation

#### Workflow Diagram
```mermaid
flowchart LR
    DC["Differentiating Conditions Delta_C"] --> MF["Filter Factors where P(f) == UNKNOWN or CONFLICTING"]
    MF --> PR["Prune Non-Decisive Factors (Cannot Change Outcome)"]
    PR --> RK["Rank by Discriminative Power (Information Gain / Resolution Count)"]
    RK --> QG["Generate Minimal, Answerable Clarification Question"]
```

#### Algorithm 4: Discriminative Missing-Fact Ranking & Minimal Question Selection
```text
Algorithm 4: SelectClarificationQuestion(R_competing, Delta_C, P)
Input:  Competing recommendations R_competing, differentiating conditions Delta_C, patient profile P
Output: Minimal clarification question q* (or NULL if no decisive factor exists)

1:  F_cand <- { c.factor | c in Delta_C and P(c.factor) in {UNKNOWN, CONFLICTING} }
2:  F_decisive <- empty list
3:  for each f in F_cand do
4:      // Check if knowing f can change applicability of at least one r in R_competing
5:      outcomes <- empty set
6:      for each possible_val in DomainValues(f, Delta_C) do
7:          P_sim <- P with {f <- possible_val}
8:          outcomes <- outcomes union {EvaluateApplicabilityVector(R_competing, P_sim)}
9:      end for
10:     if |outcomes| > 1 then
11:         score(f) <- ComputeDiscriminativeGain(R_competing, f, P)
12:         Append (f, score(f)) to F_decisive
13:     end if
14: end for
15: if F_decisive is empty then
16:     return NULL // Avoid asking non-decisive questions
17: end if
18: f* <- argmax_f score(f) in F_decisive                 // Question selector chooses WHAT to ask
19: q* <- LLM_VerbalizeQuestion(f*, RelevantThresholds(f*, Delta_C)) // LLM decides HOW to ask it naturally
20: return q*
```

---

### 5.6 Step 5: Post-Clarification Applicability Re-Evaluation

#### Workflow Diagram
```mermaid
flowchart TD
    ANS["User Response for Factor f*"] --> UPD["Update Patient Profile P <- P union {f* = val}"]
    UPD --> RE["Re-Evaluate All Competing Recommendations"]
    RE --> RES{"Single Clear Applicable Recommendation?"}
    RES -->|"Yes"| OUT1["Return Applicable Recommendation + Citations"]
    RES -->|"No: Both Applicable or Neither Applicable"| OUT2["Preserve Uncertainty + Explain Remaining Ambiguity + Cite Both"]
```

#### Algorithm 5: Post-Clarification Applicability Re-Evaluation
```text
Algorithm 5: ReEvaluateAfterClarification(R_competing, P, f*, user_answer)
Input:  Competing recommendations R_competing, profile P, clarified factor f*, user_answer
Output: Final recommendation set R_app, uncertainty_flag, grounded explanation

1:  P_new <- UpdatePatientProfile(P, f*, ParseAnswer(user_answer, f*))
2:  R_app <- empty set; R_indet <- empty set
3:  for each r in R_competing do
4:      status <- EvaluateRecommendation(r, P_new) // SATISFIED / NOT_APPLICABLE / INDETERMINATE
5:      if status == APPLICABLE then
6:          R_app <- R_app union {r}
7:      else if status == INDETERMINATE then
8:          R_indet <- R_indet union {r}
9:      end if
10: end for
11: if |R_app| == 1 and R_indet is empty then
12:     return (R_app, uncertainty=false, BuildGroundedExplanation(R_app, P_new))
13: else
14:     // Preserve uncertainty if both apply, neither applies, or ambiguity remains
15:     return (R_app union R_indet, uncertainty=true, ExplainUncertainty(R_app, R_indet, P_new))
16: end if
```

---

### 5.7 Optional Supporting Module: Semantic Delta & Dependency Re-Evaluation (For Baseline B4)

*(Included as optional supporting infrastructure if incremental guideline updates are evaluated alongside static GraphRAG.)*

```text
Algorithm 6: IncrementalSemanticDeltaUpdate(G_old, D_new_guideline)
Input:  Existing KG G_old, new guideline version D_new
Output: Updated KG G_new, invalidated_conflicts

1:  R_new <- ExtractRecommendations(D_new)
2:  R_old <- GetRecommendationsByGuideline(G_old, D_new.guideline_id)
3:  Delta_R <- MatchAndClassifyChanges(R_old, R_new) // ADDED, MODIFIED, UNCHANGED, DEPRECATED
4:  G_new <- CopyGraphMetadata(G_old)
5:  invalidated_conflicts <- empty set
6:  for each (r_old, r_new, change_type) in Delta_R do
7:      if change_type == UNCHANGED then continue
8:      UpdateOnlyAffectedNodesAndConditions(G_new, r_old, r_new, preserve_history=true)
9:      invalidated_conflicts <- invalidated_conflicts union IncidentConflictEdges(G_old, r_old)
10: end for
11: ReRunClassifyDisagreement(invalidated_conflicts, G_new)
12: return (G_new, invalidated_conflicts)
```

---

## 6. Experimental Design, Baselines & Evaluation Protocol

### 6.1 Controlled Baseline Systems (B1–B5)
All systems use the **identical guideline corpus, 30-case benchmark, and underlying LLM**:

| System ID | Architecture | Role in Evaluation |
| :--- | :--- | :--- |
| **B1** | Vector RAG (chunking + embeddings + LLM) | Conventional retrieval baseline |
| **B2** | Conventional GraphRAG (KG + graph retrieval + LLM) | Tests structured relationship retrieval |
| **B3** | Static conflict-aware GraphRAG | Tests condition-aware conflict detection & clarification |
| **B4** *(optional)* | Incremental guideline-update GraphRAG | Supporting versioning comparison |
| **B5** | **Proposed Clarification System** | Full condition-aware comparison, discriminative clarification, and applicability re-evaluation |

**Primary Thesis Comparison:** **B2 vs. B3 vs. B5**.

### 6.2 Three Essential Experiments
1. **Experiment 1 — Conflict Classification:** Can B5 distinguish apparent conflicts caused by differing applicability conditions from genuine disagreements under comparable conditions?
2. **Experiment 2 — Clarification Quality:** Does B5 ask the **minimum useful question** rather than generic or non-decisive questions?
3. **Experiment 3 — Post-Clarification Applicability:** After receiving the answer, does B5 correctly select the applicable recommendation(s) compared with presenting both without clarification?

### 6.3 Five-Component Ablation Study (On B5)
Remove one module at a time and measure impact on conflict classification, question quality, and final applicability accuracy:
1. `- Condition normalization`
2. `- Explicit condition comparison`
3. `- Missing-information ranking`
4. `- Clarification-question generation`
5. `- Post-answer applicability re-evaluation`

### 6.4 Evaluation Metrics

| Component | Metrics |
| :--- | :--- |
| **Recommendation Extraction** | Precision, Recall, F1 |
| **Applicability-Condition Extraction** | Precision, Recall, F1 |
| **Conflict Classification** | Precision, Recall, F1, per-class F1 |
| **Conflict Explanation** | Expert-rated correctness, source-support rate |
| **Missing-Information Identification** | Precision, Recall, relevance |
| **Clarification Questions** | Relevance, minimality (turns/questions asked), answerability, expert-rated usefulness |
| **Post-Clarification Reasoning** | Applicability accuracy, recommendation-selection accuracy |
| **Evidence Grounding & Safety** | Citation correctness, source-support accuracy, **false resolution rate**, **appropriate abstention rate** |

---

## 7. Paper Outline & Reproducibility Checklist

### Recommended Paper Structure
1. **Introduction:** Clinical guideline conflicts, the 2026 scoping review gap (91.8% vs. 19.0%), central RQ, and 3-part contribution summary.
2. **Related Work:** Guideline modeling/conflicts (TMR4I, Haas 2026), Medical GraphRAG (MedGraphRAG, Sesen 2026), and medical clarification (MedRAG 2025), ending with the comparison matrix (Section 2.3).
3. **Problem Formulation & Data Model:** Three-valued patient state, applicability conditions, 5-way disagreement taxonomy, and provenance-linked KG schema.
4. **Methodology (Condition-Aware Clarification Engine):** Steps 1–5 and Algorithms 1–5.
5. **Benchmark Construction:** Domain selection (CAP/CKD), 30-case collection, and clinician validation protocol.
6. **Experiments & Results:** B1–B5 comparison (highlighting B2 vs. B3 vs. B5), Experiments 1–3, and the 5-way ablation study.
7. **Error Analysis, Safety & Limitations:** False conflict classifications, poor questions, abstention behavior, and clinical scope boundaries.
8. **Conclusion:** Summary of findings and future work.

### Pre-Submission Reproducibility Checklist
- [ ] 2026 scoping review (`DOI: 10.3390/make8110376`) numbers verified against original PDF.
- [ ] All 30 benchmark cases backed by verbatim source passages, versions, and dates.
- [ ] Clinician/domain expert validation completed for benchmark and output sample.
- [ ] Identical LLM, prompt budget, and corpus enforced across B1–B5.
- [ ] All code, schemas, and non-proprietary benchmark annotations packaged for release.
