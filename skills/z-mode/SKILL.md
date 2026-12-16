---
name: z-mode
description: Work through a task with a playbook. Pick bug fix, feature, figure it out, or harness, copy its steps into a todo list, and finish with its check. Harness turns repeated corrections and a repo's agent text into checks, and keeps only the text a blinded test shows helps.
disable-model-invocation: true
---

Pick the playbook that fits the task, and follow its steps in order.

| The task | Playbook |
| --- | --- |
| Something that should work does not | [bug-fix.md](bug-fix.md) |
| Something new that does not exist yet | [feature.md](feature.md) |
| The agent's own instructions, such as a mistake the user corrected twice, or a repo's agent text to audit | [harness.md](harness.md) |
| Large work, such as a migration, or a task that no other playbook fits | [figure-it-out.md](figure-it-out.md) |

If the task holds a bug and a feature, fix the bug first.

## Start

1. Name the playbook in the first line of your reply.
2. Read it. Before any other work, make a todo list with one item for each step, in order.

## Run

- Work through the items in order. Mark an item done only when you have checked its result.
- If a step does not apply, keep its item and write why.
- Stop and ask before a step that cannot be undone, such as a deploy, a data deletion, or a message to a customer.
- When the user starts a new task in the same chat, pick the playbook again.
- Report as the last step says. Give each claim its evidence, or label it as measured, inferred, or a guess.
