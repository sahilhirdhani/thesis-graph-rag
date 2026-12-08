# RAGAS-style metrics on `benchmark2`

Judgements by **gemini-4-hydrogen** via its chat app (claims and context usefulness); scores computed with the RAGAS formulas in src/eval/ragas_chat.py. Per case (B4: mean over its own branches or its 'I don't know' run). B1 has no context. For B3/B4 the context is the evidence pack (retrieval + graph).

| System | Cases | ID context recall | Context recall | Context precision | Faithfulness | Factual correctness | Answer precision |
|---|---|---|---|---|---|---|---|
| B1 LLM only | 48 | – | – | – | – | 0.17 | 0.28 |
| B2 RAG | 48 | 0.75 | 0.68 | 0.66 | 0.80 | 0.41 | 0.42 |
| B3 KG, no clarification | 48 | 0.68 | 0.65 | 0.37 | 0.82 | 0.42 | 0.39 |
| B4 KG + clarification | 48 | 0.71 | 0.70 | 0.32 | 0.80 | 0.38 | 0.33 |
