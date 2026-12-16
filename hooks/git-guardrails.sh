#!/bin/sh
input=$(cat)
git_cmd='git([[:space:]]+-[^[:space:]]+([[:space:]]+[^-[:space:]][^[:space:]]*)?)*[[:space:]]+'
end='([[:space:]";&|]|$)'

has() {
	printf '%s' "$input" | grep -Eq "$1"
}

block() {
	echo "zstack git-guardrails blocked this command. $1" >&2
	exit 2
}

if has "${git_cmd}push"; then
	if has "${git_cmd}push[^;&|]*[[:space:]]\\+?([^[:space:]\":]*:)?(refs/heads/)?(main|master)${end}"; then
		block "It pushes to main or master. Push a branch, and open a pull request."
	fi
	if has "${git_cmd}push[^;&|]*([[:space:]]--force${end}|[[:space:]]-[a-zA-Z]*f[a-zA-Z]*${end}|[[:space:]]\\+[^[:space:]\"]+)"; then
		block "It force-pushes without a lease. Use --force-with-lease, and only on your own branch."
	fi
	branch=$(git rev-parse --abbrev-ref HEAD 2>/dev/null)
	if [ "$branch" = main ] || [ "$branch" = master ]; then
		block "The current branch is $branch. Push from another branch, and open a pull request."
	fi
fi

if has "${git_cmd}clean[^;&|]*[[:space:]]-[a-zA-Z]*[xX]"; then
	block "It deletes ignored files, such as local settings and secrets. Delete the files you mean by name."
fi

if has "${git_cmd}branch[^;&|]*[[:space:]](-[a-zA-Z]*D[a-zA-Z]*|--force)${end}"; then
	for name in $(git for-each-ref --format='%(refname:short)' refs/heads 2>/dev/null); do
		word=$(printf '%s' "$name" | sed 's/[][\\.*^$+?(){}|]/\\&/g')
		if has "${git_cmd}branch[^;&|]*[[:space:]]${word}${end}" && [ -n "$(git rev-list -1 "refs/heads/$name" --not --remotes --exclude="$name" --branches 2>/dev/null)" ]; then
			block "It deletes $name, which holds commits that are on no other branch and no remote. Push the branch first, or ask the user to delete it."
		fi
	done
fi

if [ -n "$(git status --porcelain 2>/dev/null)" ]; then
	lost="It throws away uncommitted changes. Commit or stash them first."
	if has "${git_cmd}(reset[^;&|]*[[:space:]]--hard|clean[^;&|]*[[:space:]]-[a-zA-Z]*f|checkout[^;&|]*[[:space:]](--|\\.)${end})"; then
		block "$lost"
	fi
	if has "${git_cmd}restore[[:space:]]" && { ! has "${git_cmd}restore[^;&|]*--staged" || has "${git_cmd}restore[^;&|]*([[:space:]]--worktree|[[:space:]]-W)"; }; then
		block "$lost"
	fi
fi

exit 0
