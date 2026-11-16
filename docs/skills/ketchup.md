# ketchup

[zstack docs](../README.md)

## What it does

The agent tells you what changed in the chat since your last message. It shows the changes in tables and pictures with [napkin](napkin.md). Then it lists each call that waits on you.

- A call is a step that only you can take, such as a merge, an approval, or a choice.
- For each call, the agent gives its pick, the evidence, and the risk.
- The agent checks the current state of each PR, CI run, and agent. It writes "not checked" when it cannot check one.
- The agent only reads. It does not change files, start jobs, or post messages.

## When to use it

You start it. The agent does not start it.

Use it when you come back to a long chat and want to know what waits on you.

## Use

Type the skill name in the chat that you want to catch up on.

| Tool | Type |
| --- | --- |
| Cursor | `/ketchup` |
| Claude Code | `/zstack:ketchup` |
| Codex | `$zstack:ketchup` |

## It works if

- The first sentence tells you what waits on you, or that nothing does.
- The table has one row for each thing you asked for, with its current state.
- Each call shows a pick, the evidence, and the risk.
- The agent changes nothing in that turn.

## Builds on

- [napkin](napkin.md)
