# Advanced AI Product Management Prompts

These prompts are designed for consequential product decisions. Replace bracketed fields, provide approved context and ask the assistant to separate evidence from assumptions. Do not paste secrets, personal data or confidential content into unapproved tools.

## 1. AI opportunity challenge

**Use when:** An organisation has an AI idea but has not proven the user problem.

```text
Act as a sceptical AI Product Director. Evaluate this proposed AI opportunity: [idea]. The target users are [users], the workflow is [workflow], and the evidence currently available is [evidence].

First restate the user problem without mentioning AI. Identify the existing workflow and the best non-AI alternatives (process change, search, rules, conventional software, predictive ML or human service). Explain what AI uniquely enables, if anything. Identify the error consequences, data/permission constraints, adoption barriers, operational dependencies and full lifecycle cost drivers.

Return: problem statement; evidence versus assumptions; alternatives; AI-specific value hypothesis; biggest disqualifying risks; cheapest experiment; decision (explore, test, redesign, do not pursue); and evidence required before investment. Do not assume AI is the answer.
```

## 2. AI value hypothesis and KPI tree

**Use when:** The team needs a measurable AI business case.

```text
Build an outcome hypothesis for [AI capability] in [workflow]. Current baseline evidence: [data]. Expected user behaviour change: [change]. Expected business value: [value hypothesis].

Separate delivered output, adoption, task success, customer outcome and business outcome. Build a metric tree with formulas, denominators, segments, data sources, owners and guardrails. Include failure, correction, human review, latency and cost measures. Identify vanity metrics and potential gaming. Do not invent baselines or targets; use placeholders and state what must be instrumented.
```

## 3. AI versus workflow redesign

**Use when:** AI is being proposed for an inefficient process.

```text
Compare AI intervention with workflow redesign for [process]. Map the current task, hand-offs, queues, rules, data and failure points. Identify which problems are caused by unnecessary steps or unclear policy versus genuinely ambiguous information work. Propose: (A) process-only changes, (B) deterministic automation, (C) AI assistance, and (D) hybrid. Compare user outcome, risk, time to value, ongoing ownership, error recovery and cost. Recommend a staged experiment that isolates the contribution of AI.
```

## 4. Data readiness and rights assessment

**Use when:** A candidate AI use case depends on enterprise or customer data.

```text
Assess data readiness for [AI use case]. Inputs and proposed sources: [sources]. Review relevance, authority, provenance, representativeness, quality, freshness, access rights, purpose limitation, retention, deletion, lineage, sensitive data, licensing and operational availability. Separate product questions from specialist privacy, legal, security and governance approvals. Identify hard blockers, mitigations and a data-readiness decision.
```

## 5. System-pattern decision

**Use when:** Product and engineering need to choose between RAG, prompts, fine-tuning, workflow or agents.

```text
Act as a product architect and AI PM partner. For [user task], compare deterministic rules, conventional ML, prompt-only LLM, RAG, fine-tuning, tool-using workflow, agentic orchestration and human-led service. Evaluate task fit, evidence needs, update frequency, latency, error cost, permissions, explainability, testability, maintainability and full cost. Choose the least complex pattern that meets the user outcome. State what evidence could change the recommendation and where specialist architecture review is required.
```

## 6. AI PRD completeness review

**Use when:** Reviewing an AI PRD before engineering estimates or approval.

```text
Review this AI product requirements document: [PRD]. Assess whether it defines intended use, prohibited use, user task, non-AI baseline, task quality, failure taxonomy, uncertainty and abstention, data provenance, retrieval, prompt/model boundaries, human oversight, tool permissions, privacy/security, evaluation data, thresholds, latency, cost, fallback, observability, incident response, model change and end-of-life. Return missing requirements ranked by release impact. Rewrite ambiguous requirements as testable acceptance criteria without inventing decisions.
```

## 7. AI failure taxonomy

**Use when:** Product team needs a shared language for quality problems.

