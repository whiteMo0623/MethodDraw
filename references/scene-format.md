# Editable scene v1

When using the local exporter, keep the JSON scene under `back_up/` as a build input
for the working `.pptx`. The same format also supports SVG export and scene-based
selected-object edits.
Top-level fields include `schema_version: 1`, `id`, `component` (descriptive method identifier),
`style` (`comic`, `roman`, `modern`), `width`, `height`, `scientific_notes` (strings),
`objects` (array). Coordinates are pixels, text boxes use top-left x/y.

Every object has a unique stable `id`, `type`, `role` and optionally `group`,
`locked` (boolean), `semantic_color` (boolean). Supported types:

- `text`: x, y, width, height, text, fontFamily, fontSize, fill, optional bold, italic.
  `align` may be `left` (default) or `center` inside the specified box.
- `rect` / `ellipse`: x, y, width, height, fill, stroke, strokeWidth, optional radius.
- `image`: x, y, width, height, `src` containing the original PNG or JPEG as a
  `data:image/png;base64,...` or `data:image/jpeg;base64,...` URI. No file paths,
  remote URLs, or network fetch are accepted. The frame contains the complete image,
  centered at its original aspect ratio (`fit: "contain"`, also the default).
  Optional `alt`, `src_sha256` (SHA-256 of decoded original bytes), and `provenance`
  (source/generation details) remain attached to the scene. A supplied digest must
  match. Export embeds a native PowerPoint picture and an SVG `<image>` with its
  data URI. Picture ID/name bindings and source metadata are retained in the map.
  Use this type for requested source imagery. Pictures can be moved, resized or
  replaced as a whole. Draw the diagram labels, connectors and schematic marks as
  separate native objects. Native validation verifies each image maps to a `pic`.
- `polyline`: points (global [x,y] pairs), fill (`none` for open lines), stroke,
  strokeWidth, optional closed, dashed, dotted, endArrow. A positive `arrowLength` sets the head length
  in scene units. Placement scales the head with its route. Colors may use RGBA for
  translucent regions. An explicitly modelled arrowhead is a separate object; do not
  also request an automatic head on the same arrow.
- A polyline can also have source, target (object IDs), source_anchor and
  target_anchor (`left`, `right`, `top`, `bottom`, `center`). Then endpoints refer
  to those anchors. Interior points describe a route, not extra semantic nodes.

Fills and strokes can use solid CSS colors or the linear gradient paint used in the
[role-guided search example](../examples/role-guided-search/overview.scene.json).
Gradient stops use offsets from `0` to `100000`.

For example, this connector starts at the right edge of `encoder` and ends at the
left edge of `decoder`. Set the first and last points to the actual edge coordinates.
The scene editor updates the corresponding endpoint when either module moves.

```json
{
  "id": "encoder-to-decoder",
  "type": "polyline",
  "role": "data-flow",
  "source": "encoder",
  "source_anchor": "right",
  "target": "decoder",
  "target_anchor": "left",
  "points": [[150, 60], [220, 60]],
  "stroke": "#334155",
  "strokeWidth": 2,
  "endArrow": true
}
```

Group is a membership label, not an additional shape. Scientific claims and
labels never change merely because a style changes. Sketch trajectories are
illustrative, not samples from an unspecified solver. Default edits preserve
all unselected objects except explicitly reported attached-connector endpoints.

Selection request: `scene_id`, `selected_ids`, `operations` (array), optional
`expected_sha256`. Supported initial operations: `move` with dx/dy and `set`
with properties from fill, stroke, strokeWidth, text, fontFamily, fontSize.
The edit operates on all selected IDs; no numeric PowerPoint ID is accepted
without an exported mapping. Screenshot selections require human/model grounding
to these IDs before executing. An empty or ambiguous selection must fail.

After a direct PPTX edit, reconcile the scene before using it to regenerate the deck.
When moving shapes in PowerPoint, check their connector endpoints.

PPTX page size follows the scene canvas. For an SVG requested at a specific paper
width, pass that width to `build_components.py --paper-width-mm`. The SVG receives
a physical width and proportional height while its view box and scene coordinates
stay the same. [Export commands](../docs/usage.md#导出可编辑-pptx)

The exporter supports repeated `--scene` inputs with matching canvas dimensions.
Its adjacent `.object-map.json` retains the array format and stores per-slide
`scene_sha256`, `source_scene_path`, and `pptx_sha256`, alongside object names and
actual file IDs. Session selection requires these fingerprints to match the current
scene and deck; an older map must not authorize an edit to a newer file.
