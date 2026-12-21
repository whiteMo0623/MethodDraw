<h1 align="center">MethodDraw</h1>
<p align="center"><strong>Turn a paper’s method section into an editable PowerPoint figure</strong></p>
<p align="center">
  <a href="#quick-start">Quick start</a> ·
  <a href="#paper-examples">Paper examples</a> ·
  <a href="#visual-library">Visual library</a> ·
  <a href="#releases-and-licensing">Downloads</a> ·
  <a href="README.md">简体中文</a>
</p>

<p align="center">
  <a href="docs/showcase/sparqt/methoddraw.png"><img src="docs/showcase/sparqt/methoddraw.png" width="900" alt="SparQT quantizes sparse observations into codebook indices, predicts subsequent indices with a Transformer, then looks up the codes to reconstruct physical fields"></a>
</p>
<p align="center"><strong>SparQT</strong> · AAAI 2026 · <a href="docs/showcase/sparqt/method.md">Input Markdown</a> · <a href="docs/showcase/sparqt/methoddraw.pptx?raw=true">Download editable PPTX</a> · <a href="https://ojs.aaai.org/index.php/AAAI/article/download/39897/43858#page=4">Authors’ figure</a></p>

Follow the orange **2** in the figure above. It identifies the nearest codeword and takes the middle slot in `[4, 2, 1]`. The lower panels show how the model predicts new indices, looks up the corresponding vectors and reconstructs the field.