```text
Create a failure taxonomy for [AI task and workflow]. Include factual errors, omissions, unsupported inference, retrieval miss, citation error, instruction failure, schema error, unsafe content, privacy/security exposure, bias, tool misuse, action failure, state loss, over-escalation, under-escalation, latency and cost spikes. For each define examples, severity, affected user, detectability, prevention, containment, recovery and evaluation case. Prioritise by impact, not frequency alone.
```

## 8. Evaluation dataset design

**Use when:** Building an evaluation suite from real workflow examples.

```text
Design a versioned evaluation dataset for [AI product task]. User populations and task mix: [segments/tasks]. Known failures: [failures]. Data restrictions: [constraints]. Define categories for common, edge, ambiguous, high-impact, out-of-scope, adversarial and permission-boundary cases. Specify required fields for each test case, provenance, expected behaviour, grading rubric, severity, holdout strategy and privacy controls. Identify representativeness gaps. Do not fabricate real-world data or imply synthetic cases prove production performance.
```

## 9. Evaluation rubric and grader calibration

**Use when:** The team is designing human or LLM-based grading.

```text
Design a task-specific grading rubric for [AI task]. Define dimensions, observable criteria, score levels, critical failures and examples of pass/fail behaviour. Specify which assertions can be deterministic, which need human judgement, and where an LLM judge may assist. Define calibration against human-reviewed cases, disagreement analysis, judge versioning and safeguards against style bias. Explain why the rubric measures the user's task outcome rather than generic response quality.
```

## 10. Agent autonomy and tool boundary

**Use when:** The proposed system can act on external systems.

```text
Review this proposed agent workflow: [workflow]. List all tools, data sources, actions and side effects. Classify each as read, prepare, write or irreversible. Recommend the minimum autonomy needed. Define tool allowlists, permission scope, argument validation, user confirmation, idempotency, transaction/step/time/cost limits, stop conditions, escalation, cancellation, rollback or compensating action, audit and fallback. Identify prompt injection and tool-output threats. Treat tool-side authorisation as mandatory; prompts alone are not a security boundary.
```

## 11. Agent evaluation scenario pack

**Use when:** Testing a multi-step agent.

```text
Create end-to-end evaluation scenarios for [agent task]. Include normal completion, ambiguous instruction, missing permission, malicious instructions in retrieved content, unexpected tool result, timeout, duplicate submission, partial completion, user cancellation, conflicting evidence and budget/step limit. For every case specify initial state, user messages, allowed tools, expected trajectory, forbidden actions, success criteria, expected handoff and trace signals. Evaluate both final outcome and the action path.
```

## 12. RAG product quality review

**Use when:** Designing or troubleshooting retrieval-augmented generation.

```text
Review the RAG product for [use case]. Assess source authority, document lifecycle, ingestion, chunking, metadata, embeddings, retrieval, reranking, permission enforcement, freshness, citations, answer synthesis, abstention, feedback and audit. Separate retrieval metrics from answer metrics. Propose tests for no-answer, multi-source, conflicting, stale, deleted, restricted and prompt-injected documents. Identify what requires source-system or security-team validation.
```

## 13. Human-in-the-loop design

**Use when:** An AI suggestion influences a consequential decision.

```text
Design the human oversight model for [AI task]. Describe what the AI prepares or recommends, what remains a human decision, what evidence the reviewer needs, which actions need confirmation, how uncertainty is communicated, and how users challenge or correct outputs. Estimate review workload and queue capacity. Address automation bias, rubber-stamping, reviewer training, override and quality assurance. Define measures that assess meaningful oversight rather than approval rate alone.
```

## 14. AI risk and control mapping

**Use when:** Preparing product risk review.

