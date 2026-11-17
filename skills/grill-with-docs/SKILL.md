---
name: grill-with-docs
description: Interview the user about a change in this repo, in rounds of numbered questions, and keep GLOSSARY.md and ADRs current as words and decisions settle. No other work until they confirm.
disable-model-invocation: true
---

Run the [grill-me](../grill-me/SKILL.md) interview and keep the files of the [lingo](../lingo/SKILL.md) skill current while it runs. Read both files first.

## Together

- Before the user confirms the plan, change only lingo's files. These are the glossary, the ADRs, and the ADR index.
- After each round, write every word the answers settled to the glossary before you ask the next round. Do not wait for the end.
- When a decision meets lingo's three conditions for an ADR, ask whether to write one as a question in the next round, with your recommendation. Write it only after a yes.

## Done

In the summary, name each glossary entry and ADR you added, changed, or removed. Then list the other decisions, which live only in this chat, so the user can keep them before the chat ends.
