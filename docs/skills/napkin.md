# napkin

[zstack docs](../README.md)

## What it does

The agent shows a result as a table or a diagram. Use it when a picture is faster to read than sentences.

- In Cursor, it follows the Cursor `visualize` skill, then applies the zstack style.
- In Claude Code and Codex, it uses only the forms that the tool can show. Codex shows small Mermaid diagrams. Claude Code shows text diagrams.
- On request, it writes an Excalidraw file and gives you its path.

The style: at most about eight boxes, plain words, one meaning for each color, and no plain lists.

## When to use it

You start it. The agent does not start it.

Use it to see a flow, a comparison, or a status at a glance.

## Use

Start a session. Type the skill name and what to show.

| Tool | Type |
| --- | --- |
| Cursor | `/napkin show the login flow` |
| Claude Code | `/zstack:napkin show the login flow` |
| Codex | `$zstack:napkin show the login flow` |

To get a file, add "as Excalidraw" to your request.

## Open an Excalidraw file

Open the `.excalidraw` file in one of these:

- [excalidraw.com](https://excalidraw.com). Drag the file into the page.
- The Excalidraw extension for VS Code and Cursor. Open the file in the editor.
- The Excalidraw plugin for Obsidian. Put the file in your vault and open it.

## It works if

- You understand the result faster than from the text.
- The diagram has a few boxes with plain words.
- The Excalidraw file opens without errors.

## Builds on

None.
