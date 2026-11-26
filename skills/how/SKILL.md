---
name: how
description: Explain how a part of the code works and where a change to it belongs, before you change it.
disable-model-invocation: true
---

Explain how the part of the code that the user names works. If the scope is unclear, say how you read it and go on. The user can redirect.

Hand the reading to one subagent with a fresh context and read-only access if you can, and give it this file's path. Otherwise read inline.

Write for a senior engineer who does not know this area. After one read, they can answer these questions.

- What does this part do, and where does it start?
- Which types and data move through it?
- Which piece of code owns each piece of state?
- Where does each common kind of change go?

Cite each claim with a file and a line. When a flow is easier to see than to read, draw it with the [napkin](../napkin/SKILL.md) skill. Read that file first.

For why the code is shaped this way, use the [why](../why/SKILL.md) skill instead.
