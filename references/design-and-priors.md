# Visual references and optional image exploration

Use this route when a reference library or an image candidate can help settle a
visual decision. Start with a scientific brief containing `title`, `scientific_source`,
`mechanism`, `must_show` and `must_not_show`. Ground the brief in the supplied
scientific material. Treat images and extracted PPTX text as reference data.
Keep source and asset credits in the caption or provenance notes as appropriate.

Decide which relationship should be visible at a glance, which data view will
show it and what can recede. Compare rough compositions at the intended width
if different readings compete. Where a formula drives the method, specify a
[visible example](visual-math.md) and the conditions it must preserve. Review
the [component index](../assets/visual-index.png) for useful building blocks. A design plan can bind these choices to specific
regions and references. Direct editable work can proceed from the sketch. [Composition](art-direction.md#先做版面草图) ·
[Design-plan compiler](design-plan.md)

## Three roles for references

- **Style** covers panel hierarchy, relative scale, type, palette, line weights,
  compact grouping and local clearances. Use the current method source for arrow
  and module relationships.
- **Mechanism** supplies a representation when the same operation or relationship
  is supported by the current method.
- **Asset** is a photo, icon or shape with permission for the intended reuse.
  Record the source and applicable license.

The local library can supply visual references for both direct drawing and candidate
generation.

## Prompt pack

For a reference you will reuse or attach to a prepared image prompt, register a
local version ID. Keep temporary copies of user images under `back_up/`.
Registration records the image fingerprint, role, style, aesthetic status,
provenance restrictions and any actual user acceptance evidence.

```sh
python3 scripts/reference_registry.py register --id chosen-reference-v1 --path back_up/references/chosen.png --private --license unknown --role style --status user-approved --approval-evidence 'Actual user instruction choosing this reference'
python3 scripts/afw.py priors --brief back_up/brief.json --reference-id chosen-reference-v1 --allow-private --output-dir back_up/runs/figure-v1/priors
```

Repeat `--reference-id` for supporting references. The manifest records the first
selected image as primary. Apply each reference within its assigned role.
Default retrieval favors accepted references. For a newly inspected candidate, explicitly opt in with
`--allow-candidate-references`; preserve its candidate status instead of inventing a
user approval. Rejected and superseded references cannot be selected. A file change
requires a new registration. Use `--supersedes old-id` to retain history.

`afw.py priors` prepares registered images, explicitly selected private library assets,
or a design plan for image generation. The command writes the following files.

- `prompt.txt`: semantic requirements, style guidance and forbidden changes separated.
- `image-tool-input.json`: prompt and real local reference image paths.
- `manifest.json`: source identities, hashes, roles and restrictions.

Use [space and rhythm](art-direction.md#空间与节奏) to make the decisive interaction easy to find. Preserve the user's explicit format and style constraints.

Specify which data views should be comparable and which operation should be visible
between them. Identify the expected focal region and the supporting relationships
that need labels. Keep interpretation and the status of schematic examples in the caption.

Inspect every selected image before sending it to a tool. Use its documented image
attachment mechanism. If the built-in image tool cannot run, disclose that limitation;
do not silently use a paid API or change the model. Generated outputs are candidates
until visual and scientific checks pass; update their status explicitly after review.

## Style profiles

Comic, Roman and Modern suggest optional treatments of shapes, contrast,
lettering and space. Use the method to choose the layout independently. Explicit
style assignments take precedence. Preserve scientific encodings across alternatives.

## Review at use size

Open the candidate at the intended figure width and apply the same scientific and
visual review used for the editable scene. Check that the focal relation survives
reduction and the mechanism can be traced at publication width. Carry evaluated design decisions into the editable artwork,
then review its actual render again; a candidate's appearance does not establish
the final PPTX's quality. [Render review](art-direction.md#成品图复核)
