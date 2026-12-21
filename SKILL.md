---
name: methoddraw
description: Design, draw, critique or revise research-paper method figures for neural architectures, learning algorithms, training and inference. Translate a paper, equations or implementation into a visually distinctive scientific explanation, delivered as editable PowerPoint by default and reviewed at publication width.
license: See LICENSE and NOTICE.md
---

# MethodDraw

Design for a reader seeing this method for the first time. At a glance they should see its organizing relationship, at paper width they should be able to follow the contribution, and on close inspection they should find precise evidence. Protect scientific fidelity and the user's constraints throughout. Let the question determine how much to show. Preserve a coherent visual language across methods.

Resolve resources relative to this `SKILL.md`. Use the user's project `back_up/runs/<figure-id>/` for sketches, scripts, scenes, reviews and earlier drafts. Deliver the reviewed editable `.pptx` unless another format is requested.

- **Critique** the supplied render against the intended use and references. Distinguish scientific accuracy, visible structure and visual quality. Modify files only on request.
- **Revise** the [current deck](references/local-editing.md), preserving user changes and accepted areas. Revisit the composition only where the request or a dependency calls for it.
- **Create or redesign** using the [composition guide](references/art-direction.md) and [visual references](references/visual-style.md). Read both and open the supplied reference or a relevant built-in preview. Use the following decisions as needed, revisiting them when the render suggests a better explanation.

## Find the figure's subject

Identify what the reader needs to understand and what changes compared with an ordinary solution. Trace one actual example or dependency from its inputs through the decisive interaction to the result. Use the supplied method, equations, algorithms and relevant implementation to verify stages, operands, indices, sharing, parameter states and feedback. Preserve uncertainty where sources conflict.

Choose what deserves space, what can remain an interface and what belongs in the caption. Keep enough of the surrounding system to locate the contribution. Make the key relationship visible through the actual data, states or structures involved. Test whether removing a proposed detail changes the reader's understanding.

For a central equation, [draw its mechanism](references/visual-math.md). Reveal what is compared, mixed, selected or updated through a traceable example. Keep the shortest notation that prevents a wrong reading, including axes, signs or conditions that matter. Put derivations, routine losses and explanatory sentences in notes or the caption. If the objective itself is the contribution, show what it acts on and how it changes learning. Cover the equation and check what the graphic alone reveals.

## Let the method organize the page

Decide what should catch the eye, what the reader should follow next and what can recede. Choose a spatial arrangement that exposes the relationship. A comparison may need two equally prominent views. A single change may explain the whole method. Transfer a specific decision from a reference at equal width and adapt it to this method.

Sketch the large shapes, data views and routes at the intended aspect ratio. When different readings compete, compare genuinely different arrangements in rough form. Choose by how clearly the main relationship survives reduction and how easily the reader can follow the evidence. Keep a short design note or annotated sketch in the run directory for substantial work. A confident simple composition needs no alternatives or formal plan.

Use scale, alignment, repetition, contrast and purposeful space to organize detail. Put visual richness into the scientific objects. Give borders, titles and routine operations only the prominence they earn. [Browse the visual library](assets/README.md#可编辑组件) for a matching operation, or reuse individual marks. The library supports native PowerPoint groups, Python and editable scenes. Adapt the data, layout and notation to this method. Drop redundant captions and container headings. Keep auxiliary paths close to their actual targets. [Image exploration](references/design-and-priors.md) and [versioned sessions](references/workflow-session.md) are optional.

## Build and challenge the result

Use a PPTX from the first editable draft. Name and keep diagram text, symbols, marks, shapes and lines individually editable. Keep requested photographs or raster imagery as separate replaceable pictures. Identify schematic examples in the caption or notes and preserve [credits](references/provenance.md). Use the [scene exporter](docs/usage.md#导出可编辑-pptx) with `--workspace` for a separate installation, or an available native tool or library such as PptxGenJS. Honor the user's format and style.

Inspect the **actual exported render** against the reference. At thumbnail size, check whether headings, legends or equations overpower the method. Follow the scientific path at publication width and inspect fine details and editability. Use [review views](docs/usage.md#同宽审图) to isolate the effect of color or lettering. If a secondary topic fills a whole band, try a compact alternative at the same type size. Keep the larger version only for information the reader actually needs. If the contribution only emerges after reading prose, revise the drawing. Protect the legibility of necessary symbols. Re-render changed work. Record concrete evidence and any unresolved limits using the [review criteria](references/art-direction.md#成品图复核). Deliver the figure with a brief explanation of the main design choice and material assumptions.
