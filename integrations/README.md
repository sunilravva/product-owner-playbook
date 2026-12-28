# Using the playbook with AI assistants

The prompts, role agents and skills are tool-neutral. The platform notes below are lightweight setup patterns, not a guarantee of feature availability in every account or editor version.

## Claude Code

- Use the portable skill folders in `skills/` as source material.
- Copy the desired skill folder into your project or user-level `.claude/skills/` directory, retaining the `SKILL.md` file.
- Copy a role prompt from `agents/` into the task context when you need a broader role.
- Start with [Claude Code setup notes](CLAUDE-CODE.md).

## Cursor

- Use a focused rule file from `.cursor/rules/` or create one based on the provided example.
- Keep always-on rules concise. Reference the playbook for detailed prompts and templates.
- Start with [Cursor setup notes](CURSOR.md).

## ChatGPT

- Use the [Project instructions starter](chatgpt/PROJECT-INSTRUCTIONS.md) as a baseline for a ChatGPT Project or assistant configuration.
- Open the relevant prompt or agent file and paste it into the conversation for a one-off task.
- Attach only approved, non-sensitive reference material.
- Start with [ChatGPT setup notes](CHATGPT.md).

## GitHub Copilot

Use the repository-level [Copilot instructions](../.github/copilot-instructions.md) as a baseline for product work inside this repository. See [Copilot setup notes](COPILOT.md).

## Other assistants

The skills are plain Markdown. Adapt them for Gemini, Copilot, Codex or another tool that supports persistent instructions or reusable skill files. Confirm the current platform's supported directory and syntax.

## Important

A prompt or skill does not grant access to your Jira, Confluence, data warehouse, Slack, source code or other systems. Connectors and permissions must be configured separately, and all outputs must be reviewed by accountable people.
