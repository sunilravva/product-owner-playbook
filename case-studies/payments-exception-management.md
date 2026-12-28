# Case study: Payments exception management

**Scenario type:** Fictional wholesale payments / fintech scenario  
**Product area:** Payment operations workflow

## Context

A fictional payments provider processes business payments through multiple partner banks and payment rails. A proportion of payments enter exception queues due to incomplete references, beneficiary mismatches, delayed responses or reconciliation differences. Operations colleagues use multiple screens and spreadsheets to investigate cases.

A proposal suggests introducing automated case prioritisation. The problem, data quality and operational rules have not yet been fully mapped.

## Users and stakeholders

- Payment operations analysts.
- Treasury and finance teams at business customers.
- Partner-bank operations contacts.
- Product, engineering, data and platform teams.
- Fraud, compliance, risk and customer support functions.

## Problem to investigate

How can the service reduce time-to-resolution and manual effort while maintaining accurate payment status, traceability, customer communication and appropriate escalation?

## Constraints and considerations

- Payment status must not be misrepresented.
- Reconciliation evidence and audit trails must be retained.
- Duplicate processing and incorrect release decisions must be prevented.
- Partner response times and operating windows affect resolution.
- Automation should route and assist where appropriate; exceptions with material risk require authorised human decisions.

## Discovery tasks

1. Map the exception journey from detection through investigation, resolution and customer communication.
2. Segment exception types, volume, age, recurrence and customer impact.
3. Identify repeated manual lookups, rekeying and hand-offs.
4. Confirm which data sources are authoritative for status and reconciliation.
5. Separate prioritisation problems from root-cause problems.

## Candidate product options

- Better exception categorisation and reason codes.
- Unified case view with source evidence and lineage.
- Rules-based queue routing.
- Analyst assistance to summarise evidence and suggest next steps.
- Improved partner and customer status communication.
- Automated reconciliation for narrowly defined, low-risk scenarios.

## Measures

- Median and tail time-to-resolution.
- Percentage resolved without rework.
- Manual touches per case.
- Aged exception backlog.
- Incorrect status or duplicate-processing incidents.
- Customer enquiries per payment.
- Analyst override and escalation rate.

## Expected artefacts

Service blueprint, exception taxonomy, API/data requirements, prioritisation scorecard, release plan and operational metrics dashboard.

## Discussion question

Would you automate queue prioritisation, root-cause resolution or customer communication first? What evidence would decide?
