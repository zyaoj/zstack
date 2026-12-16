# Harness

Make the agent's own instructions and checks better with each round. A check that fails beats words that the next agent can skip. Text costs context in every session, so keep only the text that no check can replace and that a fair test shows helps.

Only read until the user approves the plan in step 4. Then work on a branch, and open a PR for each fix. Do not merge.

1. **Collect.** Take what the user gave you. This can be the corrections in this chat, a repo's agent text, or both.
   - For corrections, read this chat from the first message. If earlier turns were summarized away, read the session log on disk. If you cannot, say that the scan is partial. A correction is a turn where the user rejects or repairs what the agent did. A revert, a review comment, or a code comment that explains a workaround also counts as one. Two corrections are the same mistake when one fix would have prevented both. Keep a mistake only when the user corrected it twice, or once while saying it happened before. It must also stay true for months and change what a future agent does. Drop choices for this task only, preferences still on trial, stopgaps, and facts that go stale, such as hashes and versions.
   - For an audit, list every file that agents read, such as root instructions, rules, skills, and the docs they point at. Give each its byte size and when it loads, always or on demand.
2. **Classify.** Sort each mistake and each claim into one of four classes. For a mistake, first read the text that should have prevented it. If that text already says the right thing, the same words again will not help.

   | Class | Action |
   | --- | --- |
   | Restates code or types | Delete it |
   | A check can enforce it | Add a lint, type, test, or CI step. Then delete the prose |
   | A judgment call | Keep or add short text, and test it in step 6 |
   | The agent lacked a fact or a tool, not a rule | Point at the fact, or give access to the tool or the log. Add no rule |

3. **Pick the fix.** Take the first level that stops it. Within that level, make the smallest change.
   1. Delete the old way that agents copy, such as a stale script or example. Or add a check that fails, with an error that names the right way. Read the repo's check command and CI first, because a check that exists but does not run is the fix. When the old pattern is already common, make the check fail only when a change adds more of it.
   2. Sharpen the line the agent missed, and add the mistake as an example. If a skill should have started by itself, sharpen its description.
   3. Add a skill for a judgment call or a workflow that nothing covers. Add a rule only when it applies to every reply.

   A fix for this repo's code or conventions goes in this repo. A fix for how the user works in any repo, or for a skill from someone else's plugin, goes in zstack. Change a skill in its source repo, never in an installed copy.
4. **Propose.** Reply with one table, with one row for each item: `Item | Evidence | Class and fix | Where | Proof`. Quote each correction in a few words, or give the file and claim. Below the table, list what you dropped and why, and the mistakes corrected only once. Wait for the user to approve, change, or drop each row.
5. **Enforce before you delete.** Make each new check fail on the mistake or on a planted break, then pass on the real code. Show both outputs. Delete the prose in the same commit as its check, and never delete a rule whose check is not green. For zstack, work in a new worktree or clone, and leave `~/.cursor/plugins/local/zstack` on main.
6. **Test the text that stays.** For one sharpened line, end its PR with the prompt that went wrong and what the reply should do now. For a set of text, run a blinded ablation.
   - **Pre-register.** Before the first run, commit the tasks, rubric, probe tests, and prune rule to a separate branch. Do not change them after you see a score. Keep them outside the commits under test, because an agent that reads them can game them. The default rule drops the larger text set unless its median beats the smaller set by at least 2 points out of 10.
   - **Tasks.** Pick one or two real tasks from the repo, such as a merged PR replayed from its parent commit. Each needs an objective rubric and stress tests. Before you pre-register a task, run it once on the current text. Drop a task that scores at the top or the bottom of its rubric, because it cannot tell the conditions apart.
   - **Conditions.** Make one commit for each condition from the same base: A has all current text, B has domain text only, and C has minimal root text with no skills or extra docs. Confirm with `git diff --stat` that they differ only in that text. Give the branches neutral names, and commit a sha256 of the condition map with a salt before the first run. Reveal the map only after grading. Keep words such as eval, test, judge, rubric, and score out of each path and prompt that a run sees, and write each prompt as a user would. Load session text the way an installed plugin does, or say that you simulated it.
   - **Runs.** Give each condition three fresh replicates. Each is a new headless session in its own worktree, with the same model and settings. Tell the user the run count before you start, because each run costs money.
   - **Leaks.** From each transcript, list the files the agent read, apart from the files in its prompt. Count a file as read only when its text shows up in a tool result, because an agent can open a file and cut it off with `head`. A run leaks when it reads text outside its condition, such as another worktree, git history of deleted docs, an installed plugin copy, or the probe tests. Run a leaked run again, and do not grade it.
   - **Grading.** Give the judge only each run's diff and built artifacts. Strip branch names, SHAs, commit messages, notes, and condition labels, and shuffle the runs under random IDs. The judge is a different model from the one that ran the tasks, in a fresh context, with only the rubric. Run the probe tests yourself, and score both as you pre-registered.
7. **Report and loop.** Give a scorecard with one row for each task and condition, with each replicate's score, the median, and the probe results. List the files no run opened, and where extra text helped or hurt, with run IDs. A file that no run opened is untested, not failed, so do not delete it for that. Delete each text set that fails the prune rule. When a failure shows up in two or more runs, take it back to step 3 as a check, not as prose. When no honest repo check can see it, such as what a final reply says, propose a product change, such as a hook. Do not add prose, and tell the user that the pre-registration expected a check.
