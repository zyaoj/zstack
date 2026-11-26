---
name: blast-radius
description: Find what a change could break outside its diff before it ships, and prove the fact it is safe because of by running code.
disable-model-invocation: true
---

Find what a change breaks somewhere else, before it ships. Do not stop at a list of callers, because a search finds those in a second. Look for the breakage that a search does not show.

A risk report that sounds right proves nothing. Find the one or two facts that the change's safety depends on, and prove them.

## How sure you are

For each fact, get as far down this list as is cheap, and say where you stopped.

1. You said so. This proves nothing.
2. You pointed at the line, in this code or in the library's source.
3. You walked the failure step by step, and it does not reach.
4. You ran a script or a test that calls the real code and fails loudly if you are wrong.
5. You reproduced it in the running product.

## Steps

1. Read the change. Read the diff, each symbol it adds, changes, or deletes, and what it now does that the diff does not spell out.
2. Find the one fact that it is safe because of, such as "this call only drops cache entries that are already dead". If that fact holds, most risks clear at once.
3. Look where a search stops. Read the source of each library it calls, at the pinned version, with any local patch. Work out when code runs, such as at startup, at teardown, or after an await. Follow what a symbol search misses, such as a JSON field, a database column, a wire format, another language that reads the same bytes, a feature flag, or code three calls away.
4. Rate each risk by how likely it is and what it costs. Keep the confirmed risks, and list the cleared ones apart. Cite a real file and line. Never invent a caller or an API.
5. Prove the one fact. Write a script or a test that runs the real code, run it, and show the output.

## Report

- **What it does**, including the part that is not obvious.
- **The fact it is safe because of**, with the step you reached on the list above and its proof. Write "unproven" if you could not prove it.
- **Risks**, each with how it breaks, the file and line, how likely and how bad, and how to check.
- **Cleared**, with why each one is fine.
- **Before you merge**, the cheapest test or repro that would catch the real bug, with the script you wrote.

Leave out secrets and private data. Run the report through the [unslop](../unslop/SKILL.md) skill. Read that file first.
