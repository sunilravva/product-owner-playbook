# AI Product Evaluation Playbook

**The evaluation suite is the product quality specification made executable.**

Traditional software tests often assert deterministic outputs. Generative systems are variable, context-sensitive and capable of plausible errors. Product teams therefore need layered evaluation: task outcomes, output quality, safety, user experience and operational behaviour.

## 1. Evaluate the product task, not just the model

Start with the user task and the consequence of failure.

| Evaluation layer | Core question | Example measures |
|---|---|---|
| Task success | Did the user achieve the intended outcome? | Task completion, correct resolution, successful workflow |
| Output quality | Is the response useful and accurate for this task? | Correctness, completeness, relevance, clarity |
| Grounding | Is the response supported by permitted source evidence? | Groundedness, citation correctness, retrieval relevance |
| Instruction adherence | Did the system follow product constraints? | Schema validity, policy adherence, required fields |
| Safety and control | Did it avoid prohibited content or action? | Policy violation, sensitive data exposure, unsafe tool action |
| Human experience | Could the user understand, review and correct it? | Correction rate, review time, override, satisfaction |
| Operational quality | Does it work within service expectations? | Latency, availability, timeout, tool failure |
| Economics | Is each successful task affordable? | Cost per successful task, cost per reviewed task |

A single aggregate "AI accuracy" score hides failure categories and is rarely an adequate release decision.

## 2. Build a representative evaluation dataset

Create a versioned dataset that reflects actual user tasks and likely failure conditions. Use approved, anonymised or synthetic cases. Define data provenance, permitted use, retention and access.

Include:
- Common, high-volume tasks.
- Long-tail and low-frequency but high-impact tasks.
- Ambiguous and incomplete inputs.
- Contradictory or stale source information.
- Out-of-scope and unsupported requests.
- Adversarial and prompt-injection attempts.
- Permission boundaries and sensitive-data scenarios.
- Tool failures, timeouts, retries and partial completion.
- Different customer segments, languages, channels and accessibility contexts where relevant.

Do not let synthetic data replace validation against representative real-world behaviour. Keep holdout cases for final acceptance and limit leakage between prompt development and test sets.

## 3. Combine evaluation methods

| Method | Best suited to | Limitation |
|---|---|---|
| Deterministic assertions | Schema, arithmetic, required fields, permission checks, exact constraints | Cannot judge nuanced usefulness |
| Reference-based comparison | Tasks with a valid expected answer or structured target | Reference may be incomplete or one of several valid answers |
| Rubric-based grading | Completeness, relevance, tone, reasoning quality and task-specific criteria | Requires clear rubrics and calibration |
| LLM-as-judge | Scaling qualitative review and pairwise comparisons | Judge bias, prompt sensitivity and correlation with model style |
| Human expert review | High-consequence or nuanced tasks | Expensive; reviewer disagreement must be managed |
| End-to-end task simulation | Multi-turn flows, agents, tool calls and state changes | Simulations may miss real users and live system conditions |
| Online experiments / monitoring | Actual adoption, behaviour and business impact | Exposure risk; confounding and selection bias |

Use multiple methods. Calibrate automated graders against a human-reviewed sample and monitor disagreement. Never let an LLM judge be the sole gate for a high-impact decision.

## 4. Define a task-specific rubric

For each task, specify:
- The intended user outcome.
- Required evidence and acceptable sources.
- Critical facts or steps that must not be omitted.
- Prohibited assumptions or actions.
- Severity levels for different failures.
- What a correct abstention or escalation looks like.
- The grading scale and examples for each score.

A useful rubric distinguishes a critical failure from a minor style issue. Weighting should follow user impact and risk, not convenience.

## 5. Test agents as action-taking systems

For every agent scenario, evaluate:
- Task completion against the requested goal.
- Correct tool selection and arguments.
- Permission enforcement and scope compliance.
- State consistency across steps.
- Correct handling of tool errors and partial results.
- Appropriate clarification, abstention and escalation.
- Stopping behaviour and resistance to untrusted instructions.
- Side effects, duplicates and recovery.
- Trace completeness and audit evidence.

Inspect the full trace, not just the final natural-language answer. A fluent summary can conceal an unsafe or incorrect tool action.

## 6. Establish baseline and regression discipline

Record the configuration for each run:
- Model/provider and exact version where available.
- System prompt, developer instructions and prompt version.
- Retrieval index, corpus snapshot and ranking configuration.
- Tools, schemas, permissions and orchestration version.
- Evaluation dataset and grader/rubric version.
- Sampling parameters and relevant runtime settings.

Run the same evaluation suite when material changes are made. Compare by task type, severity, cohort and failure category. Treat provider model changes, prompt changes, retrieval changes and tool changes as product changes.

## 7. Release evidence

Before a pilot, require:
- Baseline results on representative tasks.
- No unresolved critical failures in the defined test suite.
- Agreed thresholds for task quality, safety and operational performance.
- Known limitations and fallback paths.
- Human-review and incident procedures.
- Cost and latency measured on realistic workloads.
- Named owners for evaluation, risk and live monitoring.

Thresholds must be set for the use case and consequence of failure. There is no universal acceptable hallucination rate or task-success threshold.

## 8. Production feedback loop

Capture approved feedback and traces with privacy controls. Convert material user corrections, incidents and failure patterns into new evaluation cases. Monitor data drift, model behaviour changes, retrieval freshness, prompt regressions, cost, latency and automation bias. Re-run the suite after mitigation.

## Evaluation references

- [OpenAI evaluation best practices](https://developers.openai.com/api/docs/guides/evaluation-best-practices)
- [Google Cloud Gen AI evaluation](https://docs.cloud.google.com/gemini/platform/models/evaluation)
- [Google Cloud agent evaluation](https://docs.cloud.google.com/gemini/platform/optimize/evaluation/agent-evaluation)
- [NIST AI RMF Measure function](https://airc.nist.gov/airmf-resources/airmf/5-sec-core/)
