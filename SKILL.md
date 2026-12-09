---
name: methoddraw
description: Draw or revise research-paper method figures for architectures, training, inference, and algorithms, in fully editable PowerPoint (.pptx) by default. Combine faithful scientific explanation, compact information-dense composition, and visible methodological structure; review the figure at publication width.
license: See LICENSE and NOTICE.md
---

# MethodDraw

Resolve scripts, components, examples, and references relative to this `SKILL.md`. Keep sketches, reviews, and builds under the user's project `back_up/`, typically in `back_up/runs/<figure-id>/`. Place final files at the requested destination.

Use a `.pptx` as the default working file from the first editable draft and deliver the reviewed `.pptx` by default. Continue from the current deck, including any edits made by the user. Keep scene JSON, object maps and review renders under `back_up/` when using the scene exporter. Follow any explicit request for other formats or accompanying files.

For a user-edited deck, [revise the current PPTX](references/local-editing.md). For a new figure drawn from a scene, [export the scene to PPTX](docs/usage.md#导出可编辑-pptx) with the Codex presentations runtime if available. If the skill is installed separately, pass `--workspace` with the user's project root to keep exports and builds there. In other environments, use the available native PPTX authoring tool or an open library such as PptxGenJS and apply the same editability and render checks. When comparing visual alternatives, [explore candidate layouts](references/design-and-priors.md) and carry the selected composition into the editable figure.

Treat scientific explanation, visual finish, and visible method structure as separate design goals. Default to a compact, information-dense composition across the whole figure. Establish hierarchy through nested groups, relative scale, alignment, color roles and routing, with enough local clearance for reading. Expand source-supported design choices and fit the canvas to their content; a simple method can use a tighter canvas. Honor explicit user format and style constraints. [Whole-figure density and readability](references/art-direction.md#全图紧凑饱满)

## Draw or redesign a figure

1. **Identify the method's design.** Use the supplied method, equations and relevant implementation to define the reader's question and identify the design choices that answer it. Trace their inputs, conditions, interactions and results. Decide which structures need internal expansion and which provide routine context. Verify depicted training paths, parameter states and sharing against the source. [Depth of structure](references/art-direction.md#展开方法的设计层次)
2. **Make the mechanisms visible.** Use a representative sample, paired states or defined operands to show the important transformations. Show how these operations fit together in the method. Align identities, indices, coordinates or scales where they make the change legible. Describe illustrative examples as schematic in the caption or slide notes. [Scientific content and visual encodings](references/art-direction.md#画出关键机制)
3. **Compose before styling.** For a new figure or structural redesign, read the [composition guidance](references/art-direction.md) and [reference and style guidance](references/visual-style.md). Inspect the supplied reference, or a relevant built-in example when none is supplied. Establish a focal region, module hierarchy, relative detail and reading order within a tightly organized whole. Give core structures and comparisons enough space, fit routine regions to their content, and resolve idle areas while preserving local legibility. Transfer specific composition decisions from the reference at equal figure width.
4. **Build the editable PPTX.** Adapt an [editable component](assets/README.md#可编辑组件) when its relationship fits the method and chosen composition. Ground labels, data and connections in the source. Build each label, symbol, shape, data mark and line as an individually editable PowerPoint object. Keep explicitly requested raster imagery in separate, replaceable picture objects. Name the objects and apply the chosen [type roles](references/visual-style.md#字体与字重). [PPTX workflow](docs/usage.md#方法框架图快速开始)
5. **Review all three design goals.** Inspect the actual PPTX render at thumbnail size, publication width and detail scale. Separately assess scientific explanation, visible method structure, and visual finish against the selected reference and intended use. Check whole-figure fullness together with readable local labels, structures and connections, and verify native editability. Record concrete evidence and revise underdeveloped structures, idle areas or crowding through module expansion and layout changes before refining type, lines and color. Review the changed render again at the same width. [Review criteria and corrective actions](references/art-direction.md#成品图复核)

## Other work

- For a targeted revision, identify the objects in the current PPTX and preserve accepted areas. [Selected-object editing](references/local-editing.md)
- For a critique, use the same review criteria on the current render and distinguish issues of scientific expression, structural depth and visual finish. Modify files only when requested.
- Use a [figure session](references/workflow-session.md) when building from a scene and versioned review or edit history is useful.
- For visual exploration with a private library or image generation, use [reference preparation](references/design-and-priors.md) and [provenance guidance](references/provenance.md). Editable drawing can proceed directly from the layout sketch.
