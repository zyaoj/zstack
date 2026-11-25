---
name: lesson
description: Find the mistakes the user corrected twice in this session, and propose the smallest check, rule, or skill that stops each one. Change nothing until the user approves. Then open one PR for each fix.
disable-model-invocation: true
---

Turn each mistake the user had to correct twice into structure, so the next session cannot repeat it. A check that fails beats words that the next agent can skip.

Change nothing until the user approves a fix. Until then, only read.

## Find the repeats

Read this conversation from the first message. Older sessions are out of scope. If earlier turns were summarized away, say that the scan is partial.

A correction is a turn where the user rejects or repairs what the agent did, such as a "no", an "again", an undo, or an edit the user made by hand. Two corrections are the same mistake when one fix would have prevented both.

Keep a mistake only when all three are true.

1. The user corrected it twice, or once while saying it happened before.
2. It will still be true months from now.
3. It would change what a future agent does.

Drop choices that fit only this task, preferences the user is still trying out, stopgaps, and facts that go stale, such as hashes, versions, and counts.

## Pick the fix

First read the skill, rule, or instructions file that should have prevented the mistake. If it already says the right thing and the agent still failed, the same words again will not help.

Take the first level that can stop the mistake. Within that level, make the smallest change.

1. **Remove it or make it fail.** Delete the old way that agents copy, such as a stale script or example. Or add a check, test, or lint that fails on the mistake. Make the error name the right way.
2. **Edit what should have caught it.** Sharpen the line the agent missed, and add the mistake as an example. If a skill should have started by itself and did not, sharpen its description.
3. **Add a skill** for a judgment call or a workflow that nothing covers yet. Add a rule instead only when the lesson applies to every reply.

Put the fix where the mistake belongs.

| The mistake is about | The fix goes in |
| --- | --- |
| This repo's code, commands, or conventions | This repo |
| How the user works in any repo, such as taste, writing, or workflow | zstack |

Change a skill in its source repo, never in an installed copy, which the next update replaces. When the skill comes from someone else's plugin, put the fix in zstack.

## Propose

Reply with one table, with one row for each mistake and one fix in each row.

| Mistake | The user said | Fix and level | Where | Proof |
| --- | --- | --- | --- | --- |

Quote each correction in a few words. Under Where, give the repo and the file. Under Proof, name the check that will show the fix works.

Below the table, list what you dropped and why, one line each. Then list the mistakes corrected only once. The user may know that one of them repeats an earlier session. If no mistake repeats, say so in place of the table.

Wait for the user to approve, change, or drop each fix.

## After approval

Open one PR for each approved fix. Follow the target repo's contribution rules.

- Show that a new check fails on the mistake from this session, then passes with the fix.
- For a text change, end the PR with a check the user can run. Give the prompt that went wrong and what the reply should do now.
- For zstack, work in a new worktree or clone of zyaoj/zstack. The clone at `~/.cursor/plugins/local/zstack` is the live plugin, so leave it on main.

Do not merge. The user reviews each PR.
