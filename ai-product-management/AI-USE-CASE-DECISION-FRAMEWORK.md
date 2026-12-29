# AI Use-Case Decision Framework

A compelling demo is not a product opportunity. Use this framework before committing to an AI solution.

## 1. Define the job, not the technology

- Who is the user?
- What are they trying to accomplish?
- What triggers the task and how often does it happen?
- What is difficult, slow, expensive or inconsistent today?
- What is the measurable cost of the current experience?
- What does a good outcome look like to the user and the business?

## 2. Compare the alternatives

| Option | Use when | Typical trade-off |
|---|---|---|
| Process redesign | The problem is unnecessary steps, unclear ownership or poor policy | Often cheapest and most predictable; may not solve language or judgement tasks |
| Rules / deterministic workflow | Inputs and decision logic are explicit and stable | Explainable and testable; brittle when inputs or rules are ambiguous |
| Search / navigation | Users need to find existing authoritative information | Easier to govern than generation; does not synthesise or perform the task |
| Predictive ML | Historical data supports a defined prediction or classification task | Requires data, monitoring and model validation; outputs are probabilistic |
| Generative AI | The task involves language, synthesis, transformation or unstructured content | Variable outputs require evaluation, guardrails and fallback |
| RAG | Answers need to be grounded in a changing, permissioned knowledge base | Adds retrieval, indexing, freshness and access-control complexity |
| Agentic workflow | The task needs multi-step planning and tool use with a bounded goal | More autonomy introduces more failure modes, permissions and operational risk |
| Human service | Judgement, empathy or high-consequence accountability cannot be safely delegated | Higher manual cost, but may be the right experience |

## 3. Score the opportunity

Score each dimension from 1 (weak) to 5 (strong). Record evidence, not intuition.

| Dimension | What a high score means |
|---|---|
| User problem strength | Frequent, meaningful problem supported by evidence |
| AI-specific advantage | AI adds value beyond simpler alternatives |
| Data/context readiness | Legitimate, representative, current and accessible data |
| Measurability | Task success and failure can be observed and evaluated |
| Error tolerance | Errors can be detected, contained, corrected and recovered from |
| User acceptance | Users understand the role and limitations of AI |
| Operational readiness | Ownership, support, monitoring and fallback are feasible |
| Economic viability | Expected value exceeds full lifecycle cost |
| Strategic fit | Capability supports a coherent product or business strategy |

Do not rely on a single total score. A weak score on legitimacy, controllability, safety or measurement may be a hard stop even when the average is high.

## 4. Red flags that should stop or reshape the opportunity

- No clear user or business problem beyond "we should use AI".
- No credible non-AI baseline or comparator.
- Data rights, provenance, access or retention are unclear.
- The product cannot detect material errors or harmful outputs.
- The team has no representative evaluation cases.
- A wrong answer or action can cause material harm and no effective containment exists.
- Users cannot contest, correct or escalate the result where needed.
- The economics work only when human review and exception handling are ignored.
- The system requires broad permissions unrelated to the task.
- The product depends on a provider capability or price assumption that has not been validated.

## 5. Write the opportunity decision

**Problem:** [user and task]

**Evidence:** [observations, data, research]

**Current alternative:** [manual, rules, search, existing software]

**AI-specific advantage:** [why AI may improve the outcome]

**Chosen pattern:** [pattern and rationale]

**Failure consequence:** [what happens when output is wrong]

**Controls and recovery:** [how failure is prevented, detected, contained and corrected]

**Measure:** [task outcome, guardrail and cost]

**Decision:** [explore / prototype / do not pursue / revisit]

**Evidence still required:** [tests, data, approvals]
