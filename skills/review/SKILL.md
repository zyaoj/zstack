---
name: review
description: Review a diff before it merges, and change nothing. Check its intent, bugs, proof, design, comments, and prose. Report each finding with its file and line.
disable-model-invocation: true
---

Review the change, and change nothing. Report what to fix, with the file and line of each finding.

Hand the review to the reviewer subagent if the tool has one. Otherwise hand it to one subagent with a fresh context, or review inline if you cannot start one. Give the subagent the scope and this file's path. A fresh reader sees what the author stopped seeing.

If the user asks for a review in herdr, hand it to an agent of another kind in a herdr pane, as [herdr.md](references/herdr.md) says. Read that file first. Never use herdr unless the user asks.

Before you hand off, save the output of `git status` and `git diff`. When the subagent returns, confirm that both are the same. Then check each finding yourself, and drop the ones you cannot confirm.

If another agent handed you this review, do it inline. Start no subagent.

## Scope

Use the files, the diff, or the pull request that the user names. Otherwise use the current branch against its base, `main` by default, with uncommitted changes.

Read the pull request description or the task first, so that you know what the change must do.

## Check

Read each changed file, and enough of the code around it to judge the change. Check these in order.

1. **Intent.** The change does what its description says, and nothing more. Name each missing part and each change outside the scope.
2. **Bugs.** Look for wrong logic, missed cases, and callers that the change breaks. When a risk reaches past the diff, name it and suggest the [blast-radius](../blast-radius/SKILL.md) skill.
3. **Proof.** Apply the [prove-it](../prove-it/SKILL.md) skill. Read that file first. Name the check that proves the change, and say whether it ran. A bug fix needs a check that fails without the fix.
4. **Design.** Apply [engineering.md](references/engineering.md).
5. **Comments.** Apply the keep list in the [no-comments](../no-comments/SKILL.md) skill. Read that file first. List each comment that the skill would delete and each symbol that it would flag. Delete nothing.
6. **Prose.** Apply the [writing rule](../../rules/writing.md) to the docs, comments, commit messages, and pull request text in the change.

## Findings

- Cite a real file and line for each finding, in the diff or in code that the diff breaks. Never invent a caller or an API.
- Leave out what a formatter or a linter already enforces.
- Leave out a problem that the change did not add or make worse.
- When you are not sure, say what would settle it.

## Report

Start with a verdict and one line on why: **Ready**, **Fix first**, or **Rethink**.

Then give one table, most severe first.

| Severity | Where | Finding | Fix |
| --- | --- | --- | --- |

**Must fix** is a bug, a broken contract, or missing proof. **Should fix** is a problem of design, comments, or scope. **Nit** is prose or naming.

End with the check that proves the change and its output, or say that there is none. Then say in one line what the review did not cover. Do not post the review anywhere unless the user asks.
