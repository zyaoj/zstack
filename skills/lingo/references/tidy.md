# Tidy

Clean up the glossary and the ADRs that exist. Propose every change first, and change nothing until the user confirms.

If the repo keeps its glossary under another name, tidy that file and offer to move it to `GLOSSARY.md`.

## Entries

Check each entry for these problems.

| Problem | Test | Fix |
| --- | --- | --- |
| Dead | A search finds the word nowhere in the code or docs outside the glossary | Remove it, or fold it into the `_Avoid_` of its replacement |
| Duplicate | Two entries name one concept | Merge into the better word. Put the other under `_Avoid_` |
| Drift | The definition disagrees with the code | Rewrite it to match the code, after the user agrees |
| Generic | Not specific to this project | Remove it |
| Bloat | Over two sentences, or holds implementation detail or rationale | Cut to what the thing is. Move rationale into an ADR only if it passes the three tests, otherwise drop it |
| Ambiguous | One word, two meanings | Split into two precise words |

Group the entries that remain under subheadings.

Propose a split into contexts with a `GLOSSARY-MAP.md` when two areas use one word differently, or when one glossary has more than 40 entries. With the split, propose a folder for each existing ADR, as [adr-format.md](adr-format.md) says, and the `docs/adr/README.md` index. Move each file with `git mv`, keep its number, and fix every link to it.

## ADRs

Flag an ADR that the code no longer follows, or that a later ADR contradicts. Propose a new ADR that supersedes it. Never propose to delete one.

In a repo with `GLOSSARY-MAP.md`, also flag these.

- A subfolder of `docs/adr/` or a context in the map that the index does not list.
- A subfolder whose name does not match a context in the map.
- A number used by two ADRs. Give the newer one the next free number and fix its links.

## Confirm

Show every proposed change in one table with the columns entry, problem, and fix. Apply all of them after one confirmation. The user can strike rows first.

Never change what a word means without the user's agreement.
