# AI Product Lifecycle: from opportunity to live product

AI product management should be treated as a lifecycle with explicit evidence gates. A successful prototype is not proof of a successful product.

## The eight stages

### 1. Frame the problem and test AI suitability
- Define the user task, pain, context and current workaround.
- Establish a non-AI baseline: workflow redesign, search, rules, conventional software or human service.
- Identify where uncertainty, language, perception, prediction or adaptation genuinely create value.
- Estimate the consequence of a wrong output or action.
- Stop where the user problem is weak, data access is not legitimate, or the error cost cannot be controlled.

**Gate:** a clear problem hypothesis, evidence plan, non-AI comparator and reason AI may be justified.

### 2. Select the system pattern
Compare deterministic workflow, predictive ML, LLM prompt, RAG, fine-tuning, tool-using workflow and agentic orchestration. Choose the least complex pattern that achieves the outcome.

**Gate:** pattern decision, architecture assumptions, data dependencies, fallback path and specialist review owners.

### 3. Define the product behaviour
Specify intended and prohibited behaviour, input boundaries, output format, uncertainty handling, abstention, user controls, accessibility, latency, cost and human handoffs. Define the full experience around the model, not only the model response.

**Gate:** product requirements, error taxonomy, non-functional requirements, user journey and acceptance criteria.

### 4. Build the evaluation system
Create representative, permissioned evaluation cases before optimising. Include normal, edge, ambiguous, adversarial and high-consequence cases. Use deterministic checks where possible, rubric-based evaluation where appropriate and calibrated human review for nuanced judgement.

**Gate:** versioned dataset, metric definitions, baseline, evaluator guidance, severity-based thresholds and known limitations.

### 5. Validate trust, safety and operational design
Threat-model the end-to-end system. For agentic capabilities, inspect every tool, permission, action boundary, retry and stopping condition. Define human approval and fallback at the point of risk.

**Gate:** risk register, controls, privacy/security review, human-oversight design, incident path and accountable owners.

### 6. Prove experience and economics
Run controlled tests with representative users and workloads. Measure task success, correction effort, adoption, trust, latency, availability and cost per successful task. Include the cost of human review, retrieval, tools, retries and exception handling.

**Gate:** evidence of user value, acceptable failure profile, viable unit economics and pilot recommendation.

### 7. Release in stages
Use internal testing, shadow mode, limited pilot, controlled expansion and general availability only where appropriate. Define cohort limits, monitoring, stop rules, rollback and communication before exposure expands.

**Gate:** release evidence, named decision owners, support readiness and rollback/containment plan.

### 8. Operate, learn and re-evaluate
Monitor actual task outcomes, user corrections, model/provider changes, prompt changes, retrieval freshness, tool failures, cost, latency and new abuse patterns. Re-run the evaluation suite after material changes. Maintain a versioned record of model, prompt, data and policy configuration.

**Gate:** ongoing service review, change controls, drift response and end-of-life/exit plan.

## Product lifecycle artefacts

| Artefact | Product question answered |
|---|---|
| AI Product Canvas | Why AI, for whom, under what boundaries and at what cost? |
| System Pattern Decision | Why prompt, RAG, predictive model, fine-tuning or agent? |
| AI PRD | What should the complete product do and not do? |
| Evaluation Plan | How will quality and failures be tested? |
| Evaluation Dataset | Which real tasks and edge cases must pass? |
| Risk and Control Register | What can go wrong and who owns the controls? |
| Agent Design Spec | What tools and actions can an agent perform? |
| Unit Economics Model | Is each successful task economically sustainable? |
| Release Readiness | What evidence permits the next stage? |
| Observability Plan | How will live product behaviour be detected and improved? |

## Product ownership versus specialist accountability

The Product Manager owns the product problem, value proposition, intended user experience, trade-offs, outcome measures and release recommendation. ML/AI engineering owns model implementation and technical performance; data teams own data engineering and controls within their mandate; security, privacy, legal, model risk and compliance specialists provide the reviews and approvals assigned by the organisation. Clear decision rights are essential: a product owner should not self-approve specialist risk decisions.
