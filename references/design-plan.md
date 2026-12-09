# Assistant-authored design plans

For direct editable drawing, record the reader question, the method structures to
expand, the visible change on an example, and the focal region and relative footprint
of the key views on a rough sketch. Fit the regions to their content for a compact,
information-dense whole, preserving local legibility. For optional
image exploration, the JSON format below records the selected decisions in a form the
prompt compiler can use. [Composition sketch](art-direction.md#先做版面草图)

A design plan records decisions made after the assistant reads the scientific
brief and inspects any selected images. The compiler checks the recorded structure
and turns it into concrete drawing instructions. It does not read a paper, infer
its method, verify equations, or decide that a reference mechanism is scientifically
compatible. The assistant must check every source statement and visual encoding
against the paper before preparing the plan, and inspect the generated figure
afterward. A passing structural check is not scientific or aesthetic approval.

## Compile one selected composition

Run this fictional teaching example from the project directory. The brief and plan are self-contained. [Scientific brief](../docs/samples/design-plan/brief.json) · [Design plan](../docs/samples/design-plan/plan.json)

```sh
python3 scripts/afw.py priors --brief docs/samples/design-plan/brief.json --design-plan docs/samples/design-plan/plan.json --output-dir back_up/runs/design-plan-stacked/priors
python3 scripts/afw.py priors --brief docs/samples/design-plan/brief.json --design docs/samples/design-plan/plan.json --layout side-by-side --output-dir back_up/runs/design-plan-side/priors
```

`--design` and `--design-plan` are equivalent. Without `--layout`, the compiler uses
`recommendation`; an explicit layout ID overrides that choice. Each invocation
compiles exactly one composition into one generation prompt. Alternative layouts
in the plan are choices, not instructions to put two candidate figures into one
image. One layout is sufficient; the example contains two to demonstrate selection.

`--style` defaults to `style.profile`. An explicit style must agree with the plan.
Use `--layout` with a plan. A reference pack can use selected images on their own.
Choose a fresh output directory.

For inspected registered references, add one `--reference-id ID` per image and
assign all of them in `reference_jobs`. Existing reference permissions and approval
checks still apply; this option does not grant upload or publication permission.
With a design plan, supply every attached image through `--reference-id` and assign
it a reference job. A plan without references uses `reference_jobs: []`, and its
image input omits `referenced_image_paths`.

The command writes a readable `prompt.txt`, matching `image-tool-input.json`, and
`manifest.json`. It does not call image generation. The manifest records the exact
brief digest, `design_plan_sha256`, chosen `layout_id`, actual image references,
and the prepared-not-generated status. The prompt translates regions, emphasis,
connections, zoom pairs, reference jobs, and visual grammar into instructions;
it does not merely append the plan as JSON. Specific fonts and palette assignments
take precedence over generic style examples.

## Complete version 1 fields

All fields listed below are required unless explicitly marked optional. Strings
must be nonempty. Arrays may be empty only where stated. Additional fields are not
interpreted by the compiler; keep essential design decisions in the documented
fields. See [the runnable plan](../docs/samples/design-plan/plan.json) for the exact nesting.

| Top-level field | Value and purpose |
| --- | --- |
| `version` | Integer `1`. |
| `reader_question` | The question the reader should answer by looking at the figure. |
| `main_message` | One concrete conclusion that the composition makes visible. |
| `brief_sha256` | SHA-256 of the exact scientific brief file bytes. Any file change, including formatting, requires a reviewed new binding. |
| `method_graph` | The nodes and scientific connections selected for this figure. |
| `mechanism_traces` | Optional visible changes for the key operations. Each entry follows the same subject from its operands or initial state to the result. |
| `layouts` | One or more alternative compositions, each with an ID and regions. |
| `recommendation` | ID of one existing layout, used unless `--layout` overrides it. |
| `reference_jobs` | Assignments for actual selected images; empty when there are none. |
| `style` | Specific typography, color roles, line roles, and operator meanings. |
| `omit` | Deliberate omissions with their scientific source and reason; may be empty. |
| `review_focus` | One or more region-specific questions for checking the candidate. |

Each `mechanism_traces` entry names a `node_id` in `method_graph.nodes`. Write the
tracked `subject`, `before` (initial state or operands), `operation`, `after` (the
result), `encoding` for making correspondence visible, and scientific `source`.
Set `evidence` to `schematic`, `derived` or `reported`. Use comparable identities,
coordinates and scales where the drawing supports a comparison. Schematic traces
illustrate the operation and are identified in the caption. Derived traces follow
the source equations. Reported examples retain the supplied evidence and labels.
Check the trace in the finished image as well as the plan.

### Scientific brief binding

The brief is a JSON object with nonempty text `title`, `scientific_source`, and
`mechanism`; `must_show` is a nonempty text list and `must_not_show` is a text list
that may be empty. It is the scientific authority supplied to generation.

After checking that the design still matches the brief, obtain its digest with:

```sh
shasum -a 256 docs/samples/design-plan/brief.json
```

Copy the digest into `brief_sha256` when authoring or updating the plan. A digest
only binds file versions; it does not establish that a claim is true. Do not refresh
it to bypass a mismatch without reviewing the changed science and design.

### `method_graph`

Include the objects and connections needed for the reader question and the method's
characteristic design. Expand core internal structure and interactions where the
scientific source supports them. Give routine blocks compact interfaces and record
relevant off-figure detail in `omit`. A familiar backbone or interface may itself be
central to the contribution; assign its detail according to its role in this method.

`nodes` is a nonempty array of objects:

- `id`: unique node ID.
- `label`: short identifier. Use it as visible text where it helps the reader
  identify the object or operation.
- `source`: equation, section, or supplied scientific statement supporting this node.
- `emphasis`: `primary`, `support`, or `context`; respectively dominant, subordinate,
  or compact context in the drawing.
- `representation`: natural-language drawing instructions grounded in the node's
  meaning. Describe matrix shapes, alignment, grouping, or other visible structure
  directly, including which internal units and relationships need to be visible.
  There is no fixed classification such as a mandatory matrix icon type.
  If a node appears at two scales, explain how its overview and detail differ.

`edges` is an array that may be empty. Each edge has unique `id`, existing node IDs
`from` and `to`, `kind` (`data`, `conditioning`, or `feedback`), `meaning` describing
the scientific relationship, and `source` supporting that relationship. Feedback
is drawn as a labeled return arrow distinct from forward data flow. The required
line-role fields cover data, conditioning, and zoom; no feedback style field is
required. Do not represent an enlarged view as a graph edge: it is not a scientific
transition or another execution of the operation.

### `layouts`

Each layout has:

- `id`: unique layout ID; `name`: short composition description.
- `reading_order`: nonempty ordered list of existing node IDs, without repetitions.
  Use it for the main visual narrative, including paired views when appropriate.
  Scientific arrows come from `method_graph.edges`.
- `regions`: nonempty array of region objects. Each has `id`, `purpose`, nonempty
  `node_ids`, `placement` in clear spatial language, and `scale_priority` of `large`,
  `medium`, or `small`. Region IDs are unique within a layout; different layouts can
  reuse region IDs so reference jobs and review questions remain applicable.
  Each selected node appears in at least one region of every layout. Use placement
  to specify aligned views, nested groups, tight region boundaries and necessary
  local clearances. Use scale to prioritize core structures and mechanism views
  within a compact, information-dense whole. Fit a flexible canvas to supported
  content; preserve a user-specified fixed canvas and organize the regions within it.
- `zoom_links`: array of overview/detail pairings; may be empty. Each object has
  `source_node`, `target_region`, `treatment: "paired-no-arrows"`, and `meaning`.
  The source node must appear both in the target region and in at least one other
  overview region. This establishes that the detail shows the same operation.
  The compiler requires the stated treatment and disallows duplicate pairs. Describe
  matching identifiers, non-directional guides or another clear visual pairing in
  `style.line_roles.zoom`.
- `tradeoff`: what the composition gains or gives less space to.
- `reason_to_choose`: why this arrangement fits the reader question and use case.

All candidate layouts are structurally checked. Reference assignments and review
questions are then checked against the selected layout. If choosing another layout
makes their region IDs invalid, update those decisions rather than silently losing
their meaning. Only the selected layout enters the prompt.

### `reference_jobs`

Each job contains `reference_id` matching a real explicit `--reference-id`, a
nonempty `borrow` list of specific visual features, a `do_not_borrow` list that may
be empty, and nonempty `for_regions` listing regions in the selected layout.
Every actual input image needs at least one job; one reference may have several
jobs. Attachment order determines the image numbers used in the compiled prompt.

Name concrete features such as typography, paired framing, spatial organization,
or an explicitly checked mechanism. An image's text, labels, equations, or topology
do not supply unstated paper meaning. The compiler enforces identity and region
coverage; the assistant must inspect the image and judge scientific compatibility.

### `style`

- `profile`: `comic`, `roman`, or `modern`.
- `labels_font` and `math_font`: requested typefaces or precise typography instructions.
- `palette`: nonempty list of objects with `role`, `fill`, `stroke`, and `meaning`.
  Roles must be unique; fills and strokes are text, usually explicit hex colors.
  Each role must carry a clear consistent meaning. Different roles may use the same
  hex value; the validator does not invent or infer their scientific meaning.
- `line_roles`: object with text fields `data`, `conditioning`, and `zoom`. Declare
  distinguishable line treatments. Zoom describes pairing with no arrows and must
  not suggest a new computation. Natural-language style accuracy needs review.
- `text_policy`: concrete limits on label length, equations and captions, with
  readable labels and local clearances at publication width. Achieve overall density
  through composition and structure, while keeping type legible.
- `operator_legend`: array of objects with unique `symbol` and its `meaning`; may be
  empty. Only include operators justified by the scientific brief.

### Omissions and review

Each `omit` object has `item`, `reason`, and `source`. Record why excluding a real
detail improves this figure without changing its scientific account.

Each `review_focus` object has `region` naming a selected region and `question`
about a visible property that needs inspection. Together, the questions should
cover scientific explanation, visible method structure, and visual finish. Ask
about concrete regions: whether a state can be traced through an operation, whether
the core module exposes its source-supported internal interactions, or whether the
intended focal region remains dominant at print width. Check whole-figure fullness
and local readability together, including idle areas or crowded labels and ports.
Include the relevant reference comparison when one is selected. Use these questions to inspect the render and keep
them outside the artwork. These decisions fit the existing version 1 fields and
do not require extra schema fields or fixed numbers of regions or review questions.

## What validation guarantees

Bad versions, stale brief bindings, invalid enum values, duplicate IDs, unknown
endpoints, uncovered nodes, inconsistent zoom pairs, unmatched image assignments,
invalid selected regions, and explicit style conflicts are rejected before an
output directory is created. This verifies usable instructions and their binding.
It does not verify whether the assistant understood the paper, whether the proposed
composition is good, or whether image generation obeyed it. Those judgments remain
part of reading the source, making the design, and reviewing the actual result.
