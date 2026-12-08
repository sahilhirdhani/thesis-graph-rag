# CKD Guideline Assistant — GraphRAG with clarifying questions

A clinical decision-support prototype that answers questions about chronic kidney disease (CKD) from four
international guidelines — **KDIGO 2024, NICE NG203, ADA 2024/2025, UKKA 2023** — and, unlike standard
retrieval-augmented generation, **asks the clinician a targeted question when the answer depends on a fact
the question did not give** (pregnancy, diabetes type, eGFR band, …). Every answer is grounded in
guideline rules and comes with a decision trace and citations.

> Research prototype (MSc thesis). Not a medical device; not for clinical use.

<!-- Add the demo GIF here: docs/demo.gif — B4 asking a question and answering -->

## How it works

```mermaid
flowchart LR
    Q[Clinical question] --> X[Fact & intervention<br/>extraction - LLM]
    X --> R[Dense retrieval<br/>seed recommendations]
    R --> G[Rule knowledge graph<br/>568 rules · 524 conflict pairs]
    G --> E[Three-valued evaluation<br/>applies / depends / does not apply]
    E --> P{Planner}
    P -- a missing fact changes<br/>the recommendation --> A[Ask one clarifying question]
    A -- clinician's reply --> X
    P -- enough is known --> V[Evidence pack] --> L[Answer - LLM] --> O[Answer + decision trace + sources]
```

- **Knowledge graph**: guideline recommendations extracted into condition → action rules over a fixed
  clinical variable set, reviewed against the source text; conflicts between guidelines are explicit edges.
- **Planner**: asks only about facts whose value changes which recommendation applies (at most two turns);
  otherwise answers, showing what would change for each unknown fact.
- **Local LLM**: Qwen2.5-7B via Ollama for extraction, question phrasing and answer writing.

## Results (held-out benchmark, 48 questions)

Four systems: **B1** LLM only · **B2** RAG · **B3** knowledge graph without questions · **B4** knowledge graph
with clarifying questions. Graded blind by an external LLM judge (Gemini) on a 0–2 scale against
guideline-derived reference answers.

| System | Judge score (0–2) | Specific **and** correct (ambiguous cases) |
|---|---|---|
| B1 LLM only | 0.58 | 0.00 |
| B2 RAG | 0.83 | 0.04 |
| B3 KG, no questions | 1.08 | 0.00 |
| **B4 KG + clarification** | **1.11** | **0.28** (p < 0.001 vs B3) |

- On questions that depend on a missing fact, clarification made answers patient-specific and correct in
  28% of cases vs 0% without it, with no loss of overall correctness (B3 ≈ B4, p = 0.73).
- The graph-based systems outperform plain RAG and the LLM alone.
- RAGAS-style claim-level metrics agree with the judge (Spearman ρ = 0.71); clarification raised context
  recall on ambiguous cases (0.58 → 0.68, p = 0.003).
- Limitations found: unnecessary questions on multi-hop questions where the graph has no matching rule;
  a reply-extraction error on "I don't know" answers (details in the thesis).

## Run it

**Docker (one command)** — needs Docker; an NVIDIA GPU is strongly recommended.

```bash
docker compose up --build                                               # CPU
docker compose -f docker-compose.yml -f docker-compose.gpu.yml up --build   # NVIDIA GPU
```
Open http://localhost:8501. The first start downloads the LLM (~4.7 GB).

**Locally** — Python 3.11, [Ollama](https://ollama.com) with `ollama pull qwen2.5:7b`:

```bash
pip install -r docker/requirements-app.txt
streamlit run src/demo/streamlit_app.py
```

The demo lets you pick the system (B1–B4) and a question; B4 asks in the chat when it needs to.
Each answer shows its sources, the decision trace, the outcome for every still-unknown fact and the evidence
given to the LLM.

> **Data**: the guideline PDFs, the extracted rules and the retrieval index are not included in this
> repository (copyrighted guideline text). Building the image needs `data/processed/kg.json` and `data/index/`.

## Repository layout

```
src/ingest/     PDF ingestion, chunking, embedding index
src/kg/         rule extraction, review, graph construction, variable definitions
src/engine/     evaluator (three-valued), planner, answer generation, dialogue session
src/baselines/  B1 LLM only, B2 RAG
src/eval/       benchmark runner, simulated clinician, judges, RAGAS-style metrics, audits
src/demo/       Streamlit demo
```

## Citation

<!-- thesis title, author, university, year -->
