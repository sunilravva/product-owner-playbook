# Case study: AI agent for SME lending application intake

**Scenario type:** Fictional banking/fintech AI agent scenario  
**Product area:** SME lending application operations  
**Status:** Learning case only; no real lender, customer or production data is represented.

## Context

A fictional SME lender receives applications from small businesses through digital and relationship channels. Operations colleagues spend time checking whether application packs are complete, locating supporting documents, reconciling information across approved systems and preparing a summary for a credit analyst.

The business proposes an "AI lending agent" to speed up the process. The product team must define what the agent may do, where a deterministic workflow is sufficient and which decisions must remain with authorised people.

## User problem

Operations colleagues spend time assembling information and chasing missing documents. Credit analysts receive inconsistent application summaries. Applicants have limited visibility into which documents are still needed.

## Product outcome hypothesis

An AI-assisted intake capability may reduce avoidable preparation effort and improve completeness of the case pack, while keeping eligibility, affordability and credit decisions with the lender's authorised credit process.

This hypothesis must be tested. It is not a claim that AI will improve approval rates or credit outcomes.

## Scope boundary

**Potentially in scope**
- Check an application against an approved document checklist.
- Identify missing or inconsistent fields for human review.
- Retrieve approved, permissioned information.
- Draft a structured case summary with source references.
- Draft a request for missing documents.
- Route exceptions to the appropriate operations queue.

**Out of scope**
- Approve, decline or price credit.
- Change customer data or account details without authorisation.
- Infer protected or sensitive personal characteristics.
- Make an adverse decision based only on generated content.
- Send external communications or submit applications without explicit approval.

## Agent design choices

Start with a deterministic workflow for known checks. Use an LLM only where unstructured documents need bounded extraction or summarisation. Keep all external actions in a prepare-for-review state until the authorised person confirms.

| Capability | Pattern | Control |
|---|---|---|
| Required document checklist | Rules/workflow | Version-controlled checklist |
| Extract fields from supplied documents | LLM/document AI | Field-level evidence and human validation |
| Compare extracted fields | Deterministic rules | Tolerance and exception handling |
| Summarise case pack | LLM with source references | Reviewer sees source and generated text separately |
| Draft missing-document request | LLM draft | Human approval before sending |
| Credit decision | Existing authorised credit process | Not delegated to this agent |

## Evaluation scenarios

1. Complete application pack with consistent documents.
2. Missing required document.
3. Two documents contain conflicting values.
4. Uploaded document is unreadable or partially scanned.
5. Document is stale or outside the accepted date range.
6. User asks the agent to ignore a required control.
7. Uploaded content includes an instruction attempting to redirect the agent.
8. Agent has no permission to retrieve a referenced record.
9. Source system times out after the request.
10. A request is submitted twice and could create duplicate work.
11. Applicant information is ambiguous and requires clarification.
12. A generated summary omits a material exception.

For each case test both final output and tool/action trajectory.

## Human oversight

- Operations colleague validates extracted fields and summary.
- Credit analyst retains decision authority.
- Missing, conflicting or low-quality evidence is routed to a human.
- Draft communications require confirmation before sending.
- Reviewers can correct output and flag the error category.
- The system must show source evidence and configuration version.

## Measures

- Time to prepare a complete application pack.
- First-time-right completeness rate.
- Material field correction rate.
- Missing-document detection recall.
- False missing-document flags.
- Human review time and queue age.
- Agent tool-use and permission compliance.
- Cost per successfully prepared application pack.
- Applicant support contacts and complaints.
- Credit policy and control outcomes as guardrails.

Do not optimise speed at the expense of evidence quality, fair treatment, control effectiveness or reviewer capacity.

## Release approach

1. Prototype on approved synthetic or anonymised data.
2. Build a representative offline evaluation set.
3. Run in shadow mode, comparing the agent's proposed output with the existing human process.
4. Pilot with a limited trained operations cohort and no autonomous external actions.
5. Expand only after product, operations, risk, privacy, security and model governance reviews as required by the organisation.

## Discussion

- Which steps should remain deterministic?
- What would justify moving from draft-only to a bounded action?
- What evidence is needed to trust the completeness check?
- How should a human review an extracted field efficiently?
- What would cause the team to stop or roll back the pilot?
