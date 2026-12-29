# Claude Code setup

Claude Code supports project- and user-level instruction patterns. Its feature set and paths can evolve, so check Anthropic's latest documentation before standardising team setup.

## Ready-to-use skills in this repository

Seven Claude Code-compatible skills are already included under `.claude/skills/`: Product Owner, Product Manager, Product Discovery, Backlog Refinement, Product Analytics, Platform/Data Product, and AI Product Management.

1. Clone or download this repository.
2. Copy the desired skill folder from `.claude/skills/` into the corresponding `.claude/skills/` directory in your project (or your supported user-level skills directory).
3. Keep the `SKILL.md` file and its frontmatter intact.
4. Open Claude Code in the relevant project and test with a small task.

Example project structure:

```text
your-project/
└── .claude/
    └── skills/
        └── product-owner/
            └── SKILL.md
```

## Use an agent prompt

Copy the Agent Instructions section from a file under `agents/` into the conversation or your supported agent configuration. Keep sensitive project context out of prompts unless the environment is approved for it.

## References

- [Claude Code documentation](https://docs.anthropic.com/en/docs/claude-code/overview)
- [Claude prompting guide](https://docs.anthropic.com/en/docs/build-with-claude/prompt-engineering/overview)
