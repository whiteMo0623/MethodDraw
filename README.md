<h1 align="center">MethodDraw</h1>
<p align="center"><strong>从论文方法 Markdown 到可编辑的 PowerPoint 框架图</strong></p>
<p align="center">
  <a href="#快速开始">快速开始</a> ·
  <a href="#五组论文图对照">五组对照</a> ·
  <a href="assets/README.md">可编辑组件</a> ·
  <a href="README.en.md">English</a>
</p>

<p align="center">
  <a href="docs/showcase/crossad/methoddraw.png"><img src="docs/showcase/crossad/methoddraw.png" width="880" alt="MethodDraw 根据 Markdown 绘制的 CrossAD 框架图，展示粗到细重建、跨窗口原型记忆与异常评分"></a>
</p>
<p align="center">CrossAD · NeurIPS 2025 · <a href="docs/showcase/crossad/method.md">输入 Markdown</a> · <a href="docs/showcase/crossad/methoddraw.pptx">下载可编辑 PPTX</a></p>

MethodDraw 是面向科研人员的 Agent Skill，用于绘制模型架构、训练与推理流程和算法机制图。从方法描述出发，Agent 自动规划模块布局、数据流和局部展开，并按论文图宽复核图示。

MethodDraw 基于 IamJerryXu 的 AstraDraw 开发，进一步细化了科研方法的结构拆解、可编辑组件的复用与成品复核流程。感谢 IamJerryXu 分享原始工作。 [AstraDraw](https://github.com/IamJerryXu/AstraDraw) · [来源与许可](NOTICE.md)

- **把核心机制画出来**。用输入、变换与结果讲清楚关键操作，用模块层级、对齐和连线组织阅读顺序。
- **复用可编辑组件**。总览与局部展开、矩阵与对齐替换、加权更新、时序写回可按方法语义组合。 [组件库](assets/README.md) · [绘图范例](#参考资料)
- **交付原生 PowerPoint**。文字、形状、数据格、数学标记和箭头都可逐个编辑。需要使用照片时，照片作为独立对象保留，便于替换。

## 快速开始

**① 安装。** 把这一句发给具有文件访问能力、支持 [Agent Skills](https://agentskills.io/) 的 Agent。Codex 可将技能安装到当前项目。

> 请从 https://github.com/whiteMo0623/MethodDraw 将 MethodDraw 完整安装为当前项目的 `methoddraw` 技能，保留 `SKILL.md` 和配套目录，按当前 Agent 的技能目录约定安装（Codex 使用 `.agents/skills/methoddraw`），并确认技能入口可读取。

**② 绘图。** 附上你的 `method.md`，或先使用 [CrossAD 示例输入](docs/showcase/crossad/method.md)。把下面这句发到同一项目的新对话，Codex 可用 `$methoddraw` 指定技能。

> 请用 MethodDraw SKILL 把我附上的 `method.md` 画成论文方法框架图，并交付可逐个编辑图形和文字的 `.pptx`。

<details>
<summary>完整论文绘图 Prompt</summary>

> 请使用 MethodDraw SKILL，根据提供的 Markdown 方法描述，绘制一张达到 CCF A 类期刊、会议论文发表水准的方法框架图。准确呈现整体架构、核心创新模块及数据流向，优先采用图形化、模块化的视觉表达，尽量减少解释性文字，仅保留必要的标签、符号和公式。确保图示布局紧凑、层次清晰、重点突出、风格统一，兼顾学术严谨性与视觉美观。绘图时请充分参考 SKILL 中的 examples 和 components，合理选用视觉组件，确保箭头指向准确、尺寸协调、连接关系清晰。

</details>

## 五组论文图对照

框架图的组织方式和视觉风格有多种合理选择。若你还没有绘图思路，或缺少设计经验，MethodDraw 可以先把方法描述转成结构完整、视觉规范、全组件可编辑的初稿。研究者可以在初稿上重新安排重点、调整视觉风格，并逐项精修。下面的对照关注同一方法如何从文字变成图示，以及生成稿如何组织模块与数据流。

**实验设置。** 五篇论文分别在隔离的 Codex 项目中运行，统一使用 **GPT-6.2 Sol Max**。每次提供一份从方法部分提炼的匿名 `method.md` 和同一条绘图 Prompt，论文 PDF 与作者原图均在绘图环境之外。五份结果均为原生对象组成的单页 PPTX。点击右侧预览可放大，点击左侧可查看作者图。 [运行设置与图源](docs/showcase/README.md) · [实际实验 Prompt](docs/showcase/experiment-prompt.txt)

### SDIFT · NeurIPS 2025

| 作者原图 · arXiv v1 | MethodDraw 重绘 |
| :---: | :---: |
| <a href="https://arxiv.org/html/2505.09284v1#S3.F1"><img src="docs/showcase/sdift/paper.png" width="420" alt="SDIFT 作者原图 Fig. 1，来自 arXiv v1"></a> | <a href="docs/showcase/sdift/methoddraw.png"><img src="docs/showcase/sdift/methoddraw.png" width="420" alt="SDIFT 的 MethodDraw 框架图"></a> |

将函数 Tucker 拟合、高斯过程驱动的时序扩散与观测引导的后验重建依次展开。 [论文](https://doi.org/10.52202/085713-4458) · [输入 Markdown](docs/showcase/sdift/method.md) · [可编辑 PPTX](docs/showcase/sdift/methoddraw.pptx) · 作者预印本 Fig. 1（[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)）

### SparQT · AAAI 2026

| 原论文图入口 | MethodDraw 重绘 |
| :---: | :---: |
| <a href="https://ojs.aaai.org/index.php/AAAI/article/download/39897/43858#page=4"><img src="docs/showcase/sparqt/paper-link.png" width="420" alt="SparQT 作者原图 Fig. 1，点击在论文中查看"></a> | <a href="docs/showcase/sparqt/methoddraw.png"><img src="docs/showcase/sparqt/methoddraw.png" width="420" alt="SparQT 的 MethodDraw 框架图"></a> |

将空间量化、离散时序外推和端到端推理组织成三层，便于追踪码本索引。 [论文](https://doi.org/10.1609/aaai.v40i32.39897) · [输入 Markdown](docs/showcase/sparqt/method.md) · [可编辑 PPTX](docs/showcase/sparqt/methoddraw.pptx)

### S³GM · Nature Machine Intelligence 2024

| 作者原图 · Research Square v1 | MethodDraw 重绘 |
| :---: | :---: |
| <a href="https://www.researchsquare.com/article/rs-4183330/latest.pdf#page=6"><img src="docs/showcase/s3gm/paper.png" width="420" alt="S³GM 作者预印本 Fig. 1，含四个关于预训练和生成的子图"></a> | <a href="docs/showcase/s3gm/methoddraw.png"><img src="docs/showcase/s3gm/methoddraw.png" width="420" alt="S³GM 的 MethodDraw 框架图"></a> |

在同一图中对照无条件预训练、观测区间重建与无观测区间外推。 [论文](https://doi.org/10.1038/s42256-024-00938-z) · [输入 Markdown](docs/showcase/s3gm/method.md) · [可编辑 PPTX](docs/showcase/s3gm/methoddraw.pptx) · 作者预印本 Fig. 1（[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)）

### TranAD · PVLDB 2022

| 作者原图 · PVLDB | MethodDraw 重绘 |
| :---: | :---: |
| <a href="https://www.vldb.org/pvldb/vol15/p1201-tuli.pdf#page=4"><img src="docs/showcase/tranad/paper.png" width="420" alt="TranAD 作者原图 Fig. 1，展示双阶段重建"></a> | <a href="docs/showcase/tranad/methoddraw.png"><img src="docs/showcase/tranad/methoddraw.png" width="420" alt="TranAD 的 MethodDraw 框架图"></a> |

用双遍重建展示自条件反馈，并展开离线优化与在线异常检测。 [论文](https://www.vldb.org/pvldb/vol15/p1201-tuli.pdf) · [输入 Markdown](docs/showcase/tranad/method.md) · [可编辑 PPTX](docs/showcase/tranad/methoddraw.pptx) · 作者原图 Fig. 1（[CC BY-NC-ND 4.0](https://creativecommons.org/licenses/by-nc-nd/4.0/)）

### CrossAD · NeurIPS 2025

| 原论文图入口 | MethodDraw 重绘 |
| :---: | :---: |
| <a href="https://arxiv.org/html/2510.12489v1#S3.F2"><img src="docs/showcase/crossad/paper-link.png" width="420" alt="CrossAD 作者原图 Fig. 2，点击在论文中查看"></a> | <a href="docs/showcase/crossad/methoddraw.png"><img src="docs/showcase/crossad/methoddraw.png" width="420" alt="CrossAD 的 MethodDraw 框架图"></a> |

将粗到细的重建、跨窗口原型记忆与异常评分放在相邻区域，让三者的依赖关系可读。 [论文](https://doi.org/10.52202/085713-4605) · [输入 Markdown](docs/showcase/crossad/method.md) · [可编辑 PPTX](docs/showcase/crossad/methoddraw.pptx)

## 参考资料

- [SKILL 入口](SKILL.md) · [本地导出与检查](docs/usage.md)
- [组件库](assets/README.md) · [角色引导演化搜索](examples/role-guided-search/README.md) · [Self Forcing](examples/self-forcing/README.md)
- [构图与审图](references/art-direction.md) · [在现有 PPTX 上修改](references/local-editing.md)

如果 MethodDraw 帮你更快画出了第一稿，欢迎 [Star](https://github.com/whiteMo0623/MethodDraw) 或分享给课题组同伴。我们也欢迎可复用的组件、获准公开的案例，以及附有最小输入的 [问题反馈](https://github.com/whiteMo0623/MethodDraw/issues)。

MIT 许可适用于 MethodDraw 贡献者有权授权的原创部分。上游内容与第三方素材遵循各自适用的许可或权利人授权。 [MIT](LICENSE) · [来源与许可](NOTICE.md)
