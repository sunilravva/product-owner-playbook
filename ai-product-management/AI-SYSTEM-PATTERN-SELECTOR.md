# AI System Pattern Selector

Choose a system design based on the product task, evidence, failure cost and operating constraints. Do not select an agent simply because the technology is available.

## Pattern comparison

| Pattern | Good fit | Main product risks | Product questions |
|---|---|---|---|
| Deterministic workflow / rules | Stable, explicit rules and repeatable processes | Rules drift, exception explosion | Can the rule be made testable and maintained? |
| Predictive ML | Forecasting, ranking, classification from structured or labelled data | Bias, drift, false positives/negatives | What is the target, ground truth and decision threshold? |
| Prompt-based LLM | Language transformation, drafting, extraction or summarisation with bounded scope | Variability, unsupported claims, prompt sensitivity | Can outputs be constrained and evaluated? |
| RAG | Questions answered from a changing or controlled knowledge base | Retrieval misses, stale sources, access leakage, false citations | Is the right evidence retrieved and permission-checked? |
| Fine-tuning | Repeated task behaviour, style or domain pattern where examples and evaluation support it | Data quality, cost, regression, maintenance | Is prompting/RAG insufficient and is there a stable training signal? |
| Tool-using workflow | A known sequence of model and tool steps | Integration failures, state errors, partial completion | Can orchestration be explicit and deterministic? |
| Agentic system | Dynamic multi-step tasks where planning and tool choice genuinely add value | Compounding errors, unsafe actions, loops, permissions | Is autonomy necessary, bounded, observable and interruptible? |
| Human-led with AI assist | High-consequence work where AI reduces preparation effort | Automation bias, over-reliance, workflow friction | Does the human have time, evidence and authority to review? |

## Decision sequence

1. Can process change or rules solve the problem? Start there unless evidence says otherwise.
2. Does the task require prediction? Evaluate a predictive model against a transparent baseline.
3. Does it require language or unstructured-content understanding? Test an LLM for the narrow task.
4. Does the answer need current or private enterprise knowledge? Evaluate RAG and source-level permissions.
5. Is consistent behaviour the main gap, and do you have suitable labelled examples? Investigate fine-tuning only after prompt and retrieval baselines.
6. Does the system need to decide which action/tool to take across multiple steps? First test a fixed tool-using workflow. Introduce agent autonomy only if the flexibility provides measurable value.
7. Does the impact of error require judgement or accountability? Keep a human decision point or use a narrower system boundary.

## Architecture questions Product Managers should ask

- What are the inputs, context sources and authoritative data?
- What is the model expected to produce?
- What is the model explicitly not permitted to do?
- Which steps are deterministic and which are probabilistic?
- How are permissions enforced at retrieval and tool execution?
- What happens when confidence is low, evidence conflicts or a dependency fails?
- How can a user correct the result?
- Which components can be independently evaluated and versioned?
- What is the fallback if the model or provider is unavailable?
- How will latency, cost and quality be monitored end to end?

## Decision record

**User task:** [task]

**Options assessed:** [rules / ML / LLM / RAG / fine-tuning / workflow / agent / human]

**Chosen pattern:** [pattern]

**Why simpler alternatives are insufficient:** [evidence]

**Risks introduced:** [risks]

**Controls and fallbacks:** [controls]

**Evaluation approach:** [cases and measures]

**Decision owner and technical reviewers:** [roles]
