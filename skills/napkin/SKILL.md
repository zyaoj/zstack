---
name: napkin
description: Sketch a result as a clean table or diagram in Zhiyuan's style, in Cursor, Claude Code, or Codex, or as an Excalidraw file.
disable-model-invocation: true
---

Show the result as a picture when a picture is faster to read than sentences.

## Draw it in the chat

**In Cursor**, follow Cursor's built-in `visualize` skill, at `~/.cursor/skills-cursor/visualize/SKILL.md`. It picks the form and draws it. Then apply the taste below. If that file is missing, use the limits for Claude Code and Codex.

**In Claude Code and Codex**, there is no `visualize`. Know these limits:

- All three tools show Markdown tables.
- Codex draws Mermaid only in a subset: at most 16 boxes and 24 arrows, labels of at most 40 characters, ids of ASCII letters, digits, and `_`, and flat states. Do not use subgraphs, styles, or `classDef`. Outside this subset, Codex shows the source.
- Claude Code shows Mermaid as source. Draw diagrams with box characters in a `text` block.
- No tool draws a funnel or a sankey. Use text bars.

## Draw it in Excalidraw

When the user asks for Excalidraw, or a diagram is worth keeping or editing, write a `.excalidraw` file and give its path. Write it where the user asks, or else next to the work it explains. Before you write the file, read [references/excalidraw.md](references/excalidraw.md). Keep quick answers in the chat.

## Taste

- Prefer a call flow, a funnel, or a sankey when the data fits one. Use a table to compare.
- Use at most about eight boxes, with a few plain words in each.
- Label things with the words the reader uses, not code names or tags such as "Tests: pass".
- Give each color one meaning, such as green for done and red for failed. Keep the other shapes plain.
- Do not draw a plain list. Draw only what connects or compares.
