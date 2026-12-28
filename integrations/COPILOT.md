# GitHub Copilot and other code assistants

Use the product instructions in [AGENTS.md](../AGENTS.md) as the baseline for repository-aware assistance. For tools that support repository-specific instructions, place or adapt the content in the tool's documented instructions file.

The prompt and skill files remain tool-neutral. Use a task-specific prompt from `prompts/` or a role prompt from `agents/` when deeper product reasoning is needed.

Do not assume the assistant can access external documents, Jira, source systems or internal data unless those sources are explicitly connected and authorised.
