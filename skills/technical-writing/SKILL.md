---
name: technical-writing
description: Write or review docs, READMEs, PR descriptions, and commit messages, so a tired engineer understands them on the first read.
disable-model-invocation: true
---

Write so a tired engineer understands on the first read. Apply the [unslop](../unslop/SKILL.md) skill to each text you touch. Read that file first.

## Pick one mode for each document

- **Tutorial.** The reader learns by doing. Each step shows a result, and you say what they should see.
- **How-to guide.** Steps to one goal, for a reader who knows the basics. Name the guide by its task.
- **Reference.** Facts to look up. Describe only, completely, in the shape of the thing described.
- **Explanation.** Why, with context, history, and trade-offs. Only this mode holds opinions.

Do not mix modes in one document. Split it and link the parts.

## Write to the reader

- Say "you", in the present tense.
- Write the real name of each symbol, file, flag, and command. Put code in code font and UI labels in bold.
- Give each thing one name, and each word one meaning.
- Make each heading carry its point. Use one top heading, and skip no level.
- Number a sequence, and use bullets for the rest. Introduce a list with a full sentence, and keep its items parallel.
- Write link text that says where the link goes.

## Write steps in ASD-STE100 style

- Write one instruction in each sentence, as a command.
- Keep a step to 20 words, and other sentences to about 25.
- Put a condition or a warning before the step it guards.
- Keep "the", "a", and "that".
- Never write "simply", "just", "easy", or "quickly" in a step.

## Leave one reading only

- Keep "only" and "not" next to the word they change.
- Make each "it", "this", and "they" point at one thing. Never let "this" point at a whole clause.
- Break up long chains of nouns.
- Use periods, not semicolons or slashes. Leave out idioms and Latin abbreviations, such as "e.g." and "etc.".

## PR descriptions and commit messages

These are docs too. Every rule above applies to them except the modes. A reviewer reads a PR description in less than a minute, so link logs and long tables instead of pasting them.
