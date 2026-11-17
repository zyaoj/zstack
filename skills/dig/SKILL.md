---
name: dig
description: Answer one question from primary sources and leave one Markdown note that cites a source for every claim, so the user only has to decide.
disable-model-invocation: true
---

Find the facts. Leave the decision to the user.

## Who reads

In Cursor and Claude Code, give the reading to one subagent with a fresh context, and keep working. Give it the question and the path of this file. Tell it to do the reading itself and to start no subagent of its own.

In Codex, read inline. Plugins there have no subagents. If you are already a subagent, also read inline.

## Scope

Dig into one narrow question. If the question is broad, narrow it to the part a decision waits on, and say in the note how you narrowed it.

Stop when each part of the question has a cited answer or a named gap.

## Sources

- Read only primary sources. These are official docs, source code, specs, and first-party APIs.
- Follow each claim to the source that owns it. A blog post, a forum answer, or a summary is a lead, not a citation.
- Link code at a commit, not at a branch, and link the line range. The link must show the same lines later.
- When a source is out of reach, say so in the note. Do not fill the gap from memory.
- Drop a claim you cannot cite, or mark it as unconfirmed.

## The note

Write one Markdown file per run. Put it where the repo already keeps such notes. If there is no such place, use `docs/research/<topic>.md` and say so. Do not commit it. The user decides whether it stays.

Make the note stand alone, so a ticket or a later session can link it without this chat. Put these parts in this order.

1. The question, and how you narrowed it.
2. The answer in three sentences or fewer.
3. The date, and the version or commit of each source.
4. The findings. Put a link on each claim. Use a table when the facts compare options.
5. The gaps. Name what the sources did not answer.

Give the facts a decision needs. Do not recommend an option unless the user asks.

## Done

Reply with the note's path and its short answer.
