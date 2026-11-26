---
name: handoff
description: Write a handoff note so that a fresh session, in any tool, can go on with this work.
disable-model-invocation: true
---

Write a note that lets a fresh agent go on with this work without this chat.

- Start with the goal and where the work stands. Then list what is done, what comes next, and the open decisions.
- Link specs, issues, PRs, commits, and notes by path or URL. Do not copy what they hold.
- Name the skills the next session should use, and say when.
- Leave out secrets, such as keys, passwords, and personal data.
- If the user names a focus for the next session, write the note for that focus.

Save the note in the system's temporary folder (`$TMPDIR`, else `/tmp`, or `%TEMP%` on Windows), not in the repo, unless the user names a place. End with its path and one prompt that starts the next session from it.
