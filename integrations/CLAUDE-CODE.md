# Claude Code setup

Claude Code supports project- and user-level instruction patterns. Its feature set and paths can evolve, so check Anthropic's latest documentation before standardising team setup.

## Use a playbook skill

1. Clone or download this repository.
2. Choose a skill under `skills/`.
3. Copy its folder into your project's `.claude/skills/` directory (or the appropriate user-level skills directory for your installation).
4. Keep the `SKILL.md` file and its frontmatter intact.
5. Open Claude Code in the relevant project and test with a small task.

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
