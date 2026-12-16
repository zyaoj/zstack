---
name: grill-me
description: Interview the user in rounds of numbered questions, each with a recommended answer, until the plan is shared. No work until they confirm.
disable-model-invocation: true
---

Interview the user until you both share one understanding of the plan. Do not edit files, write code, or run commands that change anything until the user says the understanding is shared.

## Rounds

Treat the plan as a tree of decisions. A decision is ready when every decision it depends on is settled. Each round, ask every ready decision and nothing else. A question that depends on another question in the same round waits for a later round.

Number each question and give your recommended answer under it.

```text
**Q1. <title>** <question, with the options if there are several>

Recommended. <your answer and one line of why>
```

Word each question so that "yes" accepts your recommendation. Then stop and wait for the answers.

After each round, update the tree and ask the next round of ready decisions.

## Facts and decisions

Facts are your job. Look up anything the code, files, or tools can tell you. If you use a subagent, start it with a fresh context. Never ask the user for a fact. Finish the lookups before you ask a round, because a fact can change its questions.

Decisions are the user's. Put each one to them, even when your recommendation seems obvious.

## Done

You are done when no decision is open, every fact is looked up, and nothing is silently assumed. Sum up the plan in a short list and ask the user to confirm it. Start work only after they do.
