<h1 align="center">MethodDraw</h1>
<p align="center"><strong>From a Markdown method description to an editable PowerPoint figure</strong></p>
<p align="center">
  <a href="#quick-start">Quick start</a> ·
  <a href="#five-paper-redraws">Five redraws</a> ·
  <a href="assets/README.md">Editable components</a> ·
  <a href="README.md">简体中文</a>
</p>

<p align="center">
  <a href="docs/showcase/crossad/methoddraw.png"><img src="docs/showcase/crossad/methoddraw.png" width="880" alt="CrossAD drawn from Markdown with coarse-to-fine reconstruction, cross-window prototype memory, and anomaly scoring"></a>
</p>
<p align="center">CrossAD · NeurIPS 2025 · <a href="docs/showcase/crossad/method.md">Input Markdown</a> · <a href="docs/showcase/crossad/methoddraw.pptx">Download the editable PPTX</a></p>

MethodDraw is an Agent Skill for researchers drawing model architectures, training and inference pipelines, and algorithm diagrams. Given a method description, the agent lays out the modules and data flow, expands the central mechanisms, and reviews the result at the intended publication width.

MethodDraw builds on AstraDraw by IamJerryXu. It extends the workflow for breaking down research methods, reusing editable components, and reviewing finished figures. Thanks to IamJerryXu for sharing the original project. [AstraDraw](https://github.com/IamJerryXu/AstraDraw) · [Provenance and licensing](NOTICE.md)

- **Make the mechanism visible.** Show what goes in, what changes, and what comes out. Use hierarchy, alignment, and connectors to guide the reader.
- **Reuse editable components.** Adapt overview and detail views, matrices, aligned replacements, weighted updates, and temporal writebacks to the method. [Component library](assets/README.md) · [Drawing examples](#resources)
- **Keep the figure editable.** Text, shapes, grid cells, math labels, and arrows are native PowerPoint objects. Photos, when needed, remain individually replaceable.

## Quick start

**1. Install.** Send this one-line prompt to an agent with file access and [Agent Skills](https://agentskills.io/) support. Codex can install it in the current project.

> Install the complete MethodDraw skill from https://github.com/whiteMo0623/MethodDraw as `methoddraw` for the current project, keep `SKILL.md` and its supporting folders together, follow this agent’s skill directory convention (`.agents/skills/methoddraw` for Codex), and verify that the skill entry point is readable.

**2. Draw.** Attach your `method.md` or try the [CrossAD sample input](docs/showcase/crossad/method.md). Send the prompt in a new conversation in the same project. In Codex, you can invoke the skill with `$methoddraw`.

> Use the MethodDraw skill to draw a paper-ready framework diagram from the attached `method.md` and deliver a `.pptx` with individually editable shapes and text.

<details>
<summary>Full paper-figure prompt</summary>

> Use the MethodDraw skill to turn the supplied Markdown method description into a framework figure suitable for publication at a CCF Class A journal or conference. Accurately show the overall architecture, core innovations, and data flow. Prefer modular visual explanations and keep only essential labels, symbols, and equations. Use a compact layout with a clear hierarchy, a visible focal point, and consistent styling. Balance scientific rigor and visual quality. Consult the skill’s examples and components, choose visual elements that fit the method, and check arrow directions, relative sizes, and connections.

[Original Chinese wording](README.md#快速开始)

</details>

## Five paper redraws

A method can be drawn in several valid ways, and visual preferences vary. MethodDraw gives researchers who are facing a blank canvas or have limited design experience a structured, consistently styled, fully editable first draft. Researchers can refine the emphasis, shape the visual style, and polish individual details. These comparisons show how a written method becomes a diagram and how the resulting layout presents modules and data flow.

**Setup.** All five papers were run in isolated Codex workspaces with **GPT-6.2 Sol Max**. Each run received an anonymized `method.md` distilled from the method section and the same drawing prompt. The paper PDF and authors’ figure stayed outside the drawing workspace. Each output is a single-slide PPTX built from native objects. Select a preview to enlarge it or follow the paper panel to the authors’ figure. [Protocol and figure credits](docs/showcase/README.md) · [Exact experiment prompt](docs/showcase/experiment-prompt.txt)

### SDIFT · NeurIPS 2025

| Authors’ figure · arXiv v1 | MethodDraw redraw |
| :---: | :---: |
| <a href="https://arxiv.org/html/2505.09284v1#S3.F1"><img src="docs/showcase/sdift/paper.png" width="420" alt="SDIFT authors’ Figure 1, from arXiv v1"></a> | <a href="docs/showcase/sdift/methoddraw.png"><img src="docs/showcase/sdift/methoddraw.png" width="420" alt="SDIFT framework drawn by MethodDraw"></a> |

Unpacks functional Tucker fitting, Gaussian-process-driven temporal diffusion, and observation-guided posterior reconstruction. [Paper](https://doi.org/10.52202/085713-4458) · [Input Markdown](docs/showcase/sdift/method.md) · [Editable PPTX](docs/showcase/sdift/methoddraw.pptx) · Authors’ preprint, Fig. 1 ([CC BY 4.0](https://creativecommons.org/licenses/by/4.0/))

### SparQT · AAAI 2026

| Published figure link | MethodDraw redraw |
| :---: | :---: |
| <a href="https://ojs.aaai.org/index.php/AAAI/article/download/39897/43858#page=4"><img src="docs/showcase/sparqt/paper-link.png" width="420" alt="SparQT authors’ Figure 1, opens the paper"></a> | <a href="docs/showcase/sparqt/methoddraw.png"><img src="docs/showcase/sparqt/methoddraw.png" width="420" alt="SparQT framework drawn by MethodDraw"></a> |

Organizes spatial quantization, discrete temporal forecasting, and end-to-end inference into three panels that trace the codebook indices. [Paper](https://doi.org/10.1609/aaai.v40i32.39897) · [Input Markdown](docs/showcase/sparqt/method.md) · [Editable PPTX](docs/showcase/sparqt/methoddraw.pptx)

### S³GM · Nature Machine Intelligence 2024

| Authors’ figure · Research Square v1 | MethodDraw redraw |
| :---: | :---: |
| <a href="https://www.researchsquare.com/article/rs-4183330/latest.pdf#page=6"><img src="docs/showcase/s3gm/paper.png" width="420" alt="S³GM authors’ preprint Figure 1, with four panels covering pretraining and generation"></a> | <a href="docs/showcase/s3gm/methoddraw.png"><img src="docs/showcase/s3gm/methoddraw.png" width="420" alt="S³GM framework drawn by MethodDraw"></a> |

Shows unconditional pretraining alongside reconstruction over observed intervals and extrapolation beyond them. [Paper](https://doi.org/10.1038/s42256-024-00938-z) · [Input Markdown](docs/showcase/s3gm/method.md) · [Editable PPTX](docs/showcase/s3gm/methoddraw.pptx) · Authors’ preprint, Fig. 1 ([CC BY 4.0](https://creativecommons.org/licenses/by/4.0/))

### TranAD · PVLDB 2022

| Authors’ figure · PVLDB | MethodDraw redraw |
| :---: | :---: |
| <a href="https://www.vldb.org/pvldb/vol15/p1201-tuli.pdf#page=4"><img src="docs/showcase/tranad/paper.png" width="420" alt="TranAD authors’ Figure 1, showing the two-phase reconstruction"></a> | <a href="docs/showcase/tranad/methoddraw.png"><img src="docs/showcase/tranad/methoddraw.png" width="420" alt="TranAD framework drawn by MethodDraw"></a> |

Follows self-conditioning across two reconstruction passes and expands offline optimization and online detection. [Paper](https://www.vldb.org/pvldb/vol15/p1201-tuli.pdf) · [Input Markdown](docs/showcase/tranad/method.md) · [Editable PPTX](docs/showcase/tranad/methoddraw.pptx) · Authors’ Fig. 1 ([CC BY-NC-ND 4.0](https://creativecommons.org/licenses/by-nc-nd/4.0/))

### CrossAD · NeurIPS 2025

| Published figure link | MethodDraw redraw |
| :---: | :---: |
| <a href="https://arxiv.org/html/2510.12489v1#S3.F2"><img src="docs/showcase/crossad/paper-link.png" width="420" alt="CrossAD authors’ Figure 2, opens the paper"></a> | <a href="docs/showcase/crossad/methoddraw.png"><img src="docs/showcase/crossad/methoddraw.png" width="420" alt="CrossAD framework drawn by MethodDraw"></a> |

Places coarse-to-fine reconstruction, cross-window prototype memory, and anomaly scoring next to one another to make their dependencies visible. [Paper](https://doi.org/10.52202/085713-4605) · [Input Markdown](docs/showcase/crossad/method.md) · [Editable PPTX](docs/showcase/crossad/methoddraw.pptx)

## Resources

- [Skill entry point](SKILL.md) · [Local export and inspection](docs/usage.md)
- [Component library](assets/README.md) · [Role-guided evolutionary search](examples/role-guided-search/README.md) · [Self Forcing](examples/self-forcing/README.md)
- [Composition and review](references/art-direction.md) · [Editing an existing PPTX](references/local-editing.md)

If MethodDraw helps you get to a first draft faster, consider [starring the repository](https://github.com/whiteMo0623/MethodDraw) or sharing it with your lab. Contributions are welcome, including reusable components, examples cleared for public sharing, and [issues](https://github.com/whiteMo0623/MethodDraw/issues) with a minimal input.

The MIT license covers original work that MethodDraw contributors have the right to license. Upstream and third-party materials are subject to their applicable licenses or permission from their rights holders. [MIT](LICENSE) · [Provenance and licensing](NOTICE.md)
