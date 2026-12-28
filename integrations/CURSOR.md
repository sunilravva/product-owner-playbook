# Cursor setup

Cursor supports project rules and reusable context. Exact UI labels and rule configuration can change; check Cursor's current documentation.

## Use a project rule

1. Clone or download this repository.
2. Copy `.cursor/rules/product-owner-playbook.mdc` into your target project's `.cursor/rules/` folder.
3. Edit its scope and file globs to suit your codebase.
4. Keep the rule focused. Reference specific playbook prompts when a task needs a detailed workflow.
5. Test the rule on a non-sensitive example before team-wide adoption.

## Use a prompt or agent

Open a prompt under `prompts/` or a role prompt under `agents/`, copy the relevant block and use it in Cursor chat. For deeper product work, give the assistant a concise context packet and request a critique pass.

## References

- [Cursor documentation](https://docs.cursor.com/)
