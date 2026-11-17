---
name: lingo
description: Keep the project's words in GLOSSARY.md and its hard decisions as ADRs under docs/adr/, written the moment they settle and kept small and current. Run "lingo tidy" to clean up an existing glossary.
disable-model-invocation: true
---

Build the project's shared language while you design. Write each settled word and each qualifying decision to a file at once, not in a batch at the end.

Keep the glossary small. Removing or merging an entry is worth as much as adding one. Do not only append.

## Where the files go

Most repos have one `GLOSSARY.md` at the root and ADRs in `docs/adr/`.

If a `GLOSSARY-MAP.md` exists at the root, the repo has several contexts. Read the map to find each context's `GLOSSARY.md`. All ADRs still live under the root `docs/adr/`. Decisions that cross contexts sit at its top level. Each context gets one subfolder named after it in the map, such as `docs/adr/billing/`, with no deeper folders. `docs/adr/README.md` lists the folders. When you cannot tell which context a topic belongs to, ask.

Create a file or folder only when you have something to write in it.

## Words

- When the user uses a word that the glossary defines differently, say so at once and ask which meaning they want.
- When a word is vague or covers two things, propose one precise word.
- Test a definition with a concrete edge case.
- When the user says how something works, check the code. Raise any mismatch.

When a word settles, write it to the glossary in the format of [glossary-format.md](references/glossary-format.md). The glossary holds only words. Never put implementation details, spec text, or notes in it.

Before you add a word, look for an entry that names the same concept under another word. If one exists, update it and put the new word under its `_Avoid_`. Do not add a second entry.

When a meaning changes, rewrite the entry in place. Add no dates or "Update" notes, because git keeps the history.

When a word dies, because it was renamed or is gone from the code and the talk, remove its entry or fold it into the `_Avoid_` of its replacement.

## Decisions

Offer an ADR only when all three are true.

1. It is hard to reverse.
2. A future reader would be surprised by it without context.
3. It came from a real trade-off between real alternatives.

If one is missing, write no ADR. Most sessions write none. Use the format in [adr-format.md](references/adr-format.md).

When a new decision reverses an ADR, write a new ADR and mark the old one superseded, with a link each way. Never delete or rewrite an accepted ADR.

## Tidy

When the user runs `lingo tidy` or asks to clean up the glossary, follow [tidy.md](references/tidy.md). Read that file first.
