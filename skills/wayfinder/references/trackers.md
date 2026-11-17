# Trackers

Use GitHub issues when the repo has a GitHub remote and `gh` can reach it. Otherwise, use local Markdown files. Say which one you use in your first reply.

## GitHub

Before the first write, run `gh repo view --json nameWithOwner` and check that it names the repo the user means. In a fork, `gh` can pick the upstream repo.

The labels are `wayfinder:map`, `wayfinder:grilling`, `wayfinder:research`, and `wayfinder:task`. An issue cannot use a label that does not exist yet. Create each missing one with `gh label create <name> --force`.

Write each body to a temporary file and pass it with `--body-file`, so the shell keeps the Markdown intact.

| Action | Command |
| --- | --- |
| Create the map | `gh issue create --label wayfinder:map --title <title> --body-file <file>` |
| Create a ticket | `gh issue create --parent <map> --label wayfinder:<type> --title <title> --body-file <file>` |
| Link blocking | `gh issue edit <ticket> --add-blocked-by <blocker>` |
| List the tickets | `gh issue view <map> --json subIssues` |
| See the blockers | `gh issue view <ticket> --json blockedBy`. This lists closed blockers too. |
| Claim | `gh issue edit <ticket> --add-assignee @me` |
| Resolve | `gh issue comment <ticket> --body-file <file>`, then `gh issue close <ticket>` |
| Update the map | `gh issue edit <map> --body-file <file>` |

`--parent` and `--add-blocked-by` need `gh` 2.94 or later. With an older `gh`, ask the user to update it.

## Local Markdown

Keep each effort in `docs/wayfinder/<effort>/`. Create the folder only when you write the map.

- The map is `map.md`.
- Each ticket is `tickets/NN-<slug>.md`, numbered from `01`. A ticket starts with these lines.

	```markdown
	# <title>

	Type: grilling
	Status: open
	Blocked by: 01, 03
	```

- `Status` is `open`, `claimed`, `resolved`, or `closed`. Use `closed` for a ticket past the destination.
- To claim a ticket, set `Status: claimed` and save the file before any other work.
- To resolve a ticket, add the answer under `## Answer` and set `Status: resolved`.
- A ticket is blocked until every ticket in its `Blocked by` line is `resolved` or `closed`.
- Link a map or ticket by its relative path.
