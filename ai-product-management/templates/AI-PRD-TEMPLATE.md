# AI Product Requirements Document (AI PRD)

This template covers the full AI-enabled product experience, not only a prompt or model call.

## Document control
- Product / capability:
- Product owner:
- Technical owner:
- Model / data / platform owners:
- Version and date:
- Decision required:

## 1. User problem and intended outcome
- Target user and context:
- Job to be done:
- Evidence:
- Existing workflow and non-AI baseline:
- Customer and business outcome:
- Measures and guardrails:

## 2. Intended use and scope
- Intended uses:
- Non-intended / prohibited uses:
- User segments:
- Supported tasks / languages / modalities:
- Out-of-scope requests:
- Consequence of error:

## 3. System design assumptions
- System pattern: rules / predictive ML / LLM / RAG / workflow / agent / hybrid
- Model/provider options:
- Knowledge/data sources:
- Retrieval and context strategy:
- Tools and integrations:
- State and memory:
- Dependencies and fallback:

## 4. Behaviour specification
- Expected input:
- Expected output / format:
- Required content:
- Prohibited content or actions:
- Handling ambiguity:
- Uncertainty / confidence communication:
- Abstention conditions:
- Escalation conditions:
- User correction and feedback:

## 5. Functional requirements
| ID | Requirement | User value | Priority | Acceptance test |
|---|---|---|---|---|

## 6. AI-specific requirements
| Dimension | Requirement / target | Evaluation method | Owner |
|---|---|---|---|
| Task success | | | |
| Factual correctness | | | |
| Grounding / citations | | | |
| Completeness | | | |
| Instruction adherence | | | |
| Safety / policy adherence | | | |
| Abstention / escalation | | | |
| Robustness | | | |
| Tool/action correctness | | | |
| User correction | | | |

## 7. Data and knowledge
- Source authority and provenance:
- Data permissions and purpose:
- PII / sensitive data:
- Retention / deletion:
- Freshness / indexing:
- Access enforcement:
- Data quality and known gaps:

## 8. Human oversight and control
- Human approval points:
- Actions requiring confirmation:
- Reviewer evidence and context:
- Override and appeal:
- Separation of duties:
- Audit records:
- Stop / kill switch:

## 9. Non-functional requirements
- Latency p50 / p95 / p99:
- Availability / recovery:
- Throughput / rate limits:
- Security / privacy:
- Accessibility:
- Observability:
- Reliability / failure handling:
- Cost limits:

## 10. Evaluation and release
- Evaluation dataset and version:
- Baseline model/system:
- Evaluation dimensions:
- Grading methods:
- Critical failure thresholds:
- Regression plan:
- Pilot population / limits:
- Rollback / fallback criteria:

## 11. Risks and dependencies
| Risk / dependency | Consequence | Preventive control | Detective control | Recovery | Owner |
|---|---|---|---|---|---|

## 12. Operating model
- Live monitoring:
- Incident categories:
- Support / escalation:
- Model / prompt / corpus change process:
- Provider exit / migration:
- Review cadence:

## 13. Decisions and open questions
| Item | Decision owner | Due / review | Status |
|---|---|---|---|
