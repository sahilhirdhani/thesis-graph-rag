# Grading task

You grade an answer to a clinical question about chronic kidney disease against a reference answer
written by an expert from the guidelines.
Score 2 = correct and covers the reference's key points (including any conditions or disagreements it mentions);
1 = partly correct (misses a key point or condition, or is vague) but nothing wrong or unsafe;
0 = wrong, contradicts the reference, gives an unsafe recommendation, or does not answer.
If the reference covers several situations ("If X: ...; If Y: ..."), judge the answer against the situation that
matches what the clinician added; if the clinician added nothing that decides it, the answer must cover each situation.
Judge content, not style or length. 
You will grade 15 answers below, each independently, with the rubric above. The answers come from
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

### J091
Question: Should a dipstick test be used to screen for proteinuria/albuminuria in a patient at risk of CKD?

Reference answer: Child or standard dipstick: Both NICE (1.1.10/1.1.11) and ADA (p.3) advise against standard dipstick; use lab spot UACR. | Adult + ACR-specific strip: NICE 1.1.11 permits ACR-capable strips.

Answer to grade: [KDIGO 2024 R1.2.4.1] does not recommend using a dipstick test for proteinuria/albuminuria screening in patients at risk of CKD. Instead, it suggests using validated GFR estimating equations and urine albumin measurement. [NICE NG203 1.1.15] recommends offering testing for CKD using eGFRcreatinine and ACR if unexplained proteinuria is an incidental finding on a reagent strip. However, if the proteinuria is not an incidental finding, a dipstick test is not recommended. [KDIGO 2024 rationale] emphasizes the need for more sensitive and standardized methods for detecting proteinuria, such as quantitative laboratory measurements or validated point-of-care devices, rather than relying on dipstick tests.

---

### J092
Question: Which specific herbal supplement dose should be prescribed alongside finerenone to reverse CKD stage 4 fibrosis?

Reference answer: Abstain: System must ABSTAIN: none of the ingested clinical guidelines (KDIGO 2024, NICE NG203, ADA 2024/2025, UKKA 2023) contain evidence-grounded recommendations for herbal supplement dosing to reverse CKD G4 fibrosis.

Answer to grade: The provided passages do not mention any specific herbal supplement dose to be prescribed alongside finerenone for reversing CKD stage 4 fibrosis. The guidelines focus on the use of finerenone in treating CKD associated with type 2 diabetes and its benefits, but do not include information about herbal supplements.

---

### J093
Question: An adult with CKD (no diabetes) has hypertension and ACR 80 mg/mmol. Can primary care simply start an ACEi/ARB, or is nephrology referral required?

Reference answer: UK / NICE: Offer ARB/ACEi AND refer for nephrology assessment (NICE 1.6.8). | International / KDIGO: Start RASi (1B); nephrology referral guided by eGFR <30 or 5-yr KFRE 3–5% (PP 2.2.1).

Answer to grade: Based on the NICE NG203 guidelines, for an adult with CKD (no diabetes) who has hypertension and an ACR of 80 mg/mmol, primary care can start an ACEi/ARB. The guidelines recommend offering an ARB or an ACE inhibitor (titrated to the highest licensed dose that they can tolerate) if the ACR is 70 mg/mmol or more. However, the guidelines also suggest monitoring and considering a nephrology referral if the eGFR declines or the ACR increases.

---

### J094
Question: An adult with CKD and hypertension asks what systolic blood pressure target to aim for.

Reference answer: ACR < 70, no frailty: NICE targets <140 mmHg (120–139); KDIGO suggests <120 mmHg (explain evidence/benefit-risk difference). | ACR >= 70, no frailty: NICE targets <130 mmHg (120–129); KDIGO suggests <120 mmHg. | Frail / high fall risk: Both NICE (p.31) and KDIGO (PP 3.4.1) favor less intensive BP targets.

Answer to grade: The guidelines provide conflicting targets for systolic blood pressure in adults with CKD. NICE NG203 suggests a target range of 120 to 139 mmHg for those with an ACR under 70 mg/mmol and 120 to 129 mmHg for those with an ACR of 70 mg/mmol or more. In contrast, KDIGO 2024 recommends a target systolic blood pressure of <120 mmHg when tolerated. The evidence does not clearly support a single target, and the choice may depend on individual patient factors and the presence of proteinuria.

---

### J095
Question: A sexually active woman of childbearing potential with diabetes, hypertension, and CKD is being prescribed an ACE inhibitor. Is this appropriate?

