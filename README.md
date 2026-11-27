# zstack

Agent skills for Cursor, Claude Code, and Codex. Each skill does one job.

| Skill | Use it to |
| --- | --- |
| [restate](skills/restate/SKILL.md) | Check that the agent understands your goal before it starts work |
| [grill-me](skills/grill-me/SKILL.md) | Answer questions about a plan until you and the agent agree on it |
| [grill-with-docs](skills/grill-with-docs/SKILL.md) | Agree on a change in a repository and record its words and hard decisions while you answer |
| [dig](skills/dig/SKILL.md) | Get the facts for a decision from primary sources, in one note that cites each fact |
| [how](skills/how/SKILL.md) | Learn how a part of the code works, and where a change to it goes |
| [why](skills/why/SKILL.md) | Learn why the code is the way it is, from its commits, pull requests, and issues |
| [teach](skills/teach/SKILL.md) | Learn a piece of work step by step, from its fundamentals up, with a diagram that grows at each step |
| [blast-radius](skills/blast-radius/SKILL.md) | Find what a change can break outside its diff, and prove the fact that makes it safe |
| [review](skills/review/SKILL.md) | Get a review of a change before you merge it. The agent lists each problem with its file and line, and does not change files |
| [wayfinder](skills/wayfinder/SKILL.md) | Plan a task that is too large for one session, as a map of decisions in issues. Make one decision in each session |
| [zstack-mode](skills/zstack-mode/SKILL.md) | Fix a bug, build a feature, or do large work with a playbook. The agent puts the steps in a todo list and ends with a check |
| [napkin](skills/napkin/SKILL.md) | See a result as a table or diagram |
| [statechart](skills/statechart/SKILL.md) | See how something moves between states as a diagram, and check the rules it must keep |
| [ketchup](skills/ketchup/SKILL.md) | Catch up on a chat and see what needs your decision |
| [bro](skills/bro/SKILL.md) | Get the last reply again in simple English and in plain Beijing Mandarin, when you did not understand it |
| [handoff](skills/handoff/SKILL.md) | Write a self-contained note that lets a new session, in any tool, continue the work |
| [lingo](skills/lingo/SKILL.md) | Record the project's words in a glossary and its hard decisions as ADRs. Clean up an old glossary with `lingo tidy` |
| [technical-writing](skills/technical-writing/SKILL.md) | Write or review docs, pull request descriptions, and commit messages that readers understand the first time |
| [unslop](skills/unslop/SKILL.md) | Remove the marks of AI writing from a text, and keep its meaning |
| [no-comments](skills/no-comments/SKILL.md) | Delete the code comments that the code can replace, and find the code that needs a clearer name or shape |
| [prove-it](skills/prove-it/SKILL.md) | Make the agent run a check and show its output before it says that a task is done |
| [python](skills/python/SKILL.md) | Make the agent use uv, Ruff, pytest, and a type checker when it writes Python |
| [pr](skills/pr/SKILL.md) | Make the agent write pull request descriptions that a reviewer reads in a minute |
| [lesson](skills/lesson/SKILL.md) | Stop a mistake that you corrected two times. The agent proposes a check, a rule, or a skill, and makes the change only after you say yes |
| [ask-z](skills/ask-z/SKILL.md) | Find the skill for your situation, and get a prompt to send |
| [setup-zstack](skills/setup-zstack/SKILL.md) | Install or update zstack in Cursor, Claude Code, and Codex on this machine |

You start each skill by name. The agent starts `prove-it` when a task changes files, `python` when it writes Python, and `pr` when it writes a pull request description. You do not type their names. The links above open the full instructions for each skill.

zstack also has one rule, [writing](rules/writing.md). The agent obeys it in each reply. It writes short sentences and plain words, with no em dashes.
Cursor loads the rule in each chat. Claude Code and Codex get the rule from a hook when a session starts.

zstack also has a hook that stops dangerous git commands in all three tools. It stops a push to `main` or `master`, a force-push without `--force-with-lease`, and `git clean` with `-x`. When there are uncommitted changes, it also stops `git reset --hard`, `git clean -f`, `git checkout --`, and `git restore`. The agent gets the reason, and it can try a safe way.

zstack also has one subagent, [reviewer](agents/reviewer.md). In Cursor and Claude Code, `review` gives the review to this subagent. The subagent reads the change with a fresh context and does not change files.
Codex plugins cannot include a subagent. In Codex, `review` runs without it.

## Install

Clone the repository into the Cursor local plugin folder.

```bash
mkdir -p ~/.cursor/plugins/local
gh repo clone zyaoj/zstack ~/.cursor/plugins/local/zstack
```

