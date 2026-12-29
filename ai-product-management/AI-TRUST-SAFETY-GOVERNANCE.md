# AI Trust, Safety and Governance for Product Managers

Product governance should be integrated into opportunity selection, design, evaluation, release and live operations. This guide is a product-management checklist, not a legal or regulatory interpretation.

## 1. Map intended use and foreseeable misuse

Document:
- Intended users, tasks and deployment context.
- Decisions or actions the product influences.
- Prohibited or out-of-scope uses.
- User groups who may be disproportionately affected.
- Error consequences and reversibility.
- Reasonably foreseeable misuse, automation bias and prompt injection.
- External dependencies and downstream integrations.

## 2. Risk areas to assess

| Risk area | Product questions |
|---|---|
| Accuracy and reliability | Can errors be detected, corrected and contained? |
| Privacy and data protection | What personal data enters, is retained, shared or logged? |
| Security | Can prompts, retrieved sources or tools expose data or trigger unsafe action? |
| Bias and fairness | Do quality or error rates differ across relevant users or contexts? |
| Explainability and transparency | Can users understand the system's role, limitations and evidence? |
| Human oversight | Who can challenge, override, escalate and stop the process? |
| Intellectual property | What rights and provenance apply to inputs, outputs and training data? |
| Safety and misuse | Can the system enable harmful or prohibited activity? |
| Resilience | What happens when a provider, index, tool or model is unavailable? |
| Supplier and model risk | What changes can a provider make, and how can the product exit? |
| Cost and sustainability | Can usage spikes, retries or agent loops create uncontrolled cost? |
| Records and audit | Can relevant decisions, configuration and actions be reconstructed? |

## 3. Convert risks into product controls

For each risk identify:
- Threat or failure scenario.
- Affected users and business process.
- Likelihood and impact rationale.
- Preventive control.
- Detective control.
- Recovery or containment control.
- Evidence required to demonstrate control operation.
- Accountable owner and review frequency.

Prompt wording is not a sufficient security boundary. Enforce permissions, data access and action policies in the underlying services.

## 4. AI governance by lifecycle stage

| Stage | Governance expectation |
|---|---|
| Opportunity | Intended use, impact context, data legitimacy and alternatives |
| Design | Risk analysis, user transparency, permissions and human oversight |
| Development | Dataset provenance, evaluation, security testing and traceability |
| Pilot | Bounded exposure, monitoring, incident route and explicit approval |
| Production | Ongoing monitoring, change control, audit and issue management |
| Retirement | Data handling, model/service exit, user communication and records |

## 5. Governance questions for product leaders

- Who is accountable for the deployed AI capability?
- Which specialist functions must review or approve it?
- What is the decision authority at each release gate?
- How are material model, prompt, data or tool changes assessed?
- What incidents require suspension, rollback or customer communication?
- How are user complaints and contested outputs handled?
- How are third-party model and data dependencies monitored?
- What evidence is retained for audit and assurance?

## 6. Reference frameworks

- [NIST AI Risk Management Framework](https://www.nist.gov/itl/ai-risk-management-framework)
- [NIST Generative AI Profile, AI 600-1](https://doi.org/10.6028/NIST.AI.600-1)

Use applicable sector requirements and internal policy. Framework alignment does not itself prove legal compliance or control effectiveness.
