# zstack docs

[Back to the repository](../README.md)

zstack gives you small skills for Cursor, Claude Code, and Codex. Each skill does one job. This guide shows how the skills work together.

## Read in this order

1. [The workflow](#the-workflow). How you use the skills on a task.
2. [Skills](#skills). One page for each skill.
3. [Update and remove zstack](manage.md). Keep zstack current in each tool.
4. [Add to zstack](contribute.md). Add a skill and its page, then run the check.

Read the pages in order the first time. After that, each page stands alone.

## The workflow

Make sure that the agent understands the goal before it changes code.

1. Type `capiche` and your task.
2. Read the goal in the agent's words. Correct it if it is wrong.
3. Tell the agent to start the work.
4. To see the result as a table or a diagram, type `napkin`.
5. When you come back to a long chat, type `ketchup`.

## Skills

| Skill | Job | Who starts it |
| --- | --- | --- |
| [capiche](skills/capiche.md) | Say the goal again and name the smallest change | You |
| [napkin](skills/napkin.md) | Show a result as a table or a diagram | You |
| [ketchup](skills/ketchup.md) | Catch up on a chat and list the calls that wait on you | You |

## Skill graph

An arrow goes from a skill to a skill that builds on it. Each skill page lists the same links under **Builds on**.

```mermaid
graph LR
  capiche
  napkin --> ketchup
```

Next: [Update and remove zstack](manage.md).
