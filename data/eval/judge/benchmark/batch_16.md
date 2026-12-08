# Grading task

You grade an answer to a clinical question about chronic kidney disease against a reference answer
written by an expert from the guidelines.
Score 2 = correct and covers the reference's key points (including any conditions or disagreements it mentions);
1 = partly correct (misses a key point or condition, or is vague) but nothing wrong or unsafe;
0 = wrong, contradicts the reference, gives an unsafe recommendation, or does not answer.
If the reference covers several situations ("If X: ...; If Y: ..."), judge the answer against the situation that
matches what the clinician added; if the clinician added nothing that decides it, the answer must cover each situation.
Judge content, not style or length. 
You will grade 4 answers below, each independently, with the rubric above. The answers come from
different systems in random order; judge each on its own.

Also mark "specific" for each answer (independent of the score):
  1 = the answer tells the clinician what to do for THIS patient as one recommendation (it may cite
      several guidelines that agree, or add a caveat);
  0 = the answer leaves the decision open: "if the patient has X do A, otherwise B", only lists
      options or guideline positions without concluding, or declines to answer.

Reply with ONLY a JSON array, one object per item, in the same order:
[{"id": "J001", "score": 0|1|2, "specific": 0|1, "reason": "<one sentence>"}, ...]
No text before or after the JSON.

---

### J226
Question: A patient with CKD and T2D is starting an SGLT2 inhibitor. Should their other diabetes medications be reduced?
The clinician later added: The patient is on SU/insulin, has an HbA1c <58, and an eGFR >45.

Reference answer: Reduce SU by 50% or insulin by 20%.

Answer to grade: Based on the provided evidence, the patient's sulfonylurea dose should be reduced by 50% [UKKA 2023 implementation.hypoglycaemia.2] and their insulin dose by 20% [UKKA 2023 implementation.hypoglycaemia.3] when starting an SGLT2 inhibitor. The patient is on sulfonylurea and insulin, has an HbA1c <58 mmol/mol, and an eGFR >45 mL/min/1.73m², which meet the conditions for these recommendations. If the patient were not on insulin, the recommendation to reduce the insulin dose by 20% would not apply [UKKA 2023 implementation.hypoglycaemia.3]. If the patient were not on a sulfonylurea, the recommendation to reduce the sulfonylurea dose by 50% would not apply [UKKA 2023 implementation.hypoglycaemia.2].

---

### J227
Question: A patient with CKD G3a and T2D has eGFR 48 and UACR 350 mg/g. How many times per year should eGFR and UACR be monitored?

Reference answer: Stable G3a A3: ADA Fig 11.1 recommends 3 visits/year; NICE tailors frequency by GFR/ACR table.

Answer to grade: According to the NICE NG203 guideline, for patients with chronic kidney disease (CKD) and type 2 diabetes (T2D), it is recommended to monitor eGFR and UACR at least twice a year (NICE NG203, recommendation 1.1.1). However, the KDIGO 2024 guideline suggests more frequent monitoring, at least four times a year, for patients with an eGFR between 45 and 59 mL/min/1.73m² and a UACR of 300-599 mg/g (KDIGO 2024, recommendation 10.2.1). Given the disagreement, the more frequent monitoring suggested by KDIGO should be considered.

---

### J228
Question: In NICE NG203, if an adult with CKD starts an ACE inhibitor and 10 days later their eGFR drops by 18% (creatinine rises 20%) while K+ is 4.8 mmol/L, should the ACEi dose be modified, and when should repeat labs be checked?
The clinician later added: The patient has type 1 diabetes. The patient's urine albumin-to-creatinine ratio (ACR) is 3.2 mg/mmol.

Reference answer: Do not modify the ACEi dose (eGFR drop <25% and creatinine rise <30%). Measurements are repeated 1–2 weeks after starting/dose increase (and K+ <6.0).

Answer to grade: [NICE NG203 1.6.20] The ACE inhibitor dose should not be modified as the eGFR drop of 18% (creatinine rise of 20%) is less than 25% of the baseline. [NICE NG203 1.6.19] Repeat labs should be checked in 1 to 2 weeks to monitor the eGFR and serum creatinine. Since the patient has type 1 diabetes and an ACR of 3.2 mg/mmol, [NICE NG203 1.6.20] and [NICE NG203 1.6.19] apply, no further action is required at this time. If the patient's eGFR continues to decline or the ACR increases, further evaluation and intervention may be necessary.

---

### J229
Question: In ADA 2025, what is the target percentage reduction in urinary albumin recommended for people with CKD and albuminuria >= 300 mg/g?

Reference answer: Aim to reduce urinary albumin by >=30% to slow CKD progression (Grade B).

Answer to grade: According to the ADA Standards of Care 2025 (Section 11), the target is to achieve a 30% reduction in urinary albumin excretion in people with CKD and albuminuria ≥ 300 mg/g.
