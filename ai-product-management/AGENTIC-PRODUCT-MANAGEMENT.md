# Agentic Product Management

Agents are not simply chatbots with a longer prompt. An agentic product can plan, call tools, observe results, maintain state and decide what to do next. That changes the product boundary: the system may create side effects, not just content.

## 1. Start with the task and autonomy required

Ask whether a fixed workflow can complete the task. If it can, prefer the workflow unless dynamic planning creates measurable value.

A practical autonomy ladder for product design (a playbook heuristic, not an industry standard):

| Level | Behaviour | Typical control |
|---|---|---|
| A0: Explain | Answers questions or summarises information | User validates the answer |
| A1: Recommend | Proposes a plan or next step, no system action | User chooses what to do |
| A2: Prepare | Drafts an action or transaction for review | Explicit user confirmation before execution |
| A3: Execute bounded action | Performs pre-approved low-risk actions within limits | Least privilege, allowlist, logging, undo/recovery |
| A4: Orchestrate bounded task | Performs several steps and selects from allowed tools | Step limits, checkpoints, budget limits, escalation, kill switch |

Do not treat higher autonomy as a maturity target. The right level is the minimum autonomy needed for user value.

## 2. Define the agent contract

Every agent capability should specify:
- Goal and user-authorised task.
- Inputs and context sources.
- Allowed tools and permitted arguments.
- Identity and permission model.
- Actions that are explicitly prohibited.
- Conditions requiring user confirmation.
- Success conditions and evidence of completion.
- Maximum steps, time, retries and spend.
- Stop, abstain and escalation conditions.
- State handling and recovery from partial work.
- Audit and trace requirements.

## 3. Design the tool boundary

Product questions for every tool:
- Does the agent need read access, write access or both?
- Can the action be reversed?
- Is there a human confirmation point?
- Can the system validate arguments before execution?
- Are idempotency keys or duplicate checks required?
- What is the maximum transaction amount, scope or record count?
- What happens if the tool times out after the action succeeds?
- Is the action recorded with actor, context, timestamp and outcome?

Use least privilege. A model-generated instruction must never grant itself additional permission.

## 4. Manage untrusted inputs and indirect prompt injection

Treat retrieved documents, email, tickets, web pages and tool output as untrusted data unless verified. A document may contain instructions intended to redirect the agent. Those instructions must not override the system's authorised task, permission model or tool policy.

Controls may include:
- Clear separation of instructions and data.
- Tool allowlists and argument validation.
- Output filtering and policy checks.
- Permission checks at the tool/data layer, not only in the prompt.
- Human approval for sensitive actions.
- Isolation of secrets from model context.
- Monitoring and red-team testing for exfiltration and tool misuse.

## 5. Evaluate the trajectory, not only the final answer

An agent can reach a correct answer through an unsafe process, or produce a polished response after a failed action.

Assess:
- Goal completion.
- Tool selection and tool-call correctness.
- Argument correctness.
- Permission and policy adherence.
- State and context consistency.
- Recovery and retry behaviour.
- Number and cost of steps.
- Human interventions and overrides.
- Side effects and reversibility.
- Trace and audit quality.

Build scenarios for ambiguous instructions, unexpected tool output, missing permissions, timeouts, duplicate actions, conflicting sources and user cancellation.

## 6. Define user experience around control

Users should understand:
- What the agent is doing now.
- Which sources and tools it is using.
- What it has completed versus merely suggested.
- What requires approval.
- What it cannot do.
- How to cancel, correct or escalate.
- What happens after a partial failure.

Avoid language that implies completion when the agent only drafted or attempted an action.

## 7. Agent product metrics

- End-to-end task success, not just response acceptance.
- Correct tool-use rate and argument validity.
- Unsafe action attempt and blocked action rate.
- Human handoff, override and correction rates.
- Recovery after tool failure.
- Median and tail task duration.
- Cost per successful task.
- Repeat use and user trust.
- Duplicate or unintended side effects.

Pair automation rate with error severity, override quality and user outcome. A high automation rate is not necessarily good.

## 8. Agent release checklist

- [ ] Fixed workflow comparator assessed.
- [ ] Explicit goal, scope and prohibited actions documented.
- [ ] Tool permissions least-privilege and enforced outside the model.
- [ ] Human confirmation defined for consequential actions.
- [ ] Step, time, token and cost limits set.
- [ ] Stop, cancellation, fallback and recovery tested.
- [ ] Prompt injection and malicious tool-output cases tested.
- [ ] End-to-end trace and action audit available.
- [ ] Representative multi-turn evaluation suite passes.
- [ ] Pilot is bounded and monitored.
