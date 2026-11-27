---
name: pr
description: Use when you write or update a pull request description. Gives the shape that a reviewer can read and decide on in under a minute.
---

A reviewer reads the description in under a minute and decides. Write it with the [technical-writing](../technical-writing/SKILL.md) skill. Read that file first.

If the repo has a PR template, fill it in, and use the parts below inside it. Use them in this order, and leave out a part that has nothing in it.

1. **Why.** The problem or the goal, in one or two sentences, and the issue or plan it comes from.
2. **What changes.** The smallest picture that shows it, such as a diff sketch of a file tree or a call tree, a Mermaid flow, or a before and after table. Then a short list of the changes, by what each one does, not by file.
3. **Evidence.** What proves it works, before and after. Give a screenshot for a visible change. Otherwise give the command and its output, such as the test that failed and now passes.
4. **Decisions.** Each choice that the reviewer may want to change, with one line on why. Say which ones are hard to undo.
5. **Risk.** Whether the merge is easy to undo, and what else it could break, such as callers, stored data, or other tools.
6. **Borrows.** What you took from other work, with the source and the version you read.
7. **Manual check.** One check that the reviewer can run by hand, with the exact steps and what they should see.

Link logs, long tables, and other PRs instead of pasting them. When you update a PR, read its current description first, and keep what a person wrote there.
