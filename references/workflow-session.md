# Persistent figure work

Use this session helper when building from a MethodDraw scene across turns or
keeping selected-edit history. It tracks the current editable `.pptx` alongside
its matching build inputs. For direct edits to a PPTX supplied by the user, follow
[selected-object editing](local-editing.md) and work from the current deck.

## Start or resume

When installed separately, run from the drawing project and pass the project
directory **before** each session subcommand, for example
`python3 "$methoddraw_dir/scripts/workflow.py" --workspace "$PWD" status --run back_up/runs/my-figure`.
Use `--workspace "$PWD"` for the scene exporter as well. For the optional
`afw.py` and `reference_registry.py` CLIs, use `--root "$PWD"` before the subcommand.

Use a new directory under `back_up/`. Prepare a brief with `title`, `scientific_source`,
`mechanism`, `must_show` and `must_not_show`. Add `paper_width_mm` when the manuscript
width is known. Link the actual method source with `--role source`.

```sh
python3 scripts/workflow.py init --run back_up/runs/my-figure --brief back_up/brief.json
python3 scripts/workflow.py add --run back_up/runs/my-figure --id paper-v1 --role source --path /absolute/path/to/method.tex
python3 scripts/workflow.py status --run back_up/runs/my-figure
```

Read `status` before resuming. Register new versions of changed sources or references
with `add ... --replaces old-id`. If the brief changes, start a new session. Existing
`.local/` sessions can still be resumed in place.

## Register and verify the editable PPTX draft

Draw directly from the paper. Register a reference or a raster candidate only when it
informs the work, via `add --role reference` or `add --role candidate`. See
[reference preparation](design-and-priors.md) if you need to retrieve or attach images.

```sh
run_dir=back_up/runs/my-figure
scene="$run_dir/figure-v1.scene.json"
deck="$run_dir/output/figure-v1.pptx"
python3 scripts/workflow.py add --run "$run_dir" --id scene-v1 --role scene --path "$scene"
node scripts/export_components.mjs --scene "$scene" --output "$deck" --build-dir "$run_dir/build"
python3 scripts/workflow.py add --run "$run_dir" --id deck-v1 --role pptx --path "$deck" --slide 1
python3 scripts/workflow.py add --run "$run_dir" --id preview-v1 --role preview --path "$run_dir/output/figure-v1-previews/my-figure.png"
python3 scripts/workflow.py validate-native --run "$run_dir"
```

The example scene has ID `my-figure`. Use the actual scene ID for the rendered
PNG filename. Keep the corresponding `.object-map.json` beside the staged PPTX.
Review the actual PPTX render at manuscript width. For a requested SVG, register
it with `--role svg` and review its render at the same width. [PPTX export](../docs/usage.md#导出可编辑-pptx)

## Review and acceptance

```sh
python3 scripts/workflow.py check --run back_up/runs/my-figure --kind scientific --evidence 'Which nodes, paths and notation were checked against the method'
python3 scripts/workflow.py check --run back_up/runs/my-figure --kind visual --paper-width-mm 170 --evidence 'Which relationship stands out, which visible transformation can be followed at this width, and what changed after the reference comparison'
```

Use `--verdict fail` for an unresolved issue. These entries record your review of specific
files. Replace the illustrative evidence text with observations about the actual
render. Cover scientific explanation, visible method structure, and visual finish
across the scientific and visual entries; use the existing check kinds. Assess
the first impression and local readability together. Name the relationship the
composition makes visible and any remaining ambiguity or correction. Follow the
[render checks](art-direction.md#成品图复核) when recording evidence. Native-object
validation checks object and text correspondence. Verify actual editing and rendering separately.
Replace `170` with the manuscript width, matching `paper_width_mm` if specified in
the brief. Record a trial width as provisional when the paper width is unknown. Share
the checked PPTX for feedback. Use `approve --id scene-v1 --user-evidence '...'` only
when the user actually accepts the figure for that version.

## Selected-region feedback

Read [selected-object editing](local-editing.md) to ground the change in the current
PPTX. For a scene-based edit, use an exact verified name or a matching native
`--shape-id` from that file. Multiple IDs are supported.

```sh
python3 scripts/workflow.py selection-request --run back_up/runs/my-figure --name target-label --operation '{"op":"move","dx":0,"dy":8}' --output back_up/runs/my-figure/move-label.json
python3 scripts/workflow.py edit --run back_up/runs/my-figure --request back_up/runs/my-figure/move-label.json --id scene-v2
```

Use the new scene in `edits/` to export a new `.pptx`. Inspect the changed area and
protected objects, then record the result with `check --kind selection --evidence '...'`.
Register the revised PPTX and its render and rerun the checks for that version.
