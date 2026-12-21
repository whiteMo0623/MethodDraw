# Paper figures · 论文案例

[中文首页](../../README.md) · [English home](../../README.en.md) · [实际提示词 / Exact prompt](experiment-prompt.txt) · [原版案例 / Original gallery](https://github.com/whiteMo0623/MethodDraw/blob/v1.0.0/README.md)

## Comparisons · 原图对照

左栏链接到作者的图。SparQT 和 CrossAD 提供论文入口，另外三例按下方署名与许可展示。右栏是 MethodDraw 从匿名文字输入绘制的结果。点击右图可放大。

The left column links to the authors’ figures. SparQT and CrossAD use link cards. The other three figures are reproduced under the terms listed below. The right column shows the output from an anonymized method description. Select a preview to enlarge it.

### SparQT · AAAI 2026

| Fig. 1 · 论文入口 / Open paper | MethodDraw · 738 个原生对象 / native objects |
| :---: | :---: |
| <a href="https://ojs.aaai.org/index.php/AAAI/article/download/39897/43858#page=4"><img src="sparqt/paper-link.png" width="420" alt="SparQT · Fig. 1 · 论文入口 / Open paper"></a> | <a href="sparqt/methoddraw.png"><img src="sparqt/methoddraw.png" width="420" alt="SparQT · MethodDraw"></a> |

[输入 Markdown / Input](sparqt/method.md) · [高分辨率预览 / PNG](sparqt/methoddraw.png) · [可编辑幻灯片 / PPTX](sparqt/methoddraw.pptx?raw=true)

### TranAD · PVLDB 2022

| Fig. 1 · PVLDB · CC BY-NC-ND 4.0 | MethodDraw · 648 个原生对象 / native objects |
| :---: | :---: |
| <a href="https://www.vldb.org/pvldb/vol15/p1201-tuli.pdf#page=4"><img src="tranad/paper.png" width="420" alt="TranAD · Fig. 1 · PVLDB · CC BY-NC-ND 4.0"></a> | <a href="tranad/methoddraw.png"><img src="tranad/methoddraw.png" width="420" alt="TranAD · MethodDraw"></a> |

[输入 Markdown / Input](tranad/method.md) · [高分辨率预览 / PNG](tranad/methoddraw.png) · [可编辑幻灯片 / PPTX](tranad/methoddraw.pptx?raw=true)

### S³GM · Nature Machine Intelligence 2024

| Fig. 1 · Research Square v1 · CC BY 4.0 | MethodDraw · 1,704 个原生对象 / native objects |
| :---: | :---: |
| <a href="https://www.researchsquare.com/article/rs-4183330/latest.pdf#page=6"><img src="s3gm/paper.png" width="420" alt="S³GM · Fig. 1 · Research Square v1 · CC BY 4.0"></a> | <a href="s3gm/methoddraw.png"><img src="s3gm/methoddraw.png" width="420" alt="S³GM · MethodDraw"></a> |

[输入 Markdown / Input](s3gm/method.md) · [高分辨率预览 / PNG](s3gm/methoddraw.png) · [可编辑幻灯片 / PPTX](s3gm/methoddraw.pptx?raw=true)

### CrossAD · NeurIPS 2025

| Fig. 2 · 论文入口 / Open paper | MethodDraw · 746 个原生对象 / native objects |
| :---: | :---: |
| <a href="https://arxiv.org/html/2510.12489v1#S3.F2"><img src="crossad/paper-link.png" width="420" alt="CrossAD · Fig. 2 · 论文入口 / Open paper"></a> | <a href="crossad/methoddraw.png"><img src="crossad/methoddraw.png" width="420" alt="CrossAD · MethodDraw"></a> |

[输入 Markdown / Input](crossad/method.md) · [高分辨率预览 / PNG](crossad/methoddraw.png) · [可编辑幻灯片 / PPTX](crossad/methoddraw.pptx?raw=true)

### SDIFT · NeurIPS 2025

| Fig. 1 · arXiv v1 · CC BY 4.0 | MethodDraw · 1,461 个原生对象 / native objects |
| :---: | :---: |
| <a href="https://arxiv.org/html/2505.09284v1#S3.F1"><img src="sdift/paper.png" width="420" alt="SDIFT · Fig. 1 · arXiv v1 · CC BY 4.0"></a> | <a href="sdift/methoddraw.png"><img src="sdift/methoddraw.png" width="420" alt="SDIFT · MethodDraw"></a> |

[输入 Markdown / Input](sdift/method.md) · [高分辨率预览 / PNG](sdift/methoddraw.png) · [可编辑幻灯片 / PPTX](sdift/methoddraw.pptx?raw=true)

## Experimental setup · 实验设置

五例来自 2026 年 12 月 19 日的 Codex 复测，记录的模型为 GPT-6.3 Astra，推理强度为 Max。每次使用独立会话、一份匿名 `method.md` 和[同一条提示词](experiment-prompt.txt)，关闭联网、历史和记忆。测试副本保留 3 套通用示例和 20 个组件，移除了同题案例、SparQT 专例及相关索引。绘图会话看不到论文 PDF 或作者原图。首页的快速开始提示词供日常使用。

Each case comes from a separate Codex session on 19 December 2026. The run log identifies GPT-6.3 Astra with Max reasoning effort. Each session received one anonymized `method.md` and the [same prompt](experiment-prompt.txt), with network access, history and memory disabled. The test copy kept three general examples and 20 components. It excluded the gallery, the separate SparQT reference and their index entries. The paper PDFs and authors’ figures were unavailable. The quick-start prompt on the home page is a usage example.

每组只下达一次绘图请求，发布时沿用原始输出。PNG 由 LibreOffice 和 Poppler 从 PPTX 导出，宽度均为 5000 像素。公开副本清除了 PPTX 的作者和最后修改者字段。对象数统计组内的形状与连接线，不重复计算组容器。五页均未嵌入图片。已在内存副本中验证文字与图形可分别编辑、保存和重开，未用桌面版 Microsoft PowerPoint 实测。图中曲线、场分布与数值均用于机制示意。

Each session received a single request. The gallery preserves the resulting artwork. LibreOffice and Poppler rendered each PPTX to a 5,000-pixel-wide PNG. Creator and last-modified-by fields were cleared in the public decks. Counts include shapes and connectors inside groups, excluding group containers. None of the five slides contains embedded pictures. Text and shape edits survived a save and reload on in-memory copies. Desktop Microsoft PowerPoint was not tested. Curves, fields and values illustrate the mechanisms.

**SparQT 读图说明 / Reading note.** 输入对潜变量对齐位置有两种描述。图中依照显式公式，将量化前的稀疏潜变量与较密分支的潜变量对齐。The input describes the alignment point in two ways. The diagram follows the explicit equation and aligns the sparse latent before quantization with the denser branch.

## Paper credits · 论文出处

### SparQT

Zhongnan Weng, Yue Hong, Hang Yu, Jiayi Que, Juan Liu, and Xiangrong Liu. *Decoupled Spatiotemporal Forecasting from Extreme Sparse Observations via Quantized Latent Space*. AAAI 2026. [DOI](https://doi.org/10.1609/aaai.v40i32.39897)

Fig. 1. The AAAI publication reserves copyright and provides a figure-reprint request process. The gallery links to the paper. [Fig. 1](https://ojs.aaai.org/index.php/AAAI/article/download/39897/43858#page=4) · [AAAI reuse policy](https://aaai.org/aaai-publications/request-to-reproduce-copyrighted-materials/)

### S³GM

Zeyu Li et al. *Learning spatiotemporal dynamics with a pretrained generative model*. Nature Machine Intelligence 6, 1566–1579 (2024). [DOI](https://doi.org/10.1038/s42256-024-00938-z)

Fig. 1 (a–d) by Li et al. © 2024, reproduced from the authors’ **Research Square v1** preprint under **CC BY 4.0**. The figure was extracted, resized proportionally, and padded. [Preprint DOI](https://doi.org/10.21203/rs.3.rs-4183330/v1) · [Author figure and license](https://www.researchsquare.com/article/rs-4183330/latest.pdf#page=6) · [Journal Fig. 1](https://www.nature.com/articles/s42256-024-00938-z/figures/1) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)

### SDIFT

Panqi Chen, Yifan Sun, Lei Cheng, Yang Yang, Weichang Li, Yang Liu, Weiqing Liu, Jiang Bian, and Shikai Fang. *Generating Full-field Evolution of Physical Dynamics from Irregular Sparse Observations*. NeurIPS 2025. [Proceedings](https://proceedings.neurips.cc/paper_files/paper/2025/hash/c209cd57e13f3344a4cad4ce84d0ee1b-Abstract-Conference.html)

Fig. 1 by Chen et al. © 2025, reproduced from the authors’ **arXiv v1** under **CC BY 4.0**. This gallery copy was resized proportionally and padded. [Licensed version and figure](https://arxiv.org/html/2505.09284v1#S3.F1) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)

### TranAD

Shreshth Tuli, Giuliano Casale, and Nicholas R. Jennings. *TranAD: Deep Transformer Networks for Anomaly Detection in Multivariate Time Series Data*. PVLDB 15(6), 1201–1214 (2022). DOI 10.14778/3514061.3514067. [PVLDB PDF](https://www.vldb.org/pvldb/vol15/p1201-tuli.pdf)

Fig. 1 © 2022 the authors. Reproduced in full under **CC BY-NC-ND 4.0** for noncommercial research demonstration, with proportional resizing and padding. [Fig. 1](https://www.vldb.org/pvldb/vol15/p1201-tuli.pdf#page=4) · [CC BY-NC-ND 4.0](https://creativecommons.org/licenses/by-nc-nd/4.0/)

### CrossAD

Beibu Li et al. *CrossAD: Time Series Anomaly Detection with Cross-scale Associations and Cross-window Modeling*. NeurIPS 2025. [Proceedings](https://proceedings.neurips.cc/paper_files/paper/2025/hash/c9658e8c20879632cb1cfca91d80ceb7-Abstract-Conference.html)

Fig. 2. NeurIPS policy leaves copyright with the authors. The arXiv version grants distribution rights to arXiv. The gallery links to the authors’ figure. [Fig. 2](https://arxiv.org/html/2510.12489v1#S3.F2) · [arXiv license](https://arxiv.org/licenses/nonexclusive-distrib/1.0/license.html) · [NeurIPS copyright policy](https://neurips.cc/FAQ/Copyright)
