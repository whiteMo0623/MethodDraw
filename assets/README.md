# 绘图素材

## 可编辑组件

先在草图上定好读图主线和模块层次，再选与方法关系相符的组件。每个组件都有可单独打开的 SVG 和 MethodDraw 场景。使用场景构建 PPTX 时，文字、网格单元、模块与连线会导出为独立的原生图元。

| 组件 | 适用场景 | 文件 |
| --- | --- | --- |
| 总览与局部展开 | 用紧凑主线串联输入、模块和输出，再用同名大模块展开内部步骤。无箭头引线标记两处的对应关系。 [论文方法图](../examples/paper-method/method.png) | [SVG](components/overview-detail.svg) · [场景](components/overview-detail.scene.json) |
| 对齐替换 | 对比同一索引在操作前后的状态。保留两幅网格的坐标，用高亮追踪候选列进入替换操作后的去向。 [论文方法图](../examples/paper-method/method.png) · [角色引导演化搜索](../examples/role-guided-search/overview.png) | [SVG](components/aligned-replacement.svg) · [场景](components/aligned-replacement.scene.json) |
| 双输入更新 | 将当前状态与候选分两路送入同一更新模块，控制量从近处接入。示例展示标量加权求和。 [状态更新局部](../examples/paper-method/transition.png) | [SVG](components/weighted-update.svg) · [场景](components/weighted-update.scene.json) |
| 时序写回 | 用相同的槽位展示相邻两步的历史状态，突出新增条目及其进入下一步更新的路径。 [Self Forcing](../examples/self-forcing/overview-previews/self-forcing-faithful.png) | [SVG](components/temporal-writeback.svg) · [场景](components/temporal-writeback.scene.json) |

组件以参考图的构图关系为依据，采用原创矢量几何和示意数据。示例用 Arial 区分模块名和流程标签的字重，用 Times New Roman 排数学记号。把变量、数据值、运算和数据去向适配到论文或实现。总览只保留需要的接口和定位线索，在局部给操作数与结果留出比较面积。图元、标记、字体和配色可随所在图的角色调整。 [字体与字重](../references/visual-style.md#字体与字重)

### 放入已有场景

从项目根目录运行。示例把双输入更新放在现有场景的 `(360, 90)` 处，插入宽度为 560 个场景坐标单位。根据草图替换位置和宽度。

```sh
run_dir=back_up/runs/my-figure
python3 scripts/place_component.py \
  --scene "$run_dir/base.scene.json" \
  --component assets/components/weighted-update.scene.json \
  --prefix fusion --x 360 --y 90 --width 560 \
  --output "$run_dir/with-fusion.scene.json"
```

使用独立前缀区分多次放置的组件。放置命令等比缩放组件，保留各对象及其端口关联，并生成一份新场景。调整示意内容及外部连线后，用论文实际图宽导出并检查主线与模块尺度。 [场景格式](../references/scene-format.md) · [导出命令](../docs/usage.md#方法框架图快速开始)

新增素材时，在这里记录文件、适用的绘图判断和来源。 [参考图选择](../references/visual-style.md) · [来源与使用范围](../references/provenance.md)
