# Work on a task

[Back to zstack](../README.md)

Use each skill when it helps. This example follows a dark mode change from the first request to a later catch-up.

If you do not know which skill to use, type `ask-z` and your situation. The agent names a skill and gives you a prompt to send.

The prompts below use Cursor syntax. See the [README](../README.md#use) for Claude Code and Codex prefixes.

## Agree on the change

Before the agent edits your blog, check that it understands the task.

```text
/restate add a dark mode toggle to my blog
```

The agent says the goal in its own words and names the smallest change. It does not edit files or run commands.
Correct any misunderstanding. When the goal fits, tell the agent to start work.

## Get proof that it works

You do not start `prove-it`. The agent starts it when the task changes files.
Before the agent edits, it writes the check that will prove the change, such as a test or a command.
At the end, it shows that command and its output. It also tells you what the check did not cover.
If the agent cannot run the check, it gives you the command to run.

## Inspect the result

Ask for a picture when it would make the change easier to understand.

```text
/napkin show how the toggle changes and saves the theme
```

The agent picks a table or diagram that the tool can show.
Cursor can use its built-in visualization skill. Codex can show small Mermaid diagrams. Claude Code uses text diagrams.

For a file you can keep or edit, add `as Excalidraw` to the request.
Open the `.excalidraw` file at [excalidraw.com](https://excalidraw.com), in the Excalidraw extension for Cursor or VS Code, or in Obsidian's Excalidraw plugin.

## Fix a bug with a playbook

If the toggle forgets the theme after a reload, start the bug fix playbook.

```text
/zstack-mode the toggle forgets the theme after a reload
```

The agent names the playbook and puts its steps in a todo list.
It writes a check that fails because of the bug before it changes the code. It ends when that check passes.
For a new feature, start `zstack-mode` in the same way. The agent picks the feature playbook. For large work, it writes its own steps and shows them to you first.

## Review before you merge

When the change is ready, ask for a review.

```text
/review
```

In Cursor and Claude Code, a reviewer subagent reads the diff with a fresh context. It does not change files.
The reply starts with a verdict. A table lists each problem with its file and line, with the most severe problem first.
The review also names the check that proves the change. Fix the problems yourself, or tell the agent to fix them.

## Stop a repeated mistake

Sometimes you correct the agent two times for the same mistake.
For example, it uses fixed color values in place of the theme colors. At the end of the session, start the harness playbook.

```text
/zstack-mode stop the mistakes I corrected two times
```

The agent names each mistake that you corrected two times. It proposes one fix for each mistake, such as a lint rule that stops fixed colors.
It changes nothing until you say yes. Then it opens one pull request for each fix.
To cut all the agent instructions in a repository, type `/zstack-mode audit the agent text in this repo`. The agent changes rules into checks. Then it tests the remaining text in a blind test.

## Return to the task

When you come back to the same chat, ask what changed and what needs your decision.

```text
/ketchup
```

The agent summarizes progress since your last message and checks the current state where it can.
It lists decisions waiting on you, with a recommendation, evidence, and risk for each one.
It only reads in this turn. It marks anything it cannot check as "not checked".

## Continue in a new session

When a chat gets long, or when you move to another tool, ask for a handoff note.

```text
/handoff
```

The agent writes the goal, the state of the work, the next steps, and the open decisions to a self-contained note outside the repository. A new agent that never saw the chat can understand each line.
It gives you the path of the note and a prompt that starts the next session from it.
