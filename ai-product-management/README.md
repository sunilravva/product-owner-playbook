# AI Product Management Playbook

[![Evaluation runner smoke test](https://github.com/sunilravva/product-owner-playbook/actions/workflows/ai-product-eval-smoke-test.yml/badge.svg)](https://github.com/sunilravva/product-owner-playbook/actions/workflows/ai-product-eval-smoke-test.yml) [![Python 3.9+](https://img.shields.io/badge/Python-3.9%2B-blue.svg)](tools/evaluation-runner/README.md)

**From AI idea to trusted, measurable product in production.**

This is the advanced track of the Product Owner & Product Manager Playbook. It is for product professionals who need to make real product decisions about generative AI, LLM applications, retrieval-augmented generation (RAG), AI-enabled workflows and agentic systems.

It is deliberately more than a prompt collection. It is an operating guide for the full lifecycle: deciding whether AI belongs in the solution, choosing the right system pattern, defining product behaviour, building evaluation evidence, managing risk and human oversight, proving unit economics, releasing safely and improving the live product.

## What makes this different

Most AI PM material stops at "write an AI PRD" or "generate user stories". This playbook addresses the difficult questions that determine whether an AI product is useful, safe, supportable and economically viable:

- **AI or not AI?** Establish a non-AI baseline and a decision framework before selecting a model.
- **Which system pattern?** Compare deterministic workflows, predictive ML, prompt-based LLMs, RAG, fine-tuning and agents.
- **How will we know it works?** Build task-level evaluation datasets, rubrics, regression suites and release thresholds.
- **What can the system do?** Define model boundaries, tool permissions, autonomy, human approval and stop conditions.
- **Can we trust and operate it?** Design safety controls, monitoring, incident response, model-change management and auditability.
- **Does the economics work?** Measure cost per successful task, review effort, latency, retries, infrastructure and lifecycle value.
- **Can we launch responsibly?** Use staged release gates with evidence, accountable owners and rollback criteria.

## Start with the lifecycle

| Stage | Product decision | Primary artefact |
|---|---|---|
| 1. Opportunity | Is AI the right intervention for a real user problem? | [AI use-case decision framework](AI-USE-CASE-DECISION-FRAMEWORK.md) |
| 2. Solution pattern | Which architecture pattern is sufficient and proportionate? | [AI system pattern selector](AI-SYSTEM-PATTERN-SELECTOR.md) |
| 3. Product definition | What should the system do, refuse, explain and escalate? | [AI PRD template](templates/AI-PRD-TEMPLATE.md) |
| 4. Evaluation | What evidence demonstrates quality on representative tasks? | [AI evaluation playbook](AI-EVALUATION-PLAYBOOK.md) |
| 5. Trust and control | What can go wrong, who is accountable and when is human review required? | [Trust, safety and governance](AI-TRUST-SAFETY-GOVERNANCE.md) |
| 6. Economics | Does the product create net value at realistic usage and review costs? | [AI unit economics](AI-UNIT-ECONOMICS.md) |
| 7. Release | What evidence is required to move from prototype to pilot and production? | [AI release gates](AI-RELEASE-GATES.md) |
| 8. Live operations | How do we detect, investigate and improve quality after launch? | [AI observability and operations](AI-OBSERVABILITY-OPERATIONS.md) |

## Core playbooks

- [AI Product Lifecycle](AI-PRODUCT-LIFECYCLE.md)
- [AI Use-Case Decision Framework](AI-USE-CASE-DECISION-FRAMEWORK.md)
- [AI System Pattern Selector](AI-SYSTEM-PATTERN-SELECTOR.md)
- [AI Evaluation Playbook](AI-EVALUATION-PLAYBOOK.md)
- [Agentic Product Management](AGENTIC-PRODUCT-MANAGEMENT.md)
- [RAG Product Management](RAG-PRODUCT-MANAGEMENT.md)
- [Human-in-the-Loop Design](HUMAN-IN-THE-LOOP-DESIGN.md)
- [Trust, Safety and Governance](AI-TRUST-SAFETY-GOVERNANCE.md)
- [Model and Vendor Selection](MODEL-AND-VENDOR-SELECTION.md)
- [AI Unit Economics](AI-UNIT-ECONOMICS.md)
- [AI Observability and Operations](AI-OBSERVABILITY-OPERATIONS.md)
- [AI Release Gates](AI-RELEASE-GATES.md)
- [AI Product Management Competency Matrix](AI-PM-COMPETENCY-MATRIX.md)
- [Reference Library](REFERENCE-LIBRARY.md)
- [Advanced AI Product Management Curriculum](../training/AI-PRODUCT-MANAGEMENT-CURRICULUM.md)

## Practical toolkit

- [Advanced AI PM prompts](PROMPT-LIBRARY.md)
- [AI template index](templates/README.md)
- [AI Product Canvas](templates/AI-PRODUCT-CANVAS.md)
- [AI PRD template](templates/AI-PRD-TEMPLATE.md)
- [Evaluation plan template](templates/AI-EVALUATION-PLAN.md)
- [Evaluation dataset template](templates/AI-EVAL-DATASET-TEMPLATE.csv)
- [Agent design specification](templates/AGENT-DESIGN-SPEC.md)
- [AI risk and control register](templates/AI-RISK-CONTROL-REGISTER.csv)
- [Model selection scorecard](templates/MODEL-SELECTION-SCORECARD.md)
- [AI unit economics model](templates/AI-UNIT-ECONOMICS-MODEL.csv)
- [AI release readiness checklist](templates/AI-RELEASE-READINESS.md)
- [Production AI incident runbook](templates/AI-INCIDENT-RUNBOOK.md)

## Case studies and labs

- [Financial crime alert review assistant](../case-studies/financial-crime-alert-review-assistant.md)
- [AI agent for SME lending intake](../case-studies/ai-agent-sme-lending-intake.md)
- [AI product evaluation lab](labs/AI-PRODUCT-EVALUATION-LAB.md)
- [Agent product design lab](labs/AGENT-PRODUCT-DESIGN-LAB.md)
- [All labs](labs/README.md)
- [Deterministic evaluation runner](tools/evaluation-runner/README.md) — smoke-tested in GitHub Actions; see [workflow run](https://github.com/sunilravva/product-owner-playbook/actions/runs/52566558049)

All scenarios and datasets in this section are fictional and intended for learning. Do not use real customer, employee, transaction or production data.

## Who should use this

- Product Managers accountable for AI product strategy and outcomes.
- Product Owners translating AI product direction into delivery.
- AI Product Managers defining model-enabled experiences and evaluation.
- Platform and Data Product Owners responsible for RAG, data and shared AI capabilities.
- Product leaders deciding AI investment, governance and operating models.
- Business, risk and technology partners collaborating on AI product delivery.

## How to use this track

1. Start with the use-case decision framework, not the model.
2. Select the simplest system pattern that meets the need.
3. Define product quality and failure boundaries before development.
4. Create evaluation cases before optimising prompts or models.
5. Make trust, human oversight, privacy and economics part of product requirements.
6. Require evidence at each release gate.
7. Continue evaluating the live product and every material model, prompt, data or tool change.

## Reference foundations

This playbook is original educational guidance. It draws on publicly available technical and risk-management guidance, including:

- [NIST AI Risk Management Framework](https://www.nist.gov/itl/ai-risk-management-framework)
- [NIST Generative AI Profile (AI 600-1)](https://doi.org/10.6028/NIST.AI.600-1)
- [OpenAI evaluation best practices](https://developers.openai.com/api/docs/guides/evaluation-best-practices)
- [Anthropic: Building effective agents](https://www.anthropic.com/research/building-effective-agents)
- [Google Cloud Gen AI evaluation](https://docs.cloud.google.com/gemini/platform/models/evaluation)
- [Google Cloud agent evaluation](https://docs.cloud.google.com/gemini/platform/optimize/evaluation/agent-evaluation)

These sources evolve. Check current provider documentation and applicable organisational policies before using a specific technique or control. The material here is not legal, regulatory, model validation or security advice.
