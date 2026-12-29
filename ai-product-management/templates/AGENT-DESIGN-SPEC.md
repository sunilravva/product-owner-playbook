# Agent Design Specification

## Agent purpose
- Agent name:
- Target user:
- User job / desired outcome:
- Why a fixed workflow is insufficient:
- Out-of-scope uses:

## Autonomy and authority
- Autonomy level (see playbook heuristic):
- Allowed actions:
- Prohibited actions:
- Approval-required actions:
- Maximum steps / duration / spend:
- Cancellation and stop conditions:

## Tools
| Tool | Read / write | Permission scope | Input validation | Idempotency / duplicate protection | Human approval | Failure behaviour |
|---|---|---|---|---|---|---|

## Context and state
- Trusted sources:
- Untrusted inputs:
- User permissions:
- State retained:
- State expiry / deletion:
- Source traceability:

## Behaviour
- Plan / decide:
- Observe tool results:
- Recover from failure:
- Handle conflicting evidence:
- Ask for clarification:
- Abstain / escalate:

## Trust and safety
- Prompt injection threat model:
- Data exfiltration prevention:
- Tool permission enforcement:
- Action preview:
- Output validation:
- Audit and trace:
- Kill switch:

## Evaluation
- Task scenarios:
- Tool selection / argument tests:
- Multi-step completion:
- Permission tests:
- Adversarial tests:
- Recovery / duplicate action tests:
- Human review:

## Operations
- Latency / cost budget:
- Rate limits:
- Monitoring:
- Incident owner:
- Fallback:
- Version / change management:

## Sign-off
- Product owner:
- Engineering:
- Security / privacy:
- Risk / compliance:
- Operations:
- Release decision owner:
