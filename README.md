<h1 align="center">MethodDraw</h1>
<p align="center"><strong>把论文方法画成可逐项编辑的 PowerPoint 框架图</strong></p>
<p align="center">
  <a href="#快速开始">快速开始</a> ·
  <a href="#论文案例">论文案例</a> ·
  <a href="#视觉组件">视觉组件</a> ·
  <a href="#版本与许可">版本下载</a> ·
  <a href="README.en.md">English</a>
</p>

<p align="center">
  <a href="docs/showcase/sparqt/methoddraw.png"><img src="docs/showcase/sparqt/methoddraw.png" width="900" alt="SparQT 将稀疏观测量化为码本索引，用 Transformer 预测后续索引，再查表重建物理场"></a>
</p>
<p align="center"><strong>SparQT</strong> · AAAI 2026 · <a href="docs/showcase/sparqt/method.md">输入 Markdown</a> · <a href="docs/showcase/sparqt/methoddraw.pptx?raw=true">下载可编辑 PPTX</a> · <a href="https://ojs.aaai.org/index.php/AAAI/article/download/39897/43858#page=4">论文原图</a></p>

上图中，离查询点最近的是 **2** 号码字。橙色标记把它与索引序列 `[4, 2, 1]` 的第二格连起来。沿下半部分读下去，就能看到模型怎样预测后续索引、查表并还原物理场。

**MethodDraw** 是为科研绘图设计的 [Agent Skill](https://agentskills.io/)。给它方法描述、公式或相关代码，Agent 会从中找出最值得解释的关系，围绕这条线索安排整图，按论文图宽检查导出的结果。你可以在 PowerPoint 中单独修改标签、箭头、矩阵单元和曲线，也可以让 Agent 在你改过的版本上继续绘制。

## 快速开始

**1. 安装技能。** 把下面这段话发给能访问项目文件的 Agent。

> 请从 https://github.com/whiteMo0623/MethodDraw 下载完整的 MethodDraw，按当前 Agent 的技能目录约定安装为项目技能 `methoddraw`。保留 `SKILL.md` 和配套目录，并检查技能入口是否可读。使用 Codex 时安装到 `.agents/skills/methoddraw`。

**2. 提供方法。** 在同一项目的新对话中附上你的 `method.md`，或用 [TranAD 示例输入](docs/showcase/tranad/method.md) 试画。下面是一条可直接使用的绘图提示词。

> 请用 `$methoddraw` 根据附件为论文设计一张可编辑的框架图。根据方法特点选择布局，让读者能沿数据流看清核心创新。把关键计算画出来，只保留必要的标签与公式。按双栏通栏宽度 180 mm 检查实际渲染效果，交付单页 PPTX，并说明需要我核实的假设。

图宽可以换成目标期刊的尺寸。若要局部修改，请附上当前 PPTX，指出需要调整的对象和希望保留的部分。生成与复核需要可用的 PowerPoint 写入和渲染工具，具体依赖见[本地运行指南](docs/usage.md)。

## 论文案例

首图和以下四例使用同一条提示词，在独立的 Codex 会话中根据匿名方法描述绘制。绘图时没有提供论文 PDF 或作者原图。点击图片可查看 5000 像素宽的预览，下载 PPTX 可检查每个图元。图中数值和曲线用于解释机制。

[查看原图对照、运行设置与图源](docs/showcase/README.md) · [实际绘图提示词](docs/showcase/experiment-prompt.txt)

### TranAD · 误差怎样影响第二遍重建？

沿橙色高亮看第二个变量。第一遍重建的偏差进入反馈矩阵，改变第二遍的输入。右侧把两遍误差合成分数，再与各变量的阈值比较。

[![TranAD 双遍重建、误差反馈、在线评分和离线训练](docs/showcase/tranad/methoddraw.png)](docs/showcase/tranad/methoddraw.png)

PVLDB 2022 · [输入 Markdown](docs/showcase/tranad/method.md) · [下载可编辑 PPTX](docs/showcase/tranad/methoddraw.pptx?raw=true) · [论文原图](https://www.vldb.org/pvldb/vol15/p1201-tuli.pdf#page=4)

### S³GM · 观测结束后，生成靠什么衔接？

左侧橙框把相邻时间块的重叠帧对齐。进入右侧无观测区间后，绿色虚线框标出上一块恢复的末两帧，它们成为下一块的起始条件。

[![S³GM 用同一冻结模型完成观测区间的并行重建和无观测区间的自回归外推](docs/showcase/s3gm/methoddraw.png)](docs/showcase/s3gm/methoddraw.png)

Nature Machine Intelligence 2024 · [输入 Markdown](docs/showcase/s3gm/method.md) · [下载可编辑 PPTX](docs/showcase/s3gm/methoddraw.pptx?raw=true) · [论文原图](https://www.nature.com/articles/s42256-024-00938-z/figures/1)

### CrossAD · 哪些信息可以读，哪些记忆会被改写？

上方两张掩码展示编码器和解码器各自能看到的尺度。下方的橙色路径只更新第 2 个原型，紫色路径把整个原型库送入解码器。

[![CrossAD 多尺度注意力掩码、周期感知路由、原型库读写和异常评分](docs/showcase/crossad/methoddraw.png)](docs/showcase/crossad/methoddraw.png)

NeurIPS 2025 · [输入 Markdown](docs/showcase/crossad/method.md) · [下载可编辑 PPTX](docs/showcase/crossad/methoddraw.pptx?raw=true) · [论文原图](https://arxiv.org/html/2510.12489v1#S3.F2)

### SDIFT · 没有传感器读数的时刻怎样获得引导？

从右下角的第 3 个时刻沿两条紫色虚线回溯，可以找到第 2 和第 4 个时刻的观测。左侧展开了每个观测源如何产生本地引导和跨时刻引导。

[![SDIFT 从函数 Tucker 拟合到高斯过程扩散训练、后验采样和跨时刻传感器引导](docs/showcase/sdift/methoddraw.png)](docs/showcase/sdift/methoddraw.png)

NeurIPS 2025 · [输入 Markdown](docs/showcase/sdift/method.md) · [下载可编辑 PPTX](docs/showcase/sdift/methoddraw.pptx?raw=true) · [论文原图](https://arxiv.org/html/2505.09284v1#S3.F1)

## 视觉组件

20 个组件提供了把计算画出来的思路。例如，画量化时可以把码本里的距离和选中的编号并排放置。画误差反馈时，可以让曲线偏差和下一遍的输入按时间对齐。Agent 可以借鉴这些画法，再按论文的变量、数据和版面重新组织。

| [最近邻量化](assets/components/quantize.svg) | [误差反馈](assets/components/error-focus.svg) | [跨时刻传播](assets/components/temporal-messages.svg) |
| :---: | :---: | :---: |
| ![码字距离与选中索引](assets/components/quantize.svg) | ![重建残差和反馈](assets/components/error-focus.svg) | ![两个观测源的跨时刻引导](assets/components/temporal-messages.svg) |

[全部组件](assets/README.md) · [分组 PPTX 素材册](assets/visual-library.pptx?raw=true) · [公式图形化](references/visual-math.md) · [构图与审图](references/art-direction.md) · [局部修改](references/local-editing.md)

## 版本与许可

- **[v2.0.0 · 当前版](https://github.com/whiteMo0623/MethodDraw/releases/tag/v2.0.0)** 包含新版 [SKILL](SKILL.md)、20 个组件、五份可编辑案例和本地绘图工具。
- **[v1.0.0 · 原版归档](https://github.com/whiteMo0623/MethodDraw/releases/tag/v1.0.0)** 保留重构前的工作流、4 个组件和旧版案例。[下载原版 ZIP](https://github.com/whiteMo0623/MethodDraw/releases/download/v1.0.0/MethodDraw-original-9782b24.zip)

MethodDraw 基于 IamJerryXu 的 [AstraDraw](https://github.com/IamJerryXu/AstraDraw) 开发，感谢原作者分享。项目的 [MIT 许可](LICENSE) 适用于贡献者有权授权的原创部分。上游内容和第三方素材的来源及使用条件见 [NOTICE](NOTICE.md)。

欢迎在 [Issues](https://github.com/whiteMo0623/MethodDraw/issues) 分享获准公开的案例，或附上最小方法描述和出问题的局部截图，帮助改进绘图效果。
