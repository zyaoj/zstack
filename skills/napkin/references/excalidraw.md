# Write an Excalidraw file

These rules come from the Excalidraw source: `packages/element/src/types.ts`, `packages/excalidraw/data/restore.ts`, `packages/excalidraw/data/json.ts`, and `packages/common/src/colors.ts`. They cover only what models often get wrong.

## Scene

```json
{
  "type": "excalidraw",
  "version": 2,
  "source": "zstack napkin",
  "elements": [],
  "appState": { "viewBackgroundColor": "#ffffff", "gridSize": 20 },
  "files": {}
}
```

Excalidraw does not open the file unless `type` is `"excalidraw"`.

## Fields on each element

Write all of these. Excalidraw fills missing fields when it opens a file, but a full element does not depend on those defaults.

`id` (unique), `type`, `x`, `y`, `width`, `height`, `angle: 0`, `strokeColor`, `backgroundColor`, `fillStyle: "solid"`, `strokeWidth: 2`, `strokeStyle: "solid"`, `roughness: 1`, `opacity: 100`, `roundness`, `seed` (a different integer for each element), `version: 1`, `versionNonce` (an integer), `index: null`, `isDeleted: false`, `groupIds: []`, `frameId: null`, `boundElements`, `updated: 1`, `link: null`, `locked: false`.

- `roundness` is `{ "type": 3 }` for a rounded rectangle, `{ "type": 2 }` for a diamond or an arrow, or `null` for sharp corners.
- When Excalidraw opens a file, it deletes a shape with zero width and height, and an arrow with fewer than two points.

## Text inside a shape

- The text element has `type: "text"`, `text`, `originalText` (the same text), `fontSize: 20`, `fontFamily: 5` (Excalifont), `lineHeight: 1.25`, `textAlign: "center"`, `verticalAlign: "middle"`, `autoResize: true`, and `containerId` set to the id of the shape.
- The shape lists the text in its `boundElements`: `{ "type": "text", "id": "<text id>" }`.
- Excalidraw does not measure the text again when it opens a file. Set the text `height` to `1.25 × fontSize × lines` and the `width` to about `0.6 × fontSize × characters` of the longest line. Put the text in the center of the shape.

## Arrows

- `type: "arrow"`, `startArrowhead: null`, `endArrowhead: "arrow"`, `elbowed: false`.
- `x` and `y` are the start of the arrow. `points` are relative to `x` and `y`, and the first point is `[0, 0]`. For an arrow from (300, 140) to (500, 140), write `x: 300, y: 140, points: [[0, 0], [200, 0]], width: 200, height: 0`.
- Start and end the arrow at the edges of the shapes, not at their centers.
- Bind both ends: `startBinding` and `endBinding` are `{ "elementId": "<shape id>", "mode": "orbit", "fixedPoint": [0.5001, 0.5001] }`. `fixedPoint` is a ratio of the shape's width and height. Do not use exactly `0.5`, because Excalidraw changes it.
- Each shape at an end lists the arrow in its `boundElements`: `{ "type": "arrow", "id": "<arrow id>" }`.

## Grid

- Put each `x` and `y` on a multiple of 20, the Excalidraw grid size.
- Use one size for shapes of the same kind, such as 200 × 80.
- Keep columns and rows at fixed steps, such as 280 across and 160 down, so that arrows are straight.

## Color

Use the first colors of the Excalidraw palette, which its color picker shows.

| Use | Stroke | Fill |
| --- | --- | --- |
| Plain | `#1e1e1e` | `transparent` |
| Done, good | `#2f9e44` | `#b2f2bb` |
| Waits on you, warning | `#f08c00` | `#ffec99` |
| Failed, risk | `#e03131` | `#ffc9c9` |
| The main path or focus | `#1971c2` | `#a5d8ff` |

Give each color one meaning, and keep most shapes plain.
