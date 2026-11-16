---
name: napkin
description: Sketch a result as a clean table or diagram in Zhiyuan's style, in Cursor, Claude Code, or Codex.
disable-model-invocation: true
---

Show the result as a picture when a picture is faster to read than sentences.

## Draw it

**In Cursor**, follow Cursor's built-in `visualize` skill, at `~/.cursor/skills-cursor/visualize/SKILL.md`. It picks the form and draws it. Then apply the taste below. If that file is missing, use the Codex forms below.

**In Claude Code and Codex**, there is no `visualize`. Use these forms:

| The reader must see | Form |
| --- | --- |
| Items compared on the same fields | Markdown table |
| A call flow, how parts connect, or the states of a thing | Mermaid in Codex. Box characters in a `text` block in Claude Code. |
| How many items are left after each stage, or how a total splits | Text bars in a `text` block |

- Codex draws Mermaid only in a subset: at most 16 boxes and 24 arrows, labels of at most 40 characters, ids of ASCII letters, digits, and `_`, and flat states. Do not use subgraphs, styles, or `classDef`. Outside this subset, Codex shows the source.
- For bars, the first stage of a funnel or the total of a sankey gets 10 blocks. Scale the other bars to it.

```text
10 PRs ─┬─ ██████ 6 merged
        ├─ ███    3 open
        └─ █      1 closed
```

- Use only numbers that you have. Do not give a fact two times.

## Taste

- Prefer a call flow, a funnel, or a sankey when the data fits one. Use a table to compare.
- Use at most about eight boxes, with a few plain words in each.
- Label things with the words the reader uses, not code names or tags such as "Tests: pass".
- Do not draw a plain list. Draw only what connects or compares.