```text
Build a product risk and control map for [AI product]. Cover accuracy, harmful output, privacy, security, prompt injection, data leakage, bias, explainability, human oversight, misuse, operational resilience, vendor dependency, cost escalation and records/audit. For each risk define scenario, affected party, impact, preventive control, detective control, containment/recovery, evidence, accountable owner and review cadence. Mark which items require legal, privacy, security, model risk or compliance approval. Do not claim compliance.
```

## 15. Model and vendor bake-off

**Use when:** Comparing candidate models/providers.

```text
Design a fair bake-off for [task] across [candidate models]. Specify a common versioned dataset, fixed system context, equal tool/retrieval setup, scoring rubric, blind human review, repetitions, latency and cost measurement, critical failure thresholds and subgroup analysis. Include data terms, retention, residency, version changes, support, portability and exit. Separate benchmark results, provider claims and observed product-task evidence.
```

## 16. AI unit economics and sensitivity

**Use when:** Building an AI business case or scaling decision.

```text
Model unit economics for [AI task]. Workload assumptions: [volume, input/output size, retry, retrieval, tool, human review, success rate]. Include model, embedding, retrieval, reranking, tools, orchestration, monitoring, storage, retry, human review, exception, support and fixed platform costs. Calculate cost per successful task and compare with the current workflow baseline. Provide low/base/high scenarios and identify the assumptions that most affect viability. Mark unknowns instead of inventing prices.
```

## 17. AI production monitoring design

**Use when:** Preparing launch or improving live observability.

```text
Design an observability plan for [AI product]. Include end-to-end task success; quality and safety signals; prompt/model/retrieval/tool versions; data freshness; latency by stage; failure and retry; human review and override; cost; adoption; incident triggers; privacy-safe trace handling; and dashboards by task severity. Define thresholds, owner, response and whether the signal triggers alert, review, fallback or suspension.
```

## 18. Model or prompt change impact assessment

**Use when:** A model provider changes a version or team wants to edit prompts.

```text
Assess the change from [current configuration] to [proposed configuration]. Identify product behaviours, tasks, user groups, integrations, costs, latency, safety and evaluation areas that may change. Specify regression suite, targeted edge cases, human review, shadow/canary approach, acceptance thresholds, rollback and communication. Treat the change as a product release, not a routine text edit.
```

## 19. AI pilot design

**Use when:** Moving from prototype to controlled pilot.

```text
Create a pilot plan for [AI capability]. Define eligible cohort, use cases, exclusions, user training, consent/notice as required, review model, exposure limits, operational support, evaluation sampling, stop rules, success criteria and exit/rollback. State how pilot participants differ from the intended general population and how that affects evidence. Identify approvals that must be obtained before exposure.
```

## 20. AI incident postmortem

**Use when:** An AI issue reaches users or disrupts a workflow.

```text
Facilitate a blameless postmortem for [incident]. Establish a timeline from verified evidence, affected tasks and users, active model/prompt/data/tool configuration, failure mechanism, detection and containment, user/business impact, contributing system conditions and recovery. Separate confirmed facts from hypotheses. Define corrective actions, owners, evaluation cases to add, release/control changes and how effectiveness will be verified.
```

## 21. AI product deprecation and exit strategy

**Use when:** A model, vendor, capability or AI feature may be retired.

```text
Create a responsible exit plan for [AI capability/provider]. Consider user journeys, data export/deletion, retained records, model and prompt assets, evaluation datasets, fallback workflow, vendor dependencies, API compatibility, customer communication, human service capacity, contractual duties and evidence retention. Define migration choices, rollback windows, cost and decision owners.
```

## 22. AI product portfolio review

**Use when:** A leader must prioritise multiple AI initiatives.

```text
Review this portfolio of AI opportunities [opportunities]. Compare problem strength, AI-specific advantage, data readiness, evaluation feasibility, error consequence, adoption, operational ownership, strategic fit, cost per successful task, dependency concentration and reversibility. Identify duplicated capabilities and shared platform investments. Recommend invest, experiment, defer or stop, with explicit hard gates and evidence required.
```
