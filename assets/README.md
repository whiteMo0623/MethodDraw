# 绘图素材

## 可编辑组件

[查看视觉索引](visual-index.png) · [下载分组 PPTX](visual-library.pptx) · [公式的图形表达](../references/visual-math.md)

![20 个组件的预览](visual-index.png)

先找能解释论文的局部关系。可直接复用组件、拆取图元、重排它的内部计算，或自行绘制。四列索引仅供查找，名称和分隔线留在素材册中。放入论文图时，根据主图调整身份色、线权和标记。若总览已有输入，局部直接沿用对应的索引或图形，避免并排堆放完整组件。

每个组件均为原创矢量几何与示意数据。SVG 用于查看，场景 JSON、[参数化函数](../scripts/mechanisms.py)和 PPTX 用于编辑与组合。原四项保留文件名、620 × 300 画布及关键连接端点，内部图元已有变化。旧局部编辑请求需用当前对象重新定位。

| 编号 | 用途 | 保留的计算关系 | 源文件 |
| --- | --- | --- | --- |
| 01 | [分块与展平](components/patch-order.svg) | 非重叠切片按行展开，投影前仍保留每块像素。 | [patch-order](components/patch-order.scene.json) |
| 02 | [局部滤波](components/local-filter.svg) | 有效互相关的感受野、核与输出格。换步长、补边或换核应重算结果。 | [local-filter](components/local-filter.scene.json) |
| 03 | [跨尺度池化](components/scale-pyramid.svg) | 跟踪同一支持域两次平均池化后的变化。 | [scale-pyramid](components/scale-pyramid.scene.json) |
| 04 | [跳接与细化](components/skip-fusion.svg) | 同分辨率跳接、升采样和通道拼接。C 表示拼接。 | [skip-fusion](components/skip-fusion.scene.json) |
| 05 | [因果注意力](components/masked-attention.svg) | 给定一行打分，仅在可见前缀归一化，对 V 的对应行做加权和。 | [masked-attention](components/masked-attention.scene.json) |
| 06 | [专家路由](components/expert-routing.svg) | 四选二，入选后重新归一化。只保留实际激活的路径。 | [expert-routing](components/expert-routing.scene.json) |
| 07 | [邻域聚合](components/neighborhood.svg) | 一跳邻居与对应通道按编号配对。例子取均值，不含自身。 | [neighborhood](components/neighborhood.scene.json) |
| 08 | [最近邻量化](components/quantize.svg) | 查询点、欧氏距离与原型索引配对。 | [quantize](components/quantize.scene.json) |
| 09 | [有效性门控](components/validity-gate.svg) | 四块掩码、学习响应和最终混合权重逐列对齐。蓝色为 RGB，绿色为深度。 | [validity-gate](components/validity-gate.scene.json) |
| 10 | [残差融合](components/residual-fusion.svg) | 直通项与带符号差值汇合。示例的门值在通道间共享。 | [residual-fusion](components/residual-fusion.scene.json) |
| 11 | [对抗目标](components/opposed-loss.svg) | 共用误差项取相反符号，调度曲线和作用方向对应。 | [opposed-loss](components/opposed-loss.scene.json) |
| 12 | [三元组间隔](components/triplet-margin.svg) | 显示正负距离、间隔及铰链惩罚的有效区间。 | [triplet-margin](components/triplet-margin.scene.json) |
| 13 | [误差反馈](components/error-focus.svg) | 单通道曲线、残差带与下一次调用。示例保留时间轴。 | [error-focus](components/error-focus.scene.json) |
| 14 | [留一条件估计](components/gp-holdout.svg) | 排除橙色观测，用其余四点估计均值与条件标准差。 | [gp-holdout](components/gp-holdout.scene.json) |
| 15 | [跨时刻传播](components/temporal-messages.svg) | 两个观测源各自提供本地项和跨时刻消息。 | [temporal-messages](components/temporal-messages.scene.json) |
| 16 | [空间场查询](components/field-query.svg) | 同一组坐标在稀疏采样和双峰连续场中的对应。 | [field-query](components/field-query.scene.json) |
| 17 | [总览与展开](components/overview-detail.svg) | 把同一个 SiLU 放大为输入直通、Sigmoid 门和逐元素乘法。 | [overview-detail](components/overview-detail.scene.json) |
| 18 | [对齐替换](components/aligned-replacement.svg) | 候选列按行覆盖指定索引，其余列保持不变。 | [aligned-replacement](components/aligned-replacement.scene.json) |
| 19 | [双输入更新](components/weighted-update.svg) | 可调的互补系数，结果柱分开显示两项贡献。 | [weighted-update](components/weighted-update.scene.json) |
| 20 | [时序写回](components/temporal-writeback.svg) | 保留历史槽位，将新增条目写入并在下一步读出。 | [temporal-writeback](components/temporal-writeback.scene.json) |

