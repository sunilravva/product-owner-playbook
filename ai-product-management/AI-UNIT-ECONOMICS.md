# AI Product Unit Economics

A generative AI feature can look inexpensive at prototype scale and become uneconomic when usage, retries, retrieval, tool calls, human review and support are included.

## 1. Define the economic unit

Choose a unit linked to delivered value:
- A successfully completed user task.
- A correctly processed case.
- A resolved support interaction.
- A verified document or workflow step.
- A successful API/agent transaction.

Do not use "tokens generated" as the product value unit.

## 2. Calculate full cost per successful task

Include:
- Input and output token usage.
- Embedding, retrieval and reranking.
- Tool/API calls and third-party services.
- Orchestration, storage, monitoring and logging.
- Failed attempts, retries and agent loops.
- Human review, correction, escalation and rework.
- Support, operations and incident handling.
- Evaluation, testing and change management.
- Fixed platform and vendor commitments allocated sensibly.

**Cost per successful task = total attributable cost / successful task completions**

Define "successful" using product acceptance criteria, not merely an HTTP 200 or a generated response.

## 3. Compare against the baseline

| Economic dimension | Current process | AI-assisted process |
|---|---|---|
| Staff time per task | | |
| External service cost | | |
| Error/rework cost | | |
| Review and escalation | | |
| Support and operations | | |
| Volume handled | | |
| Quality / customer outcome | | |
| Total cost per successful task | | |

Account for quality and risk. Faster output is not a saving if correction work or failure costs rise.

## 4. Model scenarios

Estimate expected, low and high usage:
- Average and peak input/output size.
- Number of model calls per task.
- Retrieval and tool calls.
- Retry and abstention rates.
- Human review share and review duration.
- Success rate by task category.
- Provider price and rate-limit assumptions.
- Growth in users, complexity and context size.

Use measured workload data as soon as available. Label all prototype assumptions.

## 5. Product metrics

- Cost per successful task.
- Cost per accepted response.
- Human minutes per successful task.
- Retry and escalation cost.
- Contribution margin or cost avoidance where appropriate.
- Value realised per successful task.
- Cost variability during peak load.
- Quality and safety guardrails.

## 6. Economic decision questions

- Does AI improve the outcome enough to justify the full lifecycle cost?
- Which task types are economically attractive and which should remain manual?
- Can routing use a cheaper deterministic or smaller-model path for simple tasks?
- Does adding more context improve outcomes enough to justify cost and latency?
- How do review costs change as the product scales?
- What happens if provider prices or model behaviour change?
- Is the product still valuable when we include exception handling and support?

Do not assume that lower token cost automatically produces better unit economics.
