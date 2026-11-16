# zstack

Agent skills for Cursor, Claude Code, and Codex.

## Install

Clone the repository into the Cursor local plugin folder.

```bash
mkdir -p ~/.cursor/plugins/local
gh repo clone zyaoj/zstack ~/.cursor/plugins/local/zstack
```

> **Warning:** Do not use a symlink. Cursor does not load a symlink to a folder outside `~/.cursor/plugins/local`.

### Cursor

1. Open the command palette.
2. Run **Developer: Reload Window**.
3. If `restate` is not in the `/` menu, close Cursor and start it again.

### Claude Code

```bash
claude plugin marketplace add ~/.cursor/plugins/local/zstack
claude plugin install zstack@zyaoj
```

### Codex

```bash
codex plugin marketplace add ~/.cursor/plugins/local/zstack
codex plugin add zstack@zyaoj
```

## Use

### restate

Start a new session. Type the skill name and a task.

| Tool | Type |
| --- | --- |
| Cursor | `/restate add a dark mode toggle to my blog` |
| Claude Code | `/zstack:restate add a dark mode toggle to my blog` |
| Codex | `$zstack:restate add a dark mode toggle to my blog` |

The agent gives the goal and the smallest change. It does not change files.

### catchup

In a chat that has many agent reports, type the skill name.

| Tool | Type |
| --- | --- |
| Cursor | `/catchup` |
| Claude Code | `/zstack:catchup` |
| Codex | `$zstack:catchup` |

The agent tells you what changed after your last message. Then it lists each decision that waits on you. It does not change files.

## Update

1. Get the changes.

	```bash
	git -C ~/.cursor/plugins/local/zstack pull
	```

2. In Cursor, run **Developer: Reload Window**.
3. In Claude Code, update the marketplace and the plugin.

	```bash
	claude plugin marketplace update zyaoj
	claude plugin update zstack@zyaoj
	```

4. In Codex, install the plugin again.

	```bash
	codex plugin add zstack@zyaoj
	```

## Check

Run the check before you push a change.

```bash
pip install pyyaml
python3 scripts/check.py
```

## Uninstall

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
