# Model and Vendor Selection for Product Managers

Do not select a model from a public leaderboard alone. Select the system that best performs the product task under your own quality, risk, cost and operating constraints.

## 1. Define non-negotiable requirements first

- Task types and expected outputs.
- Languages, modalities and input sizes.
- Required quality and unacceptable failure modes.
- Data location, retention and provider training/use terms.
- Security, privacy and access requirements.
- Latency and availability expectations.
- Throughput, concurrency and rate limits.
- Tool calling and structured-output requirements.
- Logging, observability and audit needs.
- Portability, fallback and exit requirements.

## 2. Compare on representative product tasks

Use the same versioned dataset and task-specific rubrics across candidates. Compare:
- Task success and output quality.
- Critical failure and abstention behaviour.
- Robustness to ambiguous, adversarial and long-context inputs.
- Grounding and citation quality for retrieval tasks.
- Tool-call correctness for agent tasks.
- Latency distribution, not only average latency.
- Cost per successful task, including retries and tools.
- Operational support and provider reliability.

## 3. Model selection scorecard

| Criterion | Suggested evidence | Hard stop? |
|---|---|---|
| Task quality | Evaluation suite by task and severity | Potentially |
| Safety/control | Risk and red-team test results | Yes for critical unresolved risks |
| Data/privacy terms | Contract, technical controls and data-flow review | Yes |
| Latency | p50/p95/p99 on expected workload | Depends on user task |
| Cost | Measured unit economics under realistic load | May be |
| Availability | Provider and service evidence | Depends on criticality |
| Tool/structured output | Contract and end-to-end tests | For workflows that require it |
| Portability | Migration and exit exercise | Risk-based |
| Support | SLA, incident communication, roadmap | Risk-based |
| Version stability | Change notification and deprecation policy | Risk-based |

## 4. Avoid misleading comparisons

- Keep prompts, retrieval data, tools and parameters controlled.
- Compare outputs blind where practical.
- Report quality by task type, not just one average.
- Include human review and remediation costs.
- Distinguish provider claims from independent test results.
- Do not compare a tuned candidate against an untuned baseline without stating it.
- Re-test after model version changes.

## 5. Provider due diligence questions

- Can submitted data be used for provider training?
- What retention controls and deletion processes exist?
- How are data residency and subprocessors documented?
- How are model versions changed or deprecated?
- What availability and support commitments apply?
- What audit, logging and incident information is available?
- What are rate limits, burst limits and cost controls?
- Can prompts, tools and evaluation data be exported?
- What is the migration path if the service becomes unavailable or unsuitable?

## Decision record

**Chosen candidate:** [candidate]

**Task-level evidence:** [evaluation results]

**Critical limitations:** [limitations]

**Data and security review:** [status / owner]

**Operational fit:** [latency, availability, support]

**Economics:** [cost per successful task]

**Fallback and exit:** [approach]

**Approvers:** [roles]