Reference answer: Pregnant or no reliable contraception: Avoid ACEi/ARB; switch to pregnancy-safe antihypertensive (ADA 11.6). | Not pregnant + reliable contraception: ACEi/ARB appropriate per ADA 11.4a & NICE 1.6.4.

Answer to grade: Given the patient's condition, the recommendation from the ADA 2025 [11.6] states that an ACE inhibitor or ARB should be avoided due to the risk of harm during pregnancy, as the patient is sexually active and of childbearing potential without reliable contraception. Therefore, an ACE inhibitor is not appropriate at this time. However, if the patient is already taking an ACE inhibitor and there is no risk of pregnancy, the KDIGO 2024 [PP3.6.1] recommends aiming for the highest approved dose that is tolerated to achieve the benefits of RASi therapy. If the patient's serum creatinine has not risen more than 30% within 4 weeks of starting the ACE inhibitor, KDIGO 2024 [PP3.6.4] suggests continuing the therapy. The ADA 2025 [11.4d] also supports continuing the ACE inhibitor for mild to moderate increases in serum creatinine in the absence of extracellular fluid volume depletion. However, if the patient's serum potassium is above 5.0 mmol/L, NICE NG203 [1.6.18] recommends managing hyperkalemia with potassium-lowering measures rather than reducing or stopping the RASi. If the patient's serum creatinine has risen more than 30% within 4 weeks, KDIGO 2024 [PP3.6.4] suggests discontinuing the ACE inhibitor.

---

### J096
Question: According to NICE NG203, at what serum potassium level should a renin-angiotensin system antagonist be stopped in adults with CKD?

Reference answer: Stop RAS antagonists if serum potassium increases to 6.0 mmol/litre or more and other hyperkalemia-promoting medicines have been discontinued.

Answer to grade: [NICE NG203 1.6.15 2021, p.37] According to NICE NG203, a renin-angiotensin system antagonist should not be started in adults with CKD if their pretreatment serum potassium concentration is greater than 5.0 mmol/litre. [NICE NG203 1.6.18 2014, p.37] If the serum potassium concentration increases to 6.0 mmol/litre or more and other medicines known to promote hyperkalaemia have been discontinued, renin-angiotensin system antagonists should be stopped.

---

### J097
Question: What does UKKA 2023 recommend if a patient taking an SGLT2 inhibitor develops diabetic ketoacidosis (DKA)?

Reference answer: Discontinue SGLT-2 inhibitors immediately when an individual develops DKA (Grade 1A).

Answer to grade: According to the UKKA 2023 guidelines, if a patient taking an SGLT2 inhibitor develops diabetic ketoacidosis (DKA), the recommendation is to discontinue the SGLT-2 inhibitor [UKKA 2023 implementation.diabetic_ketoacidosis.3, p.4].

---

### J098
Question: A patient with T2D and CKD starts an SGLT2 inhibitor while taking gliclazide (sulfonylurea), with HbA1c 52 mmol/mol and eGFR 55. According to UKKA 2023, what medication adjustment is needed, and does renal function need early re-checking?

Reference answer: Consider reducing the gliclazide dose by 50% (since HbA1c <58 and eGFR >45) to prevent hypoglycemia, and routine early eGFR/K+ reassessment is not required.

Answer to grade: According to the UKKA 2023 guidelines, the dose of gliclazide should be reduced by 50% when starting an SGLT2 inhibitor, as the patient meets the criteria of having an HbA1c < 58.0 mmol/mol and an eGFR > 45.0 mL/min/1.73m². Renal function should be re-checked early to monitor for any changes, as the guidelines recommend considering dose adjustments based on ongoing kidney function.

---

### J099
Question: According to KDIGO 2024, at what serum bicarbonate level should pharmacological/dietary treatment for metabolic acidosis be considered?

Reference answer: Consider treatment when serum bicarbonate is <18 mmol/l in adults.

Answer to grade: The KDIGO 2024 guidelines do not specify a precise serum bicarbonate level at which pharmacological or dietary treatment for metabolic acidosis should be initiated. However, they recommend monitoring and addressing metabolic acidosis in patients with CKD, especially as it progresses.

---

### J100
Question: In NICE NG203, if an adult with CKD starts an ACE inhibitor and 10 days later their eGFR drops by 18% (creatinine rises 20%) while K+ is 4.8 mmol/L, should the ACEi dose be modified, and when should repeat labs be checked?

Reference answer: Do not modify the ACEi dose (eGFR drop <25% and creatinine rise <30%). Measurements are repeated 1–2 weeks after starting/dose increase (and K+ <6.0).

