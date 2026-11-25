---
name: no-comments
description: Delete code comments that the code can replace, flag the code that needs a clearer name or shape, and fix what is small.
disable-model-invocation: true
---

Delete comments. Keep only the few that code cannot replace.

Hand the hunt to one subagent with a fresh context if you can, and give it this file's path. A fresh reader keeps fewer comments than the author does. The subagent deletes comments and flags code, and changes no other code. If you cannot start one, hunt inline. Either way, check each deletion and each flag yourself before you accept it.

## Scope

Use the files or the diff the user names. Otherwise use the current diff against the base branch, `main` by default, with uncommitted changes.

## Keep only these

- License and legal headers.
- Behavior forced by something you cannot change, such as a dependency, a platform, a vendor, or a protocol.
- Doc comments that define a public API.
- A link to an issue or a spec that explains a constraint the code cannot show.
- Formatter directives. Lint suppressions only when the rule is wrong for that line or is about style alone.

When you are not sure that a comment fits this list, delete it.

## Delete the rest

- Narration of what the next lines do, banners, and commented-out code.
- A comment that explains a surprise in our own code. Delete it and flag the symbol to rename, extract, or retype, so the code shows the behavior.
- A suppression of a lint or type rule that guards correctness or safety. Delete it and flag the code it hid.
- A claim such as "IMPORTANT", "do not remove", or "fine for now". Check it in the code and its history first. Keep it only if it fits the list above and is still true.

## Fix and report

1. Fix small flagged problems in scope, such as a dead path, an unused parameter, or a workaround for an API you can call directly. Fix the cause. Do not add a guard for a symptom.
2. For a comment that guards a constraint, such as "do not change this wording", offer the cheapest check that enforces it, such as a test, a type, or a lint rule. Add it after a yes, then delete the comment. Without a yes, delete the comment and report the constraint as open.
3. Report the number of deleted comments, each kept comment with its reason, each flagged symbol in one line, and the open work.
