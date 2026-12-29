# AI product management prompts

This file contains a short entry point for AI feature discovery. For advanced AI product work, use the dedicated **[AI Product Management Playbook](../ai-product-management/README.md)**, which includes system-pattern decisions, evaluation engineering, agent design, RAG, human oversight, trust/governance, unit economics, observability, release gates, templates and labs.

## Start with these six prompts

## 1. AI opportunity assessment

> Assess whether [problem] is a suitable AI use case. Compare AI with rules, workflow change, search, analytics or conventional software. Evaluate user value, feasibility, data availability, error cost, explainability, privacy, security, human oversight, operational cost and fallback. Identify where AI should not be used.

## 2. AI product requirements

> Draft requirements for an AI-enabled capability [use case]. Include user problem, intended behaviour, unacceptable behaviour, input/output boundaries, quality dimensions, latency/cost, data handling, user controls, human review, fallback, monitoring, evaluation and incident handling. Separate model behaviour from product experience.

## 3. Evaluation plan

> Design an evaluation plan for [AI feature]. Define representative test sets, task-specific success criteria, quality dimensions, failure categories, edge cases, adversarial tests, human evaluation, regression testing and release thresholds. Address data leakage and representativeness. Do not propose a single generic accuracy metric without justification.

## 4. AI risk assessment

> Identify risks for [AI product/use case], including privacy, security, bias, harmful output, hallucination, IP, explainability, misuse, over-reliance, drift, vendor dependency and cost. Propose proportionate controls, monitoring, escalation and human accountability. Refer decisions requiring legal, privacy, security or risk expertise.

## 5. AI feature discovery

> Plan discovery for [AI feature idea]. Identify user need, current workflow, value hypothesis, trust requirements and failure tolerance. Propose a non-AI baseline and experiments that test whether AI materially improves the outcome.

## 6. Model/vendor comparison

> Build a decision matrix for [candidate models/vendors] using supplied evidence. Compare task performance, latency, cost, context limits, data use, security, availability, portability, monitoring and support. State unknowns and due diligence required; do not assume vendor claims are independently validated.


## Advanced copy-ready prompt library

The [Advanced AI Product Management Prompt Library](../ai-product-management/PROMPT-LIBRARY.md) contains 22 detailed prompts for:
- AI opportunity challenge and non-AI alternatives.
- AI value hypotheses and metric trees.
- Data readiness and rights assessment.
- System-pattern selection.
- AI PRD completeness and failure taxonomies.
- Evaluation dataset design and grader calibration.
- Agent autonomy, tool boundaries and trajectory testing.
- RAG product quality.
- Human-in-the-loop design.
- Risk/control mapping.
- Model/vendor bake-offs.
- Unit economics and production monitoring.
- Model changes, pilots, incidents and product exit.

## Working templates and labs

- [AI Product Canvas](../ai-product-management/templates/AI-PRODUCT-CANVAS.md)
- [AI PRD](../ai-product-management/templates/AI-PRD-TEMPLATE.md)
- [Evaluation Plan](../ai-product-management/templates/AI-EVALUATION-PLAN.md)
- [Agent Design Specification](../ai-product-management/templates/AGENT-DESIGN-SPEC.md)
- [AI Product Evaluation Lab](../ai-product-management/labs/AI-PRODUCT-EVALUATION-LAB.md)
- [Agent Product Design Lab](../ai-product-management/labs/AGENT-PRODUCT-DESIGN-LAB.md)