## 在原生 PPTX 中使用

直接从 [素材册](visual-library.pptx) 复制所需组，分组标题独立在外。使用 `python-pptx` 绘制时，把技能的 `scripts/` 加到 Python 导入路径。下例在已有的空白幻灯片 `slide` 上放入一组经过重算的数据。

```python
from pptx.util import Mm
from mechanisms import weighted_update
from visual_pptx import add_visual

mix = weighted_update(weight=0.75, current=(.9,.3,.4,.6), candidate=(.4,.8,.6,.1))
group = add_visual(slide, mix, left=Mm(6), top=Mm(8), width=Mm(78), prefix="fusion")
```

`add_visual` 也接受文件主名，例如 `"weighted-update"`。位置和宽度对应场景画布，使用 `Mm`、`Pt` 等长度对象。返回的原生组按实际图元包围框定位。为每个实例设置独立前缀，调用方按采用的示例更新图注和备注。此接口支持组件库的纯色图元，带位图、透明度或渐变的完整场景可用[场景导出器](../docs/usage.md#导出可编辑-pptx)。

## 拆用图元或改数据

函数名把文件名中的短横线换成下划线。阅读各函数的参数与科学假设，参数只在对应示意结构内变化。示例 `masked_attention(row=3)` 选中第 4 行，`gp_holdout(held=2)` 排除第 3 个时刻，`weighted_update(weight=0)` 完全采用候选向量。代码索引从 0 开始。换成新的方法时同时核对方向、数值、口径、引用与备注，切勿沿用示例结论。

[基础图元](../scripts/visuals.py)可以在同一画布上任意组合。`matrix`、`trace`、`bars` 取归一化示意值，图间比较请共用尺度。`stack` 表示特征层，`op` 画运算符，`link` 绑定两个对象的端点，`path` 与 `arrow` 可自由绘制轮廓与通路。颜色和尺寸在每次调用中可调整。

```python
from visuals import Canvas, BLUE, TEAL

c = Canvas("channels", 220, 68, "Schematic weights over four channels.")
c.matrix("input", 5, 24, [[.2, .8, .4, .6]], 20, BLUE)
c.arrow("apply", [(92, 34), (127, 34)])
c.bars("response", 135, 9, 80, 46, [.1, .8, .2, .3], TEAL)
# Pass c.scene to add_visual or use it as part of a larger editable scene.
```

## 放入已有场景

从项目根目录运行。独立安装时给脚本和素材路径加上技能目录前缀。命令按比例缩放线宽、箭头、字体和图元，保留端点绑定与示意备注，并写到新文件。

```sh
run_dir=back_up/runs/my-figure
python3 scripts/place_component.py \
  --scene "$run_dir/base.scene.json" \
  --component assets/components/weighted-update.scene.json \
  --prefix fusion --x 360 --y 90 --width 560 \
  --output "$run_dir/with-fusion.scene.json"
```

调整外部连接与内容后同宽复核。可用 `python3 scripts/build_visual_library.py --output-dir back_up/library-build` 在新目录从源函数重建全部场景、SVG 和素材册。需要 `python-pptx`。参考图仅提供组织关系，未嵌入其图片或图元。 [场景格式](../references/scene-format.md) · [来源和使用范围](../references/provenance.md)