> **Warning:** Do not use a symlink. Cursor does not load a symlink to a folder outside `~/.cursor/plugins/local`.

Run the setup script. It installs zstack in Claude Code and Codex when they are on this machine, and it checks that each one lists zstack.

```bash
sh ~/.cursor/plugins/local/zstack/scripts/setup.sh
```

After the first install, you can also type `setup-zstack` in any of the three tools.

In Cursor, run **Developer: Reload Window** from the command palette. If `restate` is not in the `/` menu, close Cursor and start it again.

<details>
<summary>Install in Claude Code and Codex by hand</summary>

```bash
claude plugin marketplace add ~/.cursor/plugins/local/zstack
claude plugin install zstack@zyaoj
codex plugin marketplace add ~/.cursor/plugins/local/zstack
codex plugin add zstack@zyaoj
```

</details>

When Codex starts, it shows **Hooks need review**. Do one of these steps:

- Select **Trust all and continue**. Codex also trusts the other hooks that wait for review.
- Select **Review hooks**. Then trust only the zstack hook.

If you do not trust the hook, Codex does not get the writing rule.

## Use

Start a new session. Type the skill name and a task.

| Tool | Type |
| --- | --- |
| Cursor | `/restate add a dark mode toggle to my blog` |
| Claude Code | `/zstack:restate add a dark mode toggle to my blog` |
| Codex | `$zstack:restate add a dark mode toggle to my blog` |

The agent gives the goal and the smallest change. It waits for you to tell it to start work.
To use another skill, replace `restate` with its name from the skill table above.
If you do not know which skill to use, type `ask-z` and your situation.

The [short guide](docs/README.md) shows how to use them during a task.

## Update and uninstall

<details>
<summary>Update zstack</summary>

1. Run the setup script again, or type `setup-zstack`. It pulls the changes and updates Claude Code and Codex.

	```bash
	sh ~/.cursor/plugins/local/zstack/scripts/setup.sh
	```

2. In Cursor, run **Developer: Reload Window**.
3. When Codex shows **Hooks need review** again, trust the zstack hooks again.

To update by hand, run `git -C ~/.cursor/plugins/local/zstack pull`, then `claude plugin marketplace update zyaoj` and `claude plugin update zstack@zyaoj`, then `codex plugin add zstack@zyaoj`.

</details>

<details>
<summary>Uninstall zstack</summary>

> **Warning:** Remove zstack from Claude Code and Codex before you delete the folder. They use the folder as their marketplace.

1. Remove zstack from Claude Code.

	```bash
	claude plugin uninstall zstack@zyaoj
	claude plugin marketplace remove zyaoj
	```

2. Remove zstack from Codex.

	```bash
	codex plugin remove zstack@zyaoj
	codex plugin marketplace remove zyaoj
	```

3. Delete the folder. This also removes zstack from Cursor.

	> **Warning:** This deletes your clone. Push your changes before you delete the folder.

	```bash
	rm -rf ~/.cursor/plugins/local/zstack
	```

</details>

## Contribute

Add a skill at `skills/<name>/SKILL.md`, with a matching `name` and a `description` in its frontmatter.
For a skill that only the user starts, set `disable-model-invocation: true`.
Also set `policy.allow_implicit_invocation: false` in `skills/<name>/agents/openai.yaml`.
For a skill that the agent starts, do not set these values. Its description must start with `Use when` and tell exactly when the skill applies.

Add a row to the skill table above. Keep full instructions in `SKILL.md`.
Write the README and the guide with the [technical-writing](skills/technical-writing/SKILL.md) skill.
Add a link to the new skill in [ask-z](skills/ask-z/SKILL.md). Write when to use the skill. The checks fail when `ask-z` does not link a skill.
Inside a skill, name actions, not tools. Name a tool only for a limit that the agent cannot see, such as what a tool can show.
Extend the guide when there is a new workflow to explain.

Add a rule at `rules/<name>.md` only for an instruction that applies to each reply. The agent reads each rule in each session. Keep each rule short.
Set `alwaysApply: true` in its frontmatter for Cursor. For Claude Code and Codex, add a command that prints the rule to the `SessionStart` hook in `hooks/session-start.json`.

Add a subagent at `agents/<name>.md` only for work that needs its own context, tools, or model.
Put its instructions in a skill. In the subagent file, tell the subagent to read that skill first.
Codex plugins cannot include subagents, so Codex users get only the skill. The checks fail when a subagent does not name a skill that exists.

Do not change the version in a pull request. After each merge, CI raises the minor version in both `plugin.json` files.

Run the checks before you push a change.

```bash
pip install pyyaml
python3 scripts/check.py
python3 -m unittest discover -s scripts -p 'test_*.py'
```
