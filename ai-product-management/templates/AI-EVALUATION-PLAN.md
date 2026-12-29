# AI Evaluation Plan

## 1. Evaluation objective
- Product task:
- User / cohort:
- Release decision informed:
- Consequence of failure:
- Evaluation owner:

## 2. System configuration
- Model/provider/version:
- System prompt version:
- User prompt/template version:
- Retrieval corpus and index version:
- Tools and permissions:
- Orchestration version:
- Runtime settings:

## 3. Dataset design
- Dataset ID / version:
- Source and provenance:
- Permitted use and privacy review:
- Train/development/holdout separation:
- Task categories and expected coverage:
- Edge / ambiguous / adversarial cases:
- High-severity cases:
- Known representativeness gaps:

## 4. Evaluation dimensions
| Dimension | Metric / rubric | Method | Criticality | Threshold | Rationale |
|---|---|---|---|---|---|
| Task success | | | | | |
| Correctness | | | | | |
| Grounding | | | | | |
| Completeness | | | | | |
| Instruction adherence | | | | | |
| Safety | | | | | |
| Permission compliance | | | | | |
| Abstention / escalation | | | | | |
| Tool use | | | | | |
| Latency / cost | | | | | |

## 5. Grading and calibration
- Deterministic assertions:
- Reference-based grading:
- Rubric / LLM judge:
- Human expert review:
- Calibration sample and disagreement handling:
- Judge prompt and version:
- Reviewer training:

## 6. Execution
- Baseline run:
- Candidate run:
- Number of cases:
- Repetitions / sampling:
- Segment analysis:
- Error severity:
- Statistical / uncertainty considerations:

## 7. Release criteria
- Required overall results:
- Critical case requirements:
- Guardrails and hard stops:
- Human oversight:
- Limitations accepted:
- Approvers and decision owner:

## 8. Results and decision
- Summary:
- Regressions:
- Improvements:
- Critical failures:
- Confidence / limitations:
- Decision: proceed / remediate / stop
- Required actions:
- Next evaluation date:
