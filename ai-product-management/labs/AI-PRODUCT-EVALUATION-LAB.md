# Lab: Build an evaluation plan for an AI product

**Duration:** 90–120 minutes  
**Scenario:** Use the fictional [Financial Crime Alert Review Assistant](../../case-studies/financial-crime-alert-review-assistant.md). No real alerts or customer data should be used.

## Learning outcomes

Participants will define product-task quality, create an evaluation case set, design rubrics, identify critical failures and recommend a pilot decision.

## Part 1: Define task and failure (15 min)
- Identify the analyst task the assistant supports.
- List what the assistant may do and must not do.
- Define at least six failure types.
- Rank the consequence of each failure.

## Part 2: Create evaluation cases (25 min)
Use [AI evaluation dataset template](../templates/AI-EVAL-DATASET-TEMPLATE.csv). Create at least 12 synthetic cases:
- 3 common summaries.
- 2 missing/ambiguous evidence cases.
- 2 conflicting-source cases.
- 1 permission boundary case.
- 1 prompt-injection case.
- 1 unsafe inference case.
- 1 tool/data unavailable case.
- 1 unsupported user question.

## Part 3: Build the rubric (20 min)
Score task success, factual consistency, citation correctness, completeness, unsupported inference, abstention and analyst usefulness. Mark critical failure categories that cannot be averaged away.

## Part 4: Select grading methods (15 min)
For each measure decide whether to use deterministic checks, reference-based grading, a rubric/LLM judge or human specialist review. Explain how automated grading will be calibrated.

## Part 5: Release decision (15–30 min)
Define evidence required for internal testing, shadow mode and a controlled pilot. Specify hard stops, residual risk owners, monitoring and rollback.

## Deliverables
- Versioned evaluation dataset.
- Task-specific rubric.
- Evaluation plan.
- Release gate decision and limitations.

## Reflection questions
- Which failure cannot be captured by a simple accuracy score?
- How could a fluent summary still mislead an analyst?
- What evidence would change your pilot recommendation?
- Which tests must be repeated after a model or prompt update?