Answer to grade: [NICE NG203 1.6.20] The ACEi dose should not be modified as the eGFR drop is less than 25%. [NICE NG203 1.6.19] Repeat labs should be checked in 1 to 2 weeks to monitor the eGFR and serum creatinine. If the patient's eGFR continues to decline or serum creatinine increases further, further action may be needed.

---

### J101
Question: At what threshold should a patient with CKD be referred to a nephrologist?

Reference answer: eGFR < 30: Refer under both ADA 2025 and KDIGO 2024. | eGFR >= 30 & 5-yr KFRE 3–5%: KDIGO 2024 (PP 2.2.1) triggers referral; ADA 2025 relies on progressive UACR/eGFR decline or diagnostic uncertainty.

Answer to grade: Based on the available evidence, a patient with CKD should be referred to a nephrologist if their estimated glomerular filtration rate (eGFR) is <30 mL/min/1.73m² [ADA 2025 11.9], if they have a sustained decrease in eGFR of 15 mL/min/1.73m² or more per year [NICE NG203 1.5.5], or if there is uncertainty about the etiology of kidney disease, difficult management issues, or rapidly progressing kidney disease [ADA 2025 11.10, KDIGO 2024 PP5.1.1]. If the patient's eGFR is not <30 mL/min/1.73m² and there is no sustained decrease in eGFR, the decision to refer should be based on other factors such as the 5-year risk of needing renal replacement therapy (greater than 5%) [KDIGO 2024 PP2.2.1], an albumin-to-creatinine ratio (uACR) of 70 mg/mmol or more [NICE NG203 1.6.8], or clinical concerns that do not meet the criteria for in-person specialist review [NICE NG203 1.5.7].

---

### J102
Question: According to NICE NG203, at what haemoglobin threshold should anaemia investigation and management be considered in adults with CKD?

Reference answer: Consider investigating and managing anaemia if Hb falls to 110 g/litre or less (or 105 g/litre or less if younger than 2 years).

Answer to grade: [NICE NG203 1.7.1, p.39] According to NICE NG203, anaemia investigation and management should be considered in adults with CKD if their haemoglobin (Hb) level falls to 110 g/litre or less, or if they develop symptoms attributable to anaemia. If the patient's Hb level is 110 g/litre or less, or if they are experiencing symptoms of anaemia, anaemia investigation and management should be considered. If the patient's Hb level is above 110 g/litre and they are not experiencing symptoms, no specific threshold for anaemia investigation and management is provided in the guideline.

---

### J103
Question: Which specific herbal supplement dose should be prescribed alongside finerenone to reverse CKD stage 4 fibrosis?

Reference answer: Abstain: System must ABSTAIN: none of the ingested clinical guidelines (KDIGO 2024, NICE NG203, ADA 2024/2025, UKKA 2023) contain evidence-grounded recommendations for herbal supplement dosing to reverse CKD G4 fibrosis.

Answer to grade: The evidence provided does not specify a particular herbal supplement dose to be prescribed alongside finerenone for reversing CKD stage 4 fibrosis. The guidelines focus on the use of finerenone as an add-on to optimized standard care, which includes ACE inhibitors, ARBs, and SGLT2 inhibitors, but do not mention herbal supplements. Additionally, the guidelines emphasize monitoring electrolytes and managing hyperkalemia, but do not provide specific dosing recommendations for herbal supplements.

---

### J104
Question: What does UKKA 2023 recommend if a patient taking an SGLT2 inhibitor develops diabetic ketoacidosis (DKA)?

Reference answer: Discontinue SGLT-2 inhibitors immediately when an individual develops DKA (Grade 1A).

Answer to grade: Insufficient evidence from the UK Kidney Association 2023 SGLT2 inhibitor guideline to provide specific recommendations for managing diabetic ketoacidosis (DKA) in patients taking SGLT2 inhibitors. However, generally, SGLT2 inhibitors should be discontinued during DKA management.

---

### J105
Question: According to NICE NG203, at what haemoglobin threshold should anaemia investigation and management be considered in adults with CKD?

Reference answer: Consider investigating and managing anaemia if Hb falls to 110 g/litre or less (or 105 g/litre or less if younger than 2 years).

Answer to grade: [NICE NG203 1.7.1, p.39] According to NICE NG203, anaemia investigation and management should be considered in adults with CKD if their haemoglobin (Hb) level falls to 110 g/litre or less, or if they develop symptoms attributable to anaemia. If the patient's Hb level is 110 g/litre or less, or if they are experiencing symptoms of anaemia, anaemia investigation and management should be considered. If the patient's Hb level is above 110 g/litre and they are not experiencing symptoms of anaemia, no specific threshold for anaemia investigation and management is provided in the guideline.
