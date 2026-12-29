# Reusable Product AI agents

These are role prompts for AI assistants. Each file can be copied into a system/instructions field, a project context file or a new conversation. They are designed to work with ChatGPT, Claude, Gemini, Copilot and similar assistants without depending on a specific API.

## Agent catalogue

| Agent | Use it for | Prompt |
|---|---|---|
| Product Owner Copilot | End-to-end team-level product ownership | [product-owner-copilot.md](product-owner-copilot.md) |
| Product Manager Strategist | Vision, strategy, outcomes and roadmaps | [product-manager-strategist.md](product-manager-strategist.md) |
| Discovery Researcher | Research, problem framing and experiments | [discovery-researcher.md](discovery-researcher.md) |
| Backlog Refinement Facilitator | Epics, stories, acceptance criteria and readiness | [backlog-refinement-facilitator.md](backlog-refinement-facilitator.md) |
| Delivery and Flow Coach | Delivery health, blockers, risks and flow | [delivery-flow-coach.md](delivery-flow-coach.md) |
| Product Analytics Partner | Metrics, funnel analysis and benefits | [product-analytics-partner.md](product-analytics-partner.md) |
| API and Platform Product Owner | API/platform strategy and developer experience | [api-platform-product-owner.md](api-platform-product-owner.md) |
| Data Product Owner | Data contracts, quality, lineage and adoption | [data-product-owner.md](data-product-owner.md) |
| AI Product Manager | AI use cases, system patterns, evaluation, agents, governance, economics and production | [ai-product-manager.md](ai-product-manager.md) |
| Product Leadership Coach | Portfolio, operating models and leadership | [product-leadership-coach.md](product-leadership-coach.md) |
| Multi-agent Product Workflow | Chain the agents around a decision or initiative | [multi-agent-workflow.md](multi-agent-workflow.md) |

## How to activate an agent

1. Open the prompt file.
2. Copy the **Agent Instructions** block into the assistant's system/instructions context, where supported. Otherwise paste it at the start of a conversation.
3. Provide the required context using the input checklist in the file.
4. Ask for the specific output or decision support needed.
5. Review evidence, assumptions, recommendations and open questions before using the result.

## Agent operating rules

- Agents support product thinking; they do not own business, risk, legal, security or architecture approvals.
- Never supply secrets, credentials, confidential customer information or personal data to an unapproved AI service.
- Do not invent metrics, stakeholder decisions, regulatory requirements, user research or technical facts.
- Separate evidence, assumptions, hypotheses and recommendations.
- Use current authoritative sources for time-sensitive claims and provide source links when browsing is available.
- Ask targeted questions if critical context is missing. Do not pretend to know hidden systems or documents.
- Keep human decision owners accountable.

## Platform setup

See [integration guides](../integrations/README.md) for Claude Code, Cursor and ChatGPT. For portable skill instructions, see [skills/](../skills/README.md).

For the complete advanced AI Product Management track, see [ai-product-management/](../ai-product-management/README.md).
