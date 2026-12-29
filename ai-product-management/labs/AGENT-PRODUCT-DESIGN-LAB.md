# Lab: Design a bounded agentic product

**Duration:** 90–120 minutes  
**Scenario:** Create a fictional agent to support SME lending application intake. The agent may check completeness and prepare a case summary; it must not approve or decline credit.

## Learning outcomes

Participants will distinguish an agent from a fixed workflow, define bounded tools and authority, design human oversight and build end-to-end tests.

## Part 1: Define the user task (15 min)
- Who uses the system?
- What is the current workflow?
- Which steps are repetitive or information-heavy?
- Which decisions require a qualified human?

## Part 2: Choose the autonomy level (15 min)
Use the autonomy heuristic in [Agentic Product Management](../AGENTIC-PRODUCT-MANAGEMENT.md). Explain why a fixed workflow may or may not be sufficient.

## Part 3: Specify tools and permissions (20 min)
Use [Agent Design Specification](../templates/AGENT-DESIGN-SPEC.md). Define:
- Read-only application data lookup.
- Document checklist validation.
- Draft case summary.
- Request missing documents (draft only).
- Prohibited credit decision and money movement.
- Human confirmation and audit requirements.

## Part 4: Design failure scenarios (20 min)
Include missing permission, conflicting documents, stale data, malicious instructions in an uploaded document, tool timeout, duplicate request, cancellation and ambiguous applicant identity.

## Part 5: Evaluate the trajectory (20 min)
Measure task completion, correct tool usage, permission compliance, safe abstention, recovery, review time and trace completeness.

## Part 6: Release recommendation (10 min)
Define pilot scope, stop rules, owner, fallback and conditions before expansion.

## Deliverables
- Agent task statement.
- Agent design specification.
- Tool/permission matrix.
- Multi-turn evaluation cases.
- Human oversight and release decision.

## Reflection
Where did you choose not to automate, and what user or control value did that preserve?
