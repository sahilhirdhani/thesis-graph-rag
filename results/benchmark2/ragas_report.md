# RAGAS results on `benchmark2`

Evaluator LLM: `ollama:qwen2.5:7b`. Per case (each question counts once; B4 = mean over its own branches or its 'I don't know' run). B1 has no context, so only factual correctness and answer precision apply. For B3/B4 the context is the evidence pack, i.e. retrieval + graph.

| System | Cases | ID context recall | Context recall | Context precision | Faithfulness | Factual correctness | Answer precision | Failed RAGAS calls |
|---|---|---|---|---|---|---|---|---|
| B1 LLM only | 3 | – | – | – | – | 0.10 | 0.17 | 0/3 |

Failed calls are left out of the means (the evaluator LLM did not return a usable structured answer).
