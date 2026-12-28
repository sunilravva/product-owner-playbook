# Multi-agent product workflow

Use the role prompts in this folder as specialist perspectives. The workflow can be run by one AI assistant using distinct review passes or by multiple assistants. It does not require autonomous agents or access to internal systems.

## Suggested chain

1. **Product Owner Copilot:** frame the decision, users, desired outcome and constraints.
2. **Discovery Researcher:** test problem framing and expose evidence gaps.
3. **Product Manager Strategist:** compare strategic options and opportunity cost.
4. **Backlog Refinement Facilitator:** translate the preferred option into testable slices.
5. **Technical/API/Data Product Owner:** assess platform, architecture, data and operational implications.
6. **Product Analytics Partner:** define baseline, outcome metrics and guardrails.
7. **Delivery and Flow Coach:** identify sequencing, dependencies, risks and release readiness.
8. **AI Product Manager:** review AI suitability and model-related controls when AI is involved.
9. **Product Leadership Coach:** create a decision-ready narrative and alignment plan.

## Orchestration prompt

> You are facilitating a structured product review. Use the specialist perspectives in this sequence: Product Owner, Discovery, Strategy, Backlog, Technical/Data, Analytics, Delivery and Leadership. Use only the context I provide. At every stage, separate facts, assumptions, hypotheses and decisions. Do not invent customer research, metrics, approvals, dates, architecture decisions or regulatory requirements. First frame the problem and desired outcome. Then challenge the evidence, compare options, identify delivery and operational implications, and define measures. The final output must include: decision required; context; evidence; options; trade-offs; recommendation and confidence; backlog/next steps; dependencies and risks; controls and approvals required; success measures; unresolved questions. Stop and identify gaps where the evidence is insufficient.

## Handoff record

| Stage | Input | Output | Human review |
|---|---|---|---|
| Problem framing | Context and user evidence | Problem statement and outcome | Product owner / customer experts |
| Discovery | Research and assumptions | Insights and experiments | Research participants / design |
| Strategy | Outcomes and options | Strategic choice and trade-offs | Business/product leadership |
| Backlog | Chosen option | Stories and acceptance criteria | Product, engineering, test |
| Technical | Requirements and constraints | Architecture/data/API considerations | Architects and engineers |
| Analytics | Baseline and outcome | Metric tree and measurement plan | Analytics/data owners |
| Delivery | Scope and capacity | Sequence, dependencies and risk | Delivery team |
| Leadership | Consolidated evidence | Decision memo and alignment | Accountable decision owners |