**MethodDraw** is an [Agent Skill](https://agentskills.io/) for research figures. Give it a method description, equations or relevant code. The agent identifies the relationship that best explains the contribution, designs the figure around it and checks the exported slide at publication width. You can edit individual labels, arrows, matrix cells and curves in PowerPoint or ask the agent to continue from your revised slide.

## Quick start

**1. Install the skill.** Send this request to an agent with access to your project files.

> Install the complete MethodDraw repository from https://github.com/whiteMo0623/MethodDraw as a project skill named `methoddraw`. Keep `SKILL.md` and its supporting directories together. Follow your skill directory convention and verify that the entry point is readable. In Codex, install it under `.agents/skills/methoddraw`.

**2. Supply a method.** Attach your `method.md` in a new conversation in the same project or try the [TranAD sample input](docs/showcase/tranad/method.md). You can use this prompt.

> Use `$methoddraw` to design an editable figure for my paper from the attached method. Choose a layout that lets readers follow the data flow and see the main contribution. Illustrate the key computations and keep only the labels and equations needed to read them. Check the rendered slide at a full two-column width of 180 mm. Deliver a single-slide PPTX and flag any assumptions I should verify.

Adjust the width to your venue. For a revision, attach your current deck and specify what to change and what to preserve. Drawing and review require tools that can write and render PowerPoint slides. See the [local setup guide](docs/usage.md) for dependencies.

## Paper examples

The opening figure and the four examples below were drawn in separate Codex sessions using the same prompt and anonymized method descriptions. The sessions had no access to the source PDFs or authors’ figures. Select a figure for the 5,000-pixel-wide preview or download the PPTX to inspect its parts. Values and traces are illustrative.

[Side-by-side comparisons, setup and credits](docs/showcase/README.md) · [Exact drawing prompt](docs/showcase/experiment-prompt.txt)

### TranAD · How does the first error change the second pass?

Follow the orange highlight on the second variable. Its reconstruction error enters the feedback matrix and conditions the second pass. On the right, errors from both passes contribute to a score for each variable, compared with its own threshold.

[![TranAD two-pass reconstruction, error feedback, online scoring and offline training](docs/showcase/tranad/methoddraw.png)](docs/showcase/tranad/methoddraw.png)

PVLDB 2022 · [Input Markdown](docs/showcase/tranad/method.md) · [Download editable PPTX](docs/showcase/tranad/methoddraw.pptx?raw=true) · [Authors’ figure](https://www.vldb.org/pvldb/vol15/p1201-tuli.pdf#page=4)

### S³GM · What keeps the sequence continuous once observations end?

Orange outlines align overlapping frames in adjacent blocks on the left. In the unobserved interval on the right, green dashed outlines mark the last two recovered frames that anchor the next block.

[![S³GM uses a shared frozen model for parallel reconstruction and autoregressive extrapolation](docs/showcase/s3gm/methoddraw.png)](docs/showcase/s3gm/methoddraw.png)

Nature Machine Intelligence 2024 · [Input Markdown](docs/showcase/s3gm/method.md) · [Download editable PPTX](docs/showcase/s3gm/methoddraw.pptx?raw=true) · [Authors’ figure](https://www.nature.com/articles/s42256-024-00938-z/figures/1)

### CrossAD · Which scales are visible and which memories change?

The masks at the top show which scales the encoder and decoder can attend to. Below, the orange path updates only the second prototype. The purple path supplies the full memory bank to the decoder.

[![CrossAD attention masks, period-aware routing, prototype reads and writes, and anomaly scores](docs/showcase/crossad/methoddraw.png)](docs/showcase/crossad/methoddraw.png)

NeurIPS 2025 · [Input Markdown](docs/showcase/crossad/method.md) · [Download editable PPTX](docs/showcase/crossad/methoddraw.pptx?raw=true) · [Authors’ figure](https://arxiv.org/html/2510.12489v1#S3.F2)

### SDIFT · How does an unobserved time step receive guidance?

Trace the two purple dashed arrows from the third time step back to observations at steps two and four. The lower left shows how each source contributes both local guidance and messages to other times.

[![SDIFT functional Tucker fitting, Gaussian process diffusion training, posterior sampling and sensor guidance across time](docs/showcase/sdift/methoddraw.png)](docs/showcase/sdift/methoddraw.png)

NeurIPS 2025 · [Input Markdown](docs/showcase/sdift/method.md) · [Download editable PPTX](docs/showcase/sdift/methoddraw.pptx?raw=true) · [Authors’ figure](https://arxiv.org/html/2505.09284v1#S3.F1)

## Visual library

The 20 components suggest ways to illustrate computations. For quantization, place the distances beside the selected index. For error feedback, align the residual with the input to the next pass. The agent can adapt these ideas to the paper’s variables, data and layout.

| [Nearest codeword](assets/components/quantize.svg) | [Error feedback](assets/components/error-focus.svg) | [Temporal messages](assets/components/temporal-messages.svg) |
| :---: | :---: | :---: |
| ![Codeword distances and selected index](assets/components/quantize.svg) | ![Reconstruction residual and feedback](assets/components/error-focus.svg) | ![Guidance from two observations](assets/components/temporal-messages.svg) |

[All components](assets/README.md) · [Grouped PowerPoint library](assets/visual-library.pptx?raw=true) · [Visualizing equations](references/visual-math.md) · [Composition and review](references/art-direction.md) · [Local edits](references/local-editing.md)

## Releases and licensing

- **[v2.0.0 · Current edition](https://github.com/whiteMo0623/MethodDraw/releases/tag/v2.0.0)** includes the redesigned [skill](SKILL.md), 20 components, five editable examples and local drawing tools.
- **[v1.0.0 · Original edition](https://github.com/whiteMo0623/MethodDraw/releases/tag/v1.0.0)** preserves the earlier workflow, four components and original gallery. [Download the original ZIP](https://github.com/whiteMo0623/MethodDraw/releases/download/v1.0.0/MethodDraw-original-9782b24.zip)

MethodDraw builds on [AstraDraw](https://github.com/IamJerryXu/AstraDraw) by IamJerryXu. Thank you for sharing the original work. The [MIT license](LICENSE) covers original work that MethodDraw contributors have the right to license. See [NOTICE](NOTICE.md) for upstream and third-party materials.

We welcome examples you have permission to share. To report a drawing issue, please include a minimal method description and a screenshot of the affected area in [Issues](https://github.com/whiteMo0623/MethodDraw/issues).
