#!/bin/sh
set -eu

dir="$HOME/.cursor/plugins/local/zstack"
pull=1
for arg in "$@"; do
	case "$arg" in
		--no-pull) pull=0 ;;
		*) echo "usage: setup.sh [--no-pull]" >&2; exit 2 ;;
	esac
done

say() {
	printf '%s\n' "$*"
}

if [ -L "$dir" ]; then
	say "$dir is a symlink. Cursor does not load a symlink to a folder outside ~/.cursor/plugins/local. Replace it with a clone."
	exit 1
elif [ -d "$dir/.git" ]; then
	if [ "$pull" = 0 ]; then
		say "Cursor: kept $dir as it is (--no-pull)."
	elif git -C "$dir" rev-parse --abbrev-ref --symbolic-full-name '@{u}' >/dev/null 2>&1; then
		git -C "$dir" pull --ff-only
		say "Cursor: pulled the latest zstack into $dir."
	else
		say "Cursor: kept $dir as it is, because its branch has no upstream to pull from."
	fi
elif [ -e "$dir" ]; then
	say "$dir exists but is not a git clone. Move it away, then run this script again."
	exit 1
else
	mkdir -p "$(dirname "$dir")"
	if command -v gh >/dev/null 2>&1; then
		gh repo clone zyaoj/zstack "$dir"
	else
		git clone https://github.com/zyaoj/zstack.git "$dir"
	fi
	say "Cursor: cloned zstack into $dir."
fi

plugin=z@zyaoj
old_plugin=zstack@zyaoj
claude_home="${CLAUDE_CONFIG_DIR:-$HOME/.claude}"
codex_home="${CODEX_HOME:-$HOME/.codex}"

# A plugin that the marketplace no longer lists can drop out of `plugin list`, so also look on disk.
claude_has() {
	claude plugin list --json 2>/dev/null | grep -q "\"$1\"" ||
		grep -qs "\"$1\"" "$claude_home/plugins/installed_plugins.json"
}
codex_has() {
	codex plugin list --json 2>/dev/null | grep -q "\"$1\"" ||
		[ -d "$codex_home/plugins/cache/${1#*@}/${1%@*}" ]
}

if command -v claude >/dev/null 2>&1; then
	if claude_has "$old_plugin"; then
		claude plugin uninstall "$old_plugin"
		say "Claude Code: removed the old $old_plugin. Type /z:<skill> from now on."
	fi
	if claude plugin marketplace list 2>/dev/null | grep -q zyaoj; then
		claude plugin marketplace update zyaoj
	else
		claude plugin marketplace add "$dir"
	fi
	if claude_has "$plugin"; then
		claude plugin update "$plugin"
		action=updated
	else
		claude plugin install "$plugin"
		action=installed
	fi
	if ! claude_has "$plugin"; then
		say "Claude Code: $plugin is not in claude plugin list after the $action step."
		exit 1
	fi
	if claude_has "$old_plugin"; then
		say "Claude Code: the old $old_plugin is still installed."
		exit 1
	fi
	say "Claude Code: $action zstack."
else
	say "Claude Code: skipped, because the claude command is not on this machine."
fi

if command -v codex >/dev/null 2>&1; then
	if codex_has "$old_plugin"; then
		codex plugin remove "$old_plugin"
		say "Codex: removed the old $old_plugin. Type \$z:<skill> from now on."
	fi
	codex plugin marketplace add "$dir"
	codex plugin add "$plugin"
	if ! codex plugin list --json | grep -q "\"$plugin\""; then
		say "Codex: $plugin is not in codex plugin list after the install."
		exit 1
	fi
	if codex_has "$old_plugin"; then
		say "Codex: the old $old_plugin is still installed."
		exit 1
	fi
	say "Codex: installed the current zstack. Start Codex, and trust the zstack hooks on the Hooks need review screen."
else
	say "Codex: skipped, because the codex command is not on this machine."
fi

if command -v pi >/dev/null 2>&1; then
	pi install "$dir"
	if ! pi list 2>/dev/null | grep -q "$dir"; then
		say "pi: $dir is not in pi list after the install."
		exit 1
	fi
	say "pi: installed zstack. Type /skill:<name> to start a skill. In an open pi session, type /reload."
else
	say "pi: skipped, because the pi command is not on this machine."
fi

say "Cursor: run Developer: Reload Window to load the changes."
