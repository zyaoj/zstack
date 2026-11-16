---
name: visualize
description: Show a result as a clean table or diagram that Cursor, Claude Code, and Codex can all show.
disable-model-invocation: true
---

Show the result as a picture when a picture is faster to read than sentences. Pick the form from what the reader must see.

| The reader must see | Use |
| --- | --- |
| Items compared on the same fields | Markdown table |
| Who calls whom, in order | Mermaid `sequenceDiagram` |
| How parts connect, or the steps of a process | Mermaid `flowchart` |
| The states a thing moves between | Mermaid `stateDiagram-v2` |
| How many items are left after each stage | Funnel, as text |
| How a total splits into parts | Sankey, as text |

## Draw it so that each tool shows it

- All three tools show Markdown tables. Keep the cells short.
- Cursor and Codex draw Mermaid. Claude Code shows Mermaid as source. In Claude Code, draw the same diagram with box characters in a `text` block.
- Keep Mermaid in the subset that Codex draws: at most 16 boxes and 24 arrows, labels of at most 40 characters, ids of ASCII letters, digits, and `_`, and flat states. Do not use subgraphs, styles, or `classDef`. Outside this subset, Codex shows the source.
- No tool draws a funnel or a sankey. Draw them in a `text` block. In a funnel, the first stage gets 10 blocks. In a sankey, the total gets 10 blocks. Scale the other bars to it.

```text
Asked    ██████████ 10
Started  ████████    8
Merged   ████        4
```

```text
10 PRs ─┬─ ██████ 6 merged
        ├─ ███    3 open
        └─ █      1 closed
```

## Keep it clear

- Use at most about eight boxes, with a few plain words in each.
- Label things with the words the reader uses, not code names or tags such as "Tests: pass".
- Use only numbers that you have. Never invent a number.
- Do not give a fact two times, in the text and in a picture.
- Do not draw a plain list. Draw only what connects or compares.
