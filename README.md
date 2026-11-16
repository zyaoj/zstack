# zstack

Zhiyuan's code factory. A Cursor plugin that grows one small idea at a time, so every piece has a reason you can name.

The roadmap lives in the Bot project's Context as `docs/zstack-roadmap.md`. Each step on it lands here as one PR.

## Layout

```
zstack/
├── .cursor-plugin/
│   └── plugin.json       # the manifest. Cursor needs only "name".
└── skills/
    └── restate/
        └── SKILL.md      # one skill. Frontmatter plus instructions.
```

Cursor finds skills in `skills/<name>/SKILL.md` by default. The folder name and the `name` field match.

## Install from this private repo

Cursor loads any plugin folder under `~/.cursor/plugins/local/`. A symlink to your clone means a `git pull` updates the plugin.

1. Clone the repo. `gh` uses your GitHub login, so the private repo works without extra setup.

	```bash
	gh repo clone zyaoj/zstack ~/code/zstack
	```

2. Link the clone into Cursor's local plugin folder.

	```bash
	mkdir -p ~/.cursor/plugins/local
	ln -s ~/code/zstack ~/.cursor/plugins/local/zstack
	```

3. In Cursor, open the command palette and run **Developer: Reload Window**. If the plugin still does not show, quit and reopen Cursor.

## Try it

1. Open a new Agent chat.
2. Type `/` and look for `restate` in the menu. If it is there, the plugin loaded.
3. Pick `restate`, then type a task, for example `add a dark mode toggle to my blog`.

You see a short restatement of the goal and the smallest change that meets it. The agent edits no files and runs no commands in that turn.

`restate` fires only when you type it, because its frontmatter sets `disable-model-invocation: true`. Without that line, the agent could pick the skill on its own whenever the description matches.

## Update

```bash
git -C ~/code/zstack pull
```

Then run **Developer: Reload Window** again.

## Uninstall

```bash
rm ~/.cursor/plugins/local/zstack
```

This removes the link only. Your clone stays.
