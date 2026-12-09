# Paper redraws · 论文重绘案例

[中文首页](../../README.md) · [English home](../../README.en.md) · [Exact experiment prompt · 实际实验 Prompt](experiment-prompt.txt)

## Experimental setup · 实验设置

五次绘图使用 Codex 的 GPT-6.2 Sol Max 和同一版本的 MethodDraw。每次在隔离的工作区内提供各自的匿名 `method.md`、同一条绘图 Prompt、SKILL 及通用绘图示例和组件。论文 PDF、作者的框架图及外部联网均在该绘图环境之外。发布版内置的 SparQT 绘图示例未出现在这些运行使用的 SKILL 快照中。首页提供扩写后的使用 Prompt，实际运行的原文随案例提供。 [实际实验 Prompt](experiment-prompt.txt)

All five runs used GPT-6.2 Sol Max in Codex and the same MethodDraw snapshot. Each isolated workspace contained its anonymized `method.md`, the same drawing prompt, and the skill with its general examples and components. The source PDFs and authors’ framework figures were outside the workspace, and network access was disabled for drawing. The separate SparQT example bundled with this release was absent from the evaluation snapshot. The home pages give an expanded drawing prompt. The recorded prompt is linked above.

每份 PPTX 的幻灯片都由原生 PowerPoint 对象组成，文本与图形可以单独修改。预览仅作等比缩放与留边，热图、网格和曲线等图元是机制示意。五例用于定性展示方法描述如何转化为可编辑的图示。发布副本清理了 PPTX 文件的作者字段。

Each PPTX slide is built from native PowerPoint objects so that text and shapes can be edited individually. The previews are proportionally resized and padded. Heatmaps, grids, and curves are illustrative. The five cases show the text-to-diagram workflow qualitatively. Author fields were cleared in the public copies.

## Paper credits · 论文出处

AAAI、NeurIPS 和 VLDB 位列 CCF 推荐 A 类会议，S³GM 出自期刊 Nature Machine Intelligence。 [CCF 人工智能目录](https://www.ccf.org.cn/Academic_Evaluation/AI/) · [CCF 数据库目录](https://www.ccf.org.cn/Academic_Evaluation/DM_CS/)

AAAI, NeurIPS, and VLDB appear in the CCF Class A conference lists. S³GM was published in the journal Nature Machine Intelligence. [CCF AI list](https://www.ccf.org.cn/Academic_Evaluation/AI/) · [CCF database list](https://www.ccf.org.cn/Academic_Evaluation/DM_CS/)

| Case | Publication | Figure and reuse terms |
| --- | --- | --- |
| **SparQT** | Zhongnan Weng, Yue Hong, Hang Yu, Jiayi Que, Juan Liu, and Xiangrong Liu. *Decoupled Spatiotemporal Forecasting from Extreme Sparse Observations via Quantized Latent Space*. AAAI 2026. [DOI](https://doi.org/10.1609/aaai.v40i32.39897) | Fig. 1. The AAAI publication reserves copyright and provides a figure-reprint request process. The gallery links to the paper. [Fig. 1](https://ojs.aaai.org/index.php/AAAI/article/download/39897/43858#page=4) · [AAAI reuse policy](https://aaai.org/aaai-publications/request-to-reproduce-copyrighted-materials/) |
| **S³GM** | Zeyu Li et al. *Learning spatiotemporal dynamics with a pretrained generative model*. Nature Machine Intelligence 6, 1566–1579 (2024). [DOI](https://doi.org/10.1038/s42256-024-00938-z) | Fig. 1 (a–d) by Li et al. © 2024, reproduced from the authors’ **Research Square v1** preprint under **CC BY 4.0**. The figure was extracted, resized proportionally, and padded. [Preprint DOI](https://doi.org/10.21203/rs.3.rs-4183330/v1) · [Author figure and license](https://www.researchsquare.com/article/rs-4183330/latest.pdf#page=6) · [Journal Fig. 1](https://www.nature.com/articles/s42256-024-00938-z/figures/1) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) |
| **SDIFT** | Panqi Chen, Yifan Sun, Lei Cheng, Yang Yang, Weichang Li, Yang Liu, Weiqing Liu, Jiang Bian, and Shikai Fang. *Generating Full-field Evolution of Physical Dynamics from Irregular Sparse Observations*. NeurIPS 2025. [Proceedings](https://proceedings.neurips.cc/paper_files/paper/2025/hash/c209cd57e13f3344a4cad4ce84d0ee1b-Abstract-Conference.html) | Fig. 1 by Chen et al. © 2025, reproduced from the authors’ **arXiv v1** under **CC BY 4.0**. This gallery copy was resized proportionally and padded. [Licensed version and figure](https://arxiv.org/html/2505.09284v1#S3.F1) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) |
| **TranAD** | Shreshth Tuli, Giuliano Casale, and Nicholas R. Jennings. *TranAD: Deep Transformer Networks for Anomaly Detection in Multivariate Time Series Data*. PVLDB 15(6), 1201–1214 (2022). DOI 10.14778/3514061.3514067. [PVLDB PDF](https://www.vldb.org/pvldb/vol15/p1201-tuli.pdf) | Fig. 1 © 2022 the authors. Reproduced in full under **CC BY-NC-ND 4.0** for noncommercial research demonstration, with proportional resizing and padding. [Fig. 1](https://www.vldb.org/pvldb/vol15/p1201-tuli.pdf#page=4) · [CC BY-NC-ND 4.0](https://creativecommons.org/licenses/by-nc-nd/4.0/) |
| **CrossAD** | Beibu Li et al. *CrossAD: Time Series Anomaly Detection with Cross-scale Associations and Cross-window Modeling*. NeurIPS 2025. [Proceedings](https://proceedings.neurips.cc/paper_files/paper/2025/hash/c9658e8c20879632cb1cfca91d80ceb7-Abstract-Conference.html) | Fig. 2. NeurIPS policy leaves copyright with the authors. The arXiv version grants distribution rights to arXiv. The gallery links to the authors’ figure. [Fig. 2](https://arxiv.org/html/2510.12489v1#S3.F2) · [arXiv license](https://arxiv.org/licenses/nonexclusive-distrib/1.0/license.html) · [NeurIPS copyright policy](https://neurips.cc/FAQ/Copyright) |
