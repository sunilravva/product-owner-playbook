# AI Product Release Gates

Use evidence-based stage gates. The criteria below are a starting model; adjust them to the consequence of failure, sector and organisational policy.

| Gate | Product stage | Minimum evidence | Decision |
|---|---|---|---|
| G0: Opportunity | Problem discovery | User problem, baseline, alternatives, AI-specific value hypothesis, data legitimacy questions | Explore / stop |
| G1: Feasibility | Technical discovery | System pattern, data access, prototype task fit, architecture/security review path, initial cost | Prototype / redesign |
| G2: Product definition | Before build commitment | AI PRD, intended/prohibited use, failure taxonomy, user controls, NFRs and ownership | Build / narrow scope |
| G3: Evaluation readiness | Before pilot consideration | Versioned evaluation dataset, baseline, rubrics, critical test cases, thresholds, traceability | Test / remediate |
| G4: Controlled pilot | Limited user exposure | Privacy/security/risk reviews as required, human oversight, pilot limits, monitoring, incident and rollback plans | Pilot / stop |
| G5: Production | Wider release | Pilot outcomes, unresolved risk disposition, operational readiness, unit economics, user support and change control | Scale / hold |
| G6: Live product review | Ongoing | Quality, safety, task success, adoption, cost, latency, drift and incident trends | Continue / improve / restrict / retire |

## Gate questions

### G0: Opportunity
- Is the problem evidenced?
- What is the best non-AI alternative?
- Why might AI create additional value?
- Who bears the cost of an error?

### G1: Feasibility
- Is data available and permitted for the intended use?
- Can the output/action be evaluated?
- Is the system pattern proportionate?
- Is there an acceptable fallback?

### G2: Product definition
- Are intended use, boundaries and failure modes explicit?
- Does the user know when AI is involved?
- Are uncertainty, abstention and human review defined?
- Are operational and non-functional requirements testable?

### G3: Evaluation
- Are cases representative of the intended workflow?
- Are critical failures separately reported?
- Are graders calibrated and limitations recorded?
- Are model, prompt, data and tool versions recorded?

### G4: Pilot
- Is exposure limited and reversible?
- Are human reviewers trained and staffed?
- Are stop conditions and escalation owners known?
- Is user feedback captured safely?

### G5: Production
- Are task outcomes and economics acceptable?
- Is service ownership clear?
- Are change, incident and provider-exit processes in place?
- Are accepted residual risks documented by authorised owners?

## Hard-stop principles

Do not proceed where:
- Data use is not authorised or required privacy/security review is unresolved.
- A critical unsafe action or exposure has no effective control.
- The team cannot evaluate material failure modes.
- No accountable operational owner or incident route exists.
- The product cannot be contained or safely reverted for the intended risk level.

A product team should not self-authorise legal, regulatory, privacy, security or model-risk approvals outside its mandate.
