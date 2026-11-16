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

Clone once. Every tool installs from the same clone, and `gh` uses your GitHub login, so the private repo needs no extra setup.

```bash
gh repo clone zyaoj/zstack ~/code/zstack
```

### Cursor

1. Link the clone into Cursor's local plugin folder.

	```bash
	mkdir -p ~/.cursor/plugins/local
	ln -s ~/code/zstack ~/.cursor/plugins/local/zstack
	```

2. In Cursor, open the command palette and run **Developer: Reload Window**. If the plugin still does not show, quit and reopen Cursor.

### Claude Code

Add the clone as a local marketplace, then install the plugin from it.

```bash
claude plugin marketplace add ~/code/zstack
claude plugin install zstack@zyaoj
```

`zyaoj` is the marketplace name from `.claude-plugin/marketplace.json`.

### Codex

Same idea, with Codex's commands. Codex reads the same `marketplace.json`.

```bash
codex plugin marketplace add ~/code/zstack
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
git -C ~/code/zstack pull
```

Then reload each tool.

- Cursor reads the clone through the link. Run **Developer: Reload Window**.
- Claude Code installs a copy. Run `claude plugin marketplace update zyaoj`, then `claude plugin update zstack@zyaoj`.
- Codex installs a copy. Run `codex plugin add zstack@zyaoj` again.

## Uninstall

```bash
rm ~/.cursor/plugins/local/zstack
claude plugin uninstall zstack@zyaoj
codex plugin remove zstack@zyaoj
```

Your clone stays.
