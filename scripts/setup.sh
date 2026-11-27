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

if command -v claude >/dev/null 2>&1; then
	if claude plugin marketplace list 2>/dev/null | grep -q zyaoj; then
		claude plugin marketplace update zyaoj
	else
		claude plugin marketplace add "$dir"
	fi
	if claude plugin list --json 2>/dev/null | grep -q 'zstack@zyaoj'; then
		claude plugin update zstack@zyaoj
		action=updated
	else
		claude plugin install zstack@zyaoj
		action=installed
	fi
	if ! claude plugin list --json | grep -q 'zstack@zyaoj'; then
		say "Claude Code: zstack is not in claude plugin list after the $action step."
		exit 1
	fi
	say "Claude Code: $action zstack."
else
	say "Claude Code: skipped, because the claude command is not on this machine."
fi

if command -v codex >/dev/null 2>&1; then
	codex plugin marketplace add "$dir"
	codex plugin add zstack@zyaoj
	if ! codex plugin list --json | grep -q '"zstack@zyaoj"'; then
		say "Codex: zstack is not in codex plugin list after the install."
		exit 1
	fi
	say "Codex: installed the current zstack. Start Codex, and trust the zstack hooks on the Hooks need review screen."
else
	say "Codex: skipped, because the codex command is not on this machine."
fi

say "Cursor: run Developer: Reload Window to load the changes."
