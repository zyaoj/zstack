# zstack

Zhiyuan's code factory. A plugin of agent skills that grows one small idea at a time, so every piece has a reason you can name. It installs in Cursor, Claude Code, and Codex from the same files.

The roadmap lives in the Bot project's Context as `docs/zstack-roadmap.md`. Each step on it lands here as one PR.

## Layout

```
zstack/
├── .cursor-plugin/
│   └── plugin.json           # Cursor reads this manifest
├── .claude-plugin/
│   ├── plugin.json           # Claude Code reads this manifest, and so does Codex
│   └── marketplace.json      # lists zstack for Claude Code and Codex installs
└── skills/                   # the one copy of every skill, shared by all three tools
    └── restate/
        ├── SKILL.md          # the skill: frontmatter plus instructions
        └── agents/
            └── openai.yaml   # Codex-only settings for this skill
```

All three tools find skills in `skills/<name>/SKILL.md` without any manifest entry. The folder name and the `name` field match. The two `plugin.json` files carry the same `name`, `version`, and `description`. Change both together.

## Install from this private repo

Clone once, straight into Cursor's local plugin folder. Every tool installs from that one folder, and `gh` uses your GitHub login, so the private repo needs no extra setup.

```bash
mkdir -p ~/.cursor/plugins/local
gh repo clone zyaoj/zstack ~/.cursor/plugins/local/zstack
```

Clone into that exact path. Do not clone elsewhere and symlink it in. Cursor does not load a symlink in `~/.cursor/plugins/local` that points outside that folder, and reloading does not fix it.

### Cursor

In Cursor, open the command palette and run **Developer: Reload Window**. If the plugin still does not show, quit and reopen Cursor.

### Claude Code

Add the folder as a local marketplace, then install the plugin from it.

```bash
claude plugin marketplace add ~/.cursor/plugins/local/zstack
claude plugin install zstack@zyaoj
```

`zyaoj` is the marketplace name from `.claude-plugin/marketplace.json`.

### Codex

Same idea, with Codex's commands. Codex reads the same `marketplace.json`.

```bash
codex plugin marketplace add ~/.cursor/plugins/local/zstack
codex plugin add zstack@zyaoj
```

## Try it

| Tool | What to type | Where |
| --- | --- | --- |
| Cursor | `/restate add a dark mode toggle to my blog` | A new Agent chat |
| Claude Code | `/zstack:restate add a dark mode toggle to my blog` | A new `claude` session |
| Codex | `$zstack:restate add a dark mode toggle to my blog` | A new `codex` session |

You see a short restatement of the goal and the smallest change that meets it. The agent edits no files and runs no commands in that turn.

If the skill does not show up in the `/` or `$` menu, the plugin did not load.

## Who can fire a skill

`restate` fires only when you type it. Each tool reads that setting from a different place.

- Cursor and Claude Code read `disable-model-invocation: true` in `SKILL.md`.
- Codex ignores that line. It reads `policy.allow_implicit_invocation: false` in `skills/restate/agents/openai.yaml`.

Keep the two settings in agreement. To let the agent pick a skill on its own, remove both, and write its `description` as a trigger ("Use when ...").

## Update

```bash
git -C ~/.cursor/plugins/local/zstack pull
```

Then refresh each tool.

- Cursor reads the folder directly. Run **Developer: Reload Window**.
- Claude Code installs a copy. Run `claude plugin marketplace update zyaoj`, then `claude plugin update zstack@zyaoj`.
- Codex installs a copy. Run `codex plugin add zstack@zyaoj` again.

## Uninstall

Order matters. Claude Code and Codex use the folder as their marketplace, so remove zstack from both before you delete the folder.

1. Remove the plugin and the marketplace from Claude Code.

	```bash
	claude plugin uninstall zstack@zyaoj
	claude plugin marketplace remove zyaoj
	```

2. Remove the plugin and the marketplace from Codex.

	```bash
	codex plugin remove zstack@zyaoj
	codex plugin marketplace remove zyaoj
	```

3. Delete the folder. This removes zstack from Cursor at the next reload. It also deletes the clone, so push any work you want to keep first.

	```bash
	rm -rf ~/.cursor/plugins/local/zstack
	```
