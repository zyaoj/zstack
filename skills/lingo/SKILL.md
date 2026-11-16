---
name: lingo
description: Keep the project's words in GLOSSARY.md and its hard decisions as ADRs under docs/adr/, written the moment they settle.
disable-model-invocation: true
---

Build the project's shared language while you design. Write each settled word and each qualifying decision to a file at once, not in a batch at the end.

## Where the files go

Most repos have one `GLOSSARY.md` at the root and ADRs in `docs/adr/`.

If a `GLOSSARY-MAP.md` exists at the root, the repo has several contexts. Read the map to find each context's `GLOSSARY.md` and its own `docs/adr/`. Root `docs/adr/` keeps the decisions that cross contexts. When you cannot tell which context a topic belongs to, ask.

Create a file or folder only when you have something to write in it.

## Words

- When the user uses a word that the glossary defines differently, say so at once and ask which meaning they want.
- When a word is vague or covers two things, propose one precise word.
- Test a definition with a concrete edge case.
- When the user says how something works, check the code. Raise any mismatch.

When a word settles, write it to the glossary in the format of [glossary-format.md](references/glossary-format.md). The glossary holds only words. Never put implementation details, spec text, or notes in it.

## Decisions

Offer an ADR only when all three are true.

1. It is hard to reverse.
2. A future reader would be surprised by it without context.
3. It came from a real trade-off between real alternatives.

If one is missing, write no ADR. Most sessions write none. Use the format in [adr-format.md](references/adr-format.md).
