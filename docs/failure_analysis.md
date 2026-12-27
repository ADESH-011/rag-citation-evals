# RAG System Failure Analysis and Diagnostics

Total Evaluated Cases: 100
Total Diagnosed Failures: 5
System Success Rate: 95.0%

## Diagnostic Breakdown

- **FALSE_REFUSAL**: 4 instances
- **RETRIEVAL_MISS**: 1 instances

## Detailed Log

| Case ID | Mode | Query | Details |
|---|---|---|---|
| `eval_06` | `FALSE_REFUSAL` | What happens if a student plagiarizes on a qu... | Refused an answerable question. |
| `eval_10` | `FALSE_REFUSAL` | What grade is assigned for withdrawing during... | Refused an answerable question. |
| `eval_17` | `FALSE_REFUSAL` | Is a student allowed to enroll in 22 credit h... | Refused an answerable question. |
| `eval_20` | `FALSE_REFUSAL` | What percentage score corresponds to a letter... | Refused an answerable question. |
| `eval_70` | `RETRIEVAL_MISS` | Compare how on-campus housing eligibility dif... | Expected clause(s) ['clause reg-7.3'] not in top chunks. |
