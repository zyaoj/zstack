---
name: prove-it
description: Use when a task changes code, config, or data, and before any reply that says the work is done, fixed, or working. Name the check first, run it, and end with the command and its output.
---

Do not call a task done until a check you ran says so.

## Before you change anything

Write one line in the form `Done when <check> shows <result>.` Pick the cheapest check that touches the real thing, such as the test that covers it, the command a user runs, the page, or the value it writes.

For a bug, see it fail first. A check that never failed proves nothing.

If no check you can run proves the result, say so now. Name what the user must look at instead.

## Check the real thing

- Run the change itself. A proxy does not count. "It compiles", a clean lint, a file's timestamp, a cached result, and a subagent's report are not proof.
- Read the actual output. Do not infer it from the exit code alone when the output says more.
- Prefer a check someone can run again, such as a test or a short script, over a look you cannot repeat.
- When a check fails in a way that makes no sense, suspect the check before the code.
- When the check fails, fix the cause and run it again. Do not weaken the check to make it pass.

## Report

End with the check. Show the command and the lines of output that prove the result. Say in one line what the check did not cover.

Never write "it should work". If you could not run the check, say why and give the exact command for the user to run.
