---
name: ask-z
description: Ask which zstack skill fits your situation. A short map of every skill, when to reach for it, and what it leaves you with.
disable-model-invocation: true
---

Point the user to the zstack skill that fits, and give them one prompt to send. Do not start the skill. The user decides when to start it.

This map is for orientation only. Before you say what a skill does, read its `SKILL.md`. When the file and this map disagree, trust the file.

Write skill names with no prefix. Each tool starts a skill in its own way.

## Find the need

Read the need from the message and the chat. If it is still unclear, ask one question with a few choices, such as these.

- Agree on a goal or a plan
- Get the facts for a decision
- See a result
- Catch up on this chat

## Agree before you build

Pick the alignment skill by how much there is to settle.

| The user has | Skill | They end with |
| --- | --- | --- |
| A clear task, and wants a quick check that the agent understands it | [restate](../restate/SKILL.md) | The goal and the smallest change, in one reply |
| An idea or a plan with no repo under it | [grill-me](../grill-me/SKILL.md) | A plan they confirmed |
| A change in this repo that fits one session | [grill-with-docs](../grill-with-docs/SKILL.md) | A confirmed plan, and the glossary and ADRs updated |
| An effort that needs many sessions | [wayfinder](../wayfinder/SKILL.md) | A map issue with one ticket for each open decision |

When the user cannot tell whether the effort fits one session, start with grill-with-docs. It says when the plan needs a map.

## Other skills

| The user wants to | Skill | They end with |
| --- | --- | --- |
| Fix a bug, build a feature, or do large work, step by step | [zstack-mode](../zstack-mode/SKILL.md) | The work done, with the playbook's last check passing |
| Stop a mistake they corrected twice, or cut a repo's agent text to what earns its context | [zstack-mode](../zstack-mode/SKILL.md), harness playbook | One proposed fix for each item, checks in place of prose, a blinded scorecard for the text that stays, and a PR for each approved fix |
| Get the facts a decision waits on | [dig](../dig/SKILL.md) | One note that cites a source for each claim |
| Learn how a part of the code works before they change it | [how](../how/SKILL.md) | An explanation with file and line citations, and where each kind of change goes |
| Learn why the code is shaped the way it is | [why](../why/SKILL.md) | A cited read of the commits, PRs, and issues behind it |
| Understand a piece of work, both how and why | [teach](../teach/SKILL.md) | A step-by-step lesson from the fundamentals up, with a diagram that grows at each step |
| Check what a change could break outside its diff | [blast-radius](../blast-radius/SKILL.md) | The fact it is safe because of, with its proof, and the real risks |
| Get a review of a change before it merges | [review](../review/SKILL.md) | A verdict, and a table of findings with the file and line of each |
| Settle a word or record a hard decision, with no plan to grill | [lingo](../lingo/SKILL.md) | A glossary entry or an ADR |
| Clean up an old glossary | [lingo](../lingo/SKILL.md), as `lingo tidy` | One table of fixes, applied after one yes |
| See a result as a picture | [napkin](../napkin/SKILL.md) | A table or diagram, or an Excalidraw file |
| See how something moves between states | [statechart](../statechart/SKILL.md) | A state diagram in their words, with each rule checked |
| Catch up on this chat | [ketchup](../ketchup/SKILL.md) | A status table and every call that waits on them |
| Clean up a text that reads as if AI wrote it | [unslop](../unslop/SKILL.md) | The same text, plainer, with the same meaning |
| Remove code comments before a review | [no-comments](../no-comments/SKILL.md) | Fewer comments, and a list of code to rename or reshape |
| Install or update zstack on this machine | [setup-zstack](../setup-zstack/SKILL.md) | zstack current in every tool on the machine, and the two steps left for them |
| Write or review a doc, a README, or a PR description | [technical-writing](../technical-writing/SKILL.md) | A text in one mode, with steps in ASD-STE100 style |
| Hear the last reply again, simply | [bro](../bro/SKILL.md) | The same facts in short, plain English, then in plain Beijing Mandarin |
| Go on with this work in a new session or another tool | [handoff](../handoff/SKILL.md) | A self-contained note outside the repo, and one prompt that starts from it |

The agent starts [prove-it](../prove-it/SKILL.md) by itself when a task changes files, [python](../python/SKILL.md) when it writes Python, and [pr](../pr/SKILL.md) when it writes a pull request description. The user never needs to type them. Name prove-it when the user asks how to get proof that work is done.

## Close calls

- restate checks one goal in one reply. grill-me asks rounds of questions until no decision is open.
- grill-with-docs runs the grill-me interview and writes settled words to files. Use it whenever a repo is there.
- grill-with-docs settles the words for a change it plans. lingo alone settles a word when no change is being planned.
- dig finds facts. The grilling skills settle decisions. Give dig the facts first when a decision waits on them.
- ketchup reports the state of this chat. napkin draws any result.
- statechart draws only states and the steps between them, through napkin, and checks the rules the flow must keep.
- ketchup and the harness playbook both read this chat. ketchup reports where the work stands. The harness playbook turns the user's repeated corrections into fixes.
- The harness playbook improves the agent's own instructions and checks. prove-it proves that one change works, and review reads one diff.
- unslop edits prose. no-comments edits the comments in code. The writing rule already shapes each reply, so unslop is for text that exists.
- The alignment skills stop at an agreed plan. zstack-mode goes on to do the work, and its feature playbook starts with restate or grill-with-docs.
- how explains what the code does now. why explains how it got that way, from the record. dig finds facts outside the code.
- teach runs how and why for the user, and turns what they find into a lesson, one step and one diagram at a time.
- prove-it checks that a change does what it should. blast-radius checks what else the change could break.
- review reads the whole diff and reports what to fix, but changes nothing. no-comments and unslop make the edits.
- technical-writing shapes a whole doc and runs unslop on it. unslop alone only removes the marks of AI writing.
- bro says the last reply again, simply. ketchup reports what changed. handoff writes a note for a new session.

## Reply

Lead with the skill and one line on why it fits. Then give one prompt in a code block, as the skill name and the task. Name a second skill only when the call is close, and say what tips it.
