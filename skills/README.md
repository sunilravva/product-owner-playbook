# Portable product skills

This folder contains reusable role instructions that can be adapted to multiple AI assistants. They are intentionally tool-neutral and avoid provider-specific APIs.

## Included skills

Claude Code-ready copies of these core skills are also available under [`.claude/skills/`](../.claude/skills/).

- [Product Owner skill](product-owner/SKILL.md)
- [Product Manager skill](product-manager/SKILL.md)
- [Product Discovery skill](product-discovery/SKILL.md)
- [Backlog Refinement skill](backlog-refinement/SKILL.md)
- [Product Analytics skill](product-analytics/SKILL.md)
- [API and Data Product skill](platform-data-product/SKILL.md)
- [AI Product Management skill](ai-product-management/SKILL.md)

## How to use

Copy the relevant skill folder into your assistant's supported skills or project-instructions location. If the tool does not support persistent skills, paste the skill into the conversation before the task. Platform setup notes are in [integrations](../integrations/README.md).

These are human-reviewed instruction files, not executable agents. Tool-specific workflows and availability can change, so check the platform's current documentation.

The advanced [AI Product Management Playbook](../ai-product-management/README.md) contains lifecycle guidance, templates, evaluation labs and release gates.
