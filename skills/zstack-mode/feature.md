# Feature

1. Agree on the goal. If the user has not confirmed one in this chat, use the [restate](../restate/SKILL.md) skill. If the goal leaves decisions open, use the [grill-with-docs](../grill-with-docs/SKILL.md) skill instead. Read the file of the skill you use first, and wait for a go.
2. Read the code the feature touches. If the area is new to you, use the [how](../how/SKILL.md) skill first, and read that file before you start. Before you write logic, sketch two shapes for the change, each with its data types, signatures, and module boundaries. Pick the shape where each piece of state has one owner and callers need to know the least. When workarounds start to repeat, redesign instead of patching.
3. Write the line that says when the feature is done, as the [prove-it](../prove-it/SKILL.md) skill says. Read that file first.
4. Build in small steps. End each step with a check that passes before you start the next one.
5. Delete what the feature makes dead, such as old code paths, flags, and docs.
6. Use the feature the way the user will, and run the check from step 3. Report what you built, the choices you made, and the decisions still open, with the check's command and output.
