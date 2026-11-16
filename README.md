# zstack

Agent skills for Cursor, Claude Code, and Codex. Each skill does one job.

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
3. If `capiche` is not in the `/` menu, close Cursor and start it again.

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

## Learn

Read the [zstack docs](docs/README.md). They show the workflow and each skill.
