# Human-in-the-Loop Design for AI Products

Human review is a product capability. It should be designed around risk, user expertise, workload and decision rights, not added as a generic approval step.

## 1. Decide where a person must remain involved

Consider:
- Consequence and reversibility of a wrong output or action.
- Whether the user has the context and competence to review.
- Whether evidence can be inspected quickly.
- Whether a decision affects access, money, safety, rights or regulated outcomes.
- Whether the human has genuine authority to override the system.
- Whether review volume is operationally sustainable.

## 2. Select the right interaction

| Interaction | Product use |
|---|---|
| Inform | AI provides explanation or context; user decides independently |
| Recommend | AI proposes a next step; user chooses |
| Draft for approval | AI prepares content or action; user explicitly confirms |
| Review exception | AI handles bounded routine work; exceptions go to a specialist |
| Escalate by uncertainty | AI abstains when evidence or confidence is insufficient |
| Independent verification | A second control or human review validates a high-impact outcome |

The interaction should match the consequence of failure. Do not ask users to approve every low-risk suggestion if it creates fatigue, and do not hide high-risk actions behind a vague "AI may make mistakes" notice.

## 3. Design the review experience

A reviewer needs:
- Clear task context and why it was sent for review.
- The original input and source evidence.
- AI-generated result clearly distinguished from facts.
- Relevant citations, uncertainty and known limitations.
- A concise explanation of what changed or is proposed.
- Accept, edit, reject, request more evidence and escalate options where appropriate.
- A record of reviewer decision and rationale.
- A route to report recurring errors.

## 4. Avoid automation bias and rubber-stamping

- Do not make AI recommendations visually appear pre-approved.
- Show evidence and alternatives, not only a confidence score.
- Make editing and rejection practical.
- Sample accepted outputs for independent quality review.
- Monitor reviewer override and correction patterns.
- Give reviewers sufficient time, training and authority.
- Do not use high approval rates as proof of quality.

## 5. Design workload and operational capacity

Estimate:
- Cases requiring human review by type and risk tier.
- Average review time and peak demand.
- Specialist availability and queue ageing.
- Escalation and rework volume.
- Coverage for out-of-hours operations.
- What happens when a queue or system is unavailable.

If exception volume makes the human service unsustainable, the product is not operationally ready even if the model benchmark is strong.

## 6. Metrics

- Human review rate by risk and case type.
- Material correction and rejection rates.
- Override appropriateness from sampled QA.
- Review time and queue age.
- Escalation rate and outcome.
- Review workload per successful task.
- User understanding and trust.
- Missed-error rate from independent checks.

## 7. Questions for product sign-off

- Who is the accountable decision-maker?
- Which decisions must never be automated?
- What evidence does a reviewer need?
- How can the reviewer challenge the AI?
- What happens when reviewers disagree?
- How is over-reliance detected?
- Who handles exceptions and peak volume?
- How is the control tested and evidenced?
