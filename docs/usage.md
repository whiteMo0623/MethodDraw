# 本地运行

下文命令可以从 MethodDraw 源码目录运行。将 SKILL 安装到独立目录后，从绘图项目运行命令，并通过技能安装路径访问脚本和资源。把草稿、构建文件和审查记录放在绘图项目的 `back_up/`，每次导出使用新的路径。完成复核后，将当前 `.pptx` 复制到交付位置。

## 方法框架图快速开始

先依据方法和参考确定核心结构的展开、模块层级和区域比例，组织全图紧凑饱满的草图。让各区域边界贴合内容，保留必要的局部间距；画布可调整时收紧闲置面积，固定尺寸时在约束内重排。以论文图宽确认内部结构与标签可辨，再进入正式绘制。 [高密度构图原则](../references/art-direction.md#全图紧凑饱满)

用原生 PowerPoint 对象制作第一份可编辑 `.pptx` 草稿，并在当前 PPTX 中迭代。给文字、数据单元、模块、箭头和连线分别命名。例如用两个对齐的矩形条表现选择前后，用简短索引对应同一个成员。可直接在 PPTX 中绘制，也可用下方导出器从场景构建。已有用户编辑的 `.pptx` 时，从该版本继续修改。 [版面草图](../references/art-direction.md#先做版面草图) · [局部编辑](../references/local-editing.md)

## 导出可编辑 PPTX

用本地导出器从场景生成 `.pptx`、对象表及实际 PPTX 的渲染预览。运行环境需要 Node.js、`@oai/artifact-tool` 和 Codex presentations 的本地检查程序。下方命令使用角色引导演化搜索的内置场景。绘制新图时替换场景和运行路径。 [场景字段与连接示例](../references/scene-format.md) · [案例与源场景](../examples/role-guided-search/README.md)

```sh
run_dir=back_up/runs/role-guided-search-v1
scene=examples/role-guided-search/overview.scene.json
mkdir -p "$run_dir"
python3 scripts/afw.py labels --scene "$scene" > "$run_dir/labels.json"
node scripts/export_components.mjs --scene "$scene" \
  --output "$run_dir/output/overview.pptx" --build-dir "$run_dir/build"
python3 scripts/afw.py inspect-pptx --pptx "$run_dir/output/overview.pptx" \
  > "$run_dir/pptx-objects.json"
python3 tests/verify_native_roundtrip.py "$run_dir/output/overview.pptx"
```

Codex 项目安装的默认位置为 `.agents/skills/methoddraw`。从绘图项目执行以下命令，构建文件、对象表和预览会写在项目的 `back_up/`。

```sh
methoddraw_dir=.agents/skills/methoddraw
run_dir=back_up/runs/role-guided-search-v1
node "$methoddraw_dir/scripts/export_components.mjs" \
  --workspace "$PWD" \
  --scene "$methoddraw_dir/examples/role-guided-search/overview.scene.json" \
  --output "$run_dir/output/overview.pptx" --build-dir "$run_dir/build"
python3 "$methoddraw_dir/tests/verify_native_roundtrip.py" "$run_dir/output/overview.pptx"
```

Agent 可以调用环境中现成的原生 PPTX 工具，也可以用 [PptxGenJS](https://gitbrent.github.io/PptxGenJS/) 创建独立的文字、形状和连接线，并用可用的 PowerPoint 或 LibreOffice 渲染复核。上面的场景导出器使用 Codex presentations 运行时。

单独导出内置示例场景时，导出器用同目录的同名示例 PPTX 核对字族和沿用的字号。新场景沿用参考稿的多种字体时，传入 `--font-reference path/to/reference.pptx`（也支持 PDF），导出器会核对参考文件中的实际字体。单字体场景可直接导出。

可重复传入 `--scene` 导出相同画布尺寸的多页场景。`verify_native_roundtrip.py` 逐一检查场景与 PPTX 的原生形状和文字对应关系，适用于全部由原生图元构成的导出。用户明确要求保留原始位图时，将其作为独立、可替换的图片对象，并在 `inspect-pptx` 的结果中核对这部分对应的 `pic` 对象。将 `*.object-map.json` 和对应版本的场景、PPTX 一起留在运行目录中。构建目录默认是 `back_up/build`。

用实际 PPTX 的渲染按论文图宽复核，例如 LaTeX 图所在位置的 `\columnwidth` 或 `\textwidth`。宽度未知时记录试排宽度。需要 PPTX 页面宽度等于论文成品宽度时，按 `图宽(mm) / 25.4 × 96` 设置场景画布宽度，并等比调整画布、坐标和图元尺寸。用目标编辑器打开实际 PPTX，核对字体、数学符号和间距，在副本中抽查文字、图元和线条可分别编辑。 [成品图复核](../references/art-direction.md#成品图复核)

同时检查全图空间利用和局部可读性：对大块闲置区域核对是否遗漏核心结构，再收拢模块或调整允许变动的画布；对拥挤处调整内部布局和线路。记录科学表达、结构展开与视觉完成度的证据，修改后复核实际新渲染。

去说明复核可在 `back_up/` 下复制当前 PPTX，仅从副本移除标题和解释句，保留状态标记、数据文字、变量、单位和算子。以相同图宽检查核心机制能否沿图元读出。

导出器默认查找 Codex 本机缓存。其他环境可设置 `RUNTIME_NODE_MODULES`、`RUNTIME_NODE`、`RUNTIME_PYTHON` 和 `PRESENTATIONS_SKILL_DIR`。

## 按需导出 SVG

用户要求其他格式时，使用与当前 PPTX 一致的内容导出。下方工具从同步场景生成 SVG，保留场景坐标和文本对象，设置物理宽度并报告最小名义字号。将 `170` 替换为论文实际图宽。SVG 导出只需 Python 标准库，建议 Python 3.10 或更新版本。

```sh
run_dir=back_up/runs/role-guided-search-v1
python3 scripts/build_components.py \
  --scene examples/role-guided-search/overview.scene.json \
  --paper-width-mm 170 --output "$run_dir/svg/overview.svg"
```

可使用本机 SVG 渲染器按相同物理尺寸预览。96 DPI 下的像素宽度为 `图宽(mm) / 25.4 × 96`。以下命令使用 Codex 本地运行时的 Sharp。需要矢量 PDF 时，按 SVG 页面大小转换并检查字体、数学符号和边界。

```sh
node --input-type=commonjs - "$run_dir/svg/overview.svg" \
  "$run_dir/svg/overview.png" 170 <<'JS'
const { homedir } = require('node:os');
const { resolve } = require('node:path');
const bundledModules = homedir() + '/.cache/codex-runtimes/codex-primary-runtime/dependencies/node/node_modules';
const sharp = require(resolve(process.env.RUNTIME_NODE_MODULES || bundledModules, 'sharp'));
const [svg, png, widthMm] = process.argv.slice(2);
const dpi = 96;
const width = Math.round(Number(widthMm) / 25.4 * dpi);
sharp(svg, { density: dpi * 2 }).resize({ width })
  .withMetadata({ density: dpi }).png().toFile(png).catch(error => {
    console.error(error.message);
    process.exitCode = 1;
  });
JS
```

## 使用参考与修改

- 按图中要解决的表达问题选择参考示例或可编辑组件。 [参考图与视觉样式](../references/visual-style.md) · [绘图素材](../assets/README.md)
- 私人 PPTX 可用以下命令索引和搜索。索引保存在 `back_up/library/catalog.json`，也可读取已有的 `.local/library/catalog.json`。选取图片前先打开实际页面，检查来源和使用范围。 [参考输入](../references/design-and-priors.md) · [可运行的设计方案](../references/design-plan.md#compile-one-selected-composition)

```sh
python3 scripts/index_library.py --input /absolute/path/library.pptx --output-dir back_up/library
python3 scripts/afw.py search "attention" --include-private
```

- 局部修改先在当前 PPTX 中定位对象，使用原生对象编辑。使用场景辅助修改时，先确认场景和对象表与该 PPTX 版本一致。 [局部编辑](../references/local-editing.md) · [会话与审查](../references/workflow-session.md)

运行回归测试可用 `python3 -m unittest discover -s tests -v`。已配置 PPTX 运行时的环境可设置 `AFW_TEST_IMAGE_EXPORT=1`，同时验证原生图片导出和快速开始示例的完整导出。
