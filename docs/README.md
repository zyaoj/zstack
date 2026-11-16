# Work on a task

[Back to zstack](../README.md)

Use each skill when it helps. This example follows a dark mode change from the first request to a later catch-up.

The prompts below use Cursor syntax. See the [README](../README.md#use) for Claude Code and Codex prefixes.

## Agree on the change

Before the agent edits your blog, check that it understands the task.

```text
/capiche add a dark mode toggle to my blog
```

The agent says the goal in its own words and names the smallest change. It does not edit files or run commands.
Correct any misunderstanding. When the goal fits, tell the agent to start work.

## Inspect the result

Ask for a picture when it would make the change easier to understand.

```text
/napkin show how the toggle changes and saves the theme
```

The agent picks a table or diagram that the tool can show.
Cursor can use its built-in visualization skill. Codex can show small Mermaid diagrams. Claude Code uses text diagrams.

For a file you can keep or edit, add `as Excalidraw` to the request.
Open the `.excalidraw` file at [excalidraw.com](https://excalidraw.com), in the Excalidraw extension for Cursor or VS Code, or in Obsidian's Excalidraw plugin.

## Return to the task

When you come back to the same chat, ask what changed and what needs your decision.

```text
/ketchup
```

The agent summarizes progress since your last message and checks the current state where it can.
It lists decisions waiting on you, with a recommendation, evidence, and risk for each one.
It only reads in this turn. It marks anything it cannot check as "not checked".
