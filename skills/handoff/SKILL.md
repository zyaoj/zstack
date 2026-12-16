---
name: handoff
description: Write a self-contained handoff note so that a fresh session, in any tool, can go on with this work.
disable-model-invocation: true
---

Write a self-contained note that lets a fresh agent go on with this work. The reader has never seen this chat, so every line must make sense without it.

- Start with the date and time. Say that each claim was true then, and that the reader must check each branch, PR, and issue before they act on it.
- Then give the goal and where the work stands. List what is done, what comes next, and the open decisions.
- For each thing that is done, say whether a check proved it or you only expect it. Say what is committed and what is only in the working tree. Name the first action of the next session.
- Name each file, branch, PR, and term in full. Never write "as above", "the earlier fix", or "the plan we agreed".
- Link specs, issues, PRs, commits, and notes by path or URL, with one line on what each holds. Do not copy them.
- Name the skills the next session should use, and say when.
- Leave out secrets, such as keys, passwords, and personal data.
- If the user names a focus for the next session, write the note for that focus.

Save the note in the system's temporary folder (`$TMPDIR`, else `/tmp`, or `%TEMP%` on Windows), not in the repo, unless the user names a place. End with its path and one prompt that starts the next session from it.
