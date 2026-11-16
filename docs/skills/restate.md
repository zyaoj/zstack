# restate

[zstack docs](../README.md)

## What it does

The agent writes your goal again in its own words. Then it names the smallest change that meets the goal. It does not change files or run commands in that turn.

## When to use it

You start it. The agent does not start it.

Use it before a task when you are not sure that the agent understands you.

## Use

Start a new session. Type the skill name and a task.

| Tool | Type |
| --- | --- |
| Cursor | `/restate add a dark mode toggle to my blog` |
| Claude Code | `/zstack:restate add a dark mode toggle to my blog` |
| Codex | `$zstack:restate add a dark mode toggle to my blog` |

## It works if

- The restatement shows your goal, not a different task.
- The agent changes no files in that turn.

## Builds on

None.
