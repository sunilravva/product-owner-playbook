# Case study: Financial crime alert review assistant

**Scenario type:** Fictional financial services AI product scenario  
**Product area:** Analyst workflow support

## Context

A fictional financial institution wants to explore an AI assistant that helps analysts review alerts by summarising approved case information, retrieving relevant internal guidance and highlighting missing evidence. The assistant is not intended to decide whether activity is suspicious, close alerts automatically or replace analyst judgement.

## Users and stakeholders

- Financial crime operations analysts.
- Team leaders and quality assurance reviewers.
- Model risk, compliance, legal, privacy and information security specialists.
- Data owners, platform engineers and AI engineering teams.

## Problem to investigate

Can an assistant reduce avoidable navigation and documentation effort while preserving analyst accountability, evidence traceability, consistency and appropriate control outcomes?

## Product boundaries

The initial concept is limited to:
- Summarising information the analyst is authorised to access.
- Linking back to underlying source records.
- Highlighting missing or contradictory information for human review.
- Retrieving approved procedures and guidance.
- Drafting structured notes for analyst validation.

Out of scope for this learning scenario:
- Autonomous case closure or filing decisions.
- Unsupervised risk ratings that trigger customer action.
- Circumventing access controls or monitoring.
- Replacing required quality assurance or escalation.

## Product requirements to explore

- Role-based access and data minimisation.
- Source citations and record-level traceability.
- Clear distinction between source facts and generated interpretation.
- Confidence and uncertainty communication.
- Abstention when evidence is missing or contradictory.
- Feedback and correction capture.
- Human review before any case note is committed.
- Monitoring for quality, drift, latency, cost and misuse.
- Fallback to existing approved workflow if the assistant is unavailable.

## Evaluation plan

Construct an approved, representative and appropriately anonymised evaluation set. Assess:
- Factual consistency with source records.
- Citation correctness and completeness.
- Omission of material information.
- Unsupported inference and hallucination.
- Handling of conflicting or missing information.
- Analyst usefulness and correction effort.
- Performance across relevant case types and user groups.

Do not use a single generic accuracy score as the release decision. Define severity-weighted thresholds, human review and escalation before any pilot.

## Measures and guardrails

- Time spent navigating and compiling evidence.
- Analyst-reported usefulness.
- Rate of summaries requiring material correction.
- Unsupported statement rate.
- Citation coverage and correctness.
- Quality assurance findings.
- Privacy/security incidents and inappropriate data exposure.
- Human override and abstention rates.

## Expected artefacts

AI opportunity assessment, user journey, PRD, evaluation plan, risk/control map, human oversight model and pilot decision memo.

## Discussion question

What minimum evidence would you require before moving from an internal analyst-assist prototype to a controlled pilot?
