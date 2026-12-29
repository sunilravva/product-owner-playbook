# AI Product Observability and Operations

A production AI product needs more than uptime monitoring. Teams need to understand which tasks are failing, why outputs are being corrected, what tools were called, which configuration was active and what the impact was.

## 1. Observe the whole product path

For each task, where appropriate and lawful, capture:
- Product request and task category.
- Model/provider and version.
- Prompt/configuration version.
- Retrieval source IDs and index version.
- Tool names, validated arguments and outcomes.
- Evaluation or policy checks triggered.
- Latency by step and end-to-end.
- Token/resource usage and cost.
- Final task status, escalation and user correction.
- Incident and trace correlation identifiers.

Apply data minimisation, redaction, access control and retention policy. Do not log secrets or unnecessary personal data.

## 2. Operational metric groups

| Group | Example indicators |
|---|---|
| Service | Availability, timeout, rate-limit and dependency error |
| Performance | p50/p95/p99 latency, queue time, time per step |
| Model/product quality | Task success, evaluator results, correction and abstention rates |
| Retrieval | Retrieval hit, stale source, citation issue, permission failure |
| Agent behaviour | Tool error, invalid arguments, repeated steps, step-limit stop |
| Safety | Policy block, unsafe action attempt, privacy/security incident |
| Human operations | Review queue size, age, rework and escalation |
| Economics | Cost per task, token usage, tool cost and retry spend |

Metrics should be segmented by task category and consequence. Do not expose sensitive content in dashboards or logs.

## 3. Detect quality change

- Re-run offline evaluation after model, prompt, retrieval, data or tool changes.
- Sample production traces for expert review under approved privacy controls.
- Monitor shifts in task mix, input length, languages and user segments.
- Track correction patterns and new failure categories.
- Compare live behaviour with the validated operating envelope.
- Maintain thresholds and escalation ownership.

## 4. Incident classification

Examples:
- Wrong or unsupported output.
- Missing or incorrect citation.
- Sensitive data exposure.
- Unauthorised or unintended tool action.
- Agent loop or runaway spend.
- Retrieval index stale or permission leak.
- Provider outage, latency spike or version change.
- Material performance disparity across users or tasks.

## 5. Incident response

1. Protect users and contain the impact.
2. Disable affected action/tool or route to a safe fallback if needed.
3. Preserve permitted traces and configuration versions.
4. Determine affected tasks, users and time window.
5. Notify accountable product, engineering and risk owners.
6. Investigate system, data, model, prompt, retrieval and operational causes.
7. Correct and validate with regression evaluation.
8. Communicate and document according to organisational policy.
9. Add the failure to the evaluation suite.
10. Review whether release gates or controls need strengthening.

## 6. Change management

Treat these as potentially material changes:
- Model/provider version.
- System or task prompt.
- Retrieval corpus, chunking, embeddings or ranking.
- Tool schema, permissions and orchestration.
- Safety policy or content filters.
- User population and task scope.

Classify change impact, run relevant regression suites, approve rollout and retain a rollback or fallback option.
