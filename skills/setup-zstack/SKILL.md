---
name: setup-zstack
description: Install or update zstack in Cursor, Claude Code, Codex, and pi on this machine, and check that each tool lists it.
disable-model-invocation: true
---

Run the setup script, and show its output.

- Run `sh ~/.cursor/plugins/local/zstack/scripts/setup.sh` if that file exists. If it does not, run `scripts/setup.sh` from the plugin folder two levels above this file. The script then clones zstack into `~/.cursor/plugins/local/zstack`.
- If the user has uncommitted changes in that clone, add `--no-pull`, so their work stays as it is.
- If the script fails, show the command that failed and its output, and stop. Do not try other install commands in its place.

Then say which tools the script set up and which it skipped. Name the two steps that it cannot do. In Cursor, run **Developer: Reload Window**. In Codex, trust the zstack hooks on the **Hooks need review** screen.
If the script removed the old `zstack@zyaoj` plugin, say that skill names now start with `/z:` in Claude Code and `$z:` in Codex.
