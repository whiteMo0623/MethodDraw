# Selected-object editing

## Ground a selection

Start from the current `.pptx`, including any user edits. Locate the slide and identify
the exact objects in its selection pane or with `afw.py inspect-pptx`. Use the actual
PowerPoint object name or file shape ID. For screenshot feedback, match the marked
area to objects in that slide before editing. Ask if the intended object is ambiguous.

## Edit the current PPTX

Edit the selected native objects and save a new `.pptx` version. Preserve the prior
deck and verify affected connector endpoints, alignment and spacing. Use a scene
edit when the scene and object map match the current PPTX and the edit will preserve
the current layout. After a direct PPTX edit, continue from that deck or reconcile
the scene and re-export before using the scene tools again.

In a scene-based session, `workflow.py selection-request` checks the scene and deck
fingerprints against the map before resolving `--name` or `--shape-id`. Generated
scene IDs are retained as object names. `workflow.py edit` preserves the prior
scene and returns the session to export. [Runnable examples](workflow-session.md#selected-region-feedback)

Record scene_id, selected_ids, expected_sha256 and operations. `selection_edit.py`
applies `{"op":"move","dx":10,"dy":0}` or
`{"op":"set","properties":{"fill":"#345678"}}` to selected objects.
The original file is preserved; use a new output path for each revision.

## Protected scope

Only selected IDs may change, except attached connector endpoints that must follow
moved shapes. Report those connectors separately. Locked objects cannot change.
Scene edits to science-bearing colors require explicit `allow_semantic_color: true`.
Explain any changed mapping. Review edits to scientific text against the source and
inspect for overlap after movement.

## Verify and continue

Render the revised PPTX at the same paper width and compare the changed region and
protected objects. Verify the edited objects remain independently editable in the
current PPTX. When working through a scene, re-export to a new `.pptx` and review its
new map, audit and render.
