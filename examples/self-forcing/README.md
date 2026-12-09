# Self Forcing

![Self Forcing 的逐块生成、生成器调用与训练支路](overview-previews/self-forcing-faithful.png)

[场景 JSON](overview.scene.json) · [原生 PPTX](overview.pptx) · [对象对应表](overview.object-map.json) · [来源与使用说明](SOURCES.md)

从一个文本条件开始，沿同一序列看每块如何读取历史 KV、生成 latent 并追加新缓存。左下角展开一次生成器调用中的读缓存、去噪和写回。右下角展开视频级训练，雪花与火焰让冻结和可训练模块便于对照。实际案例所用雪花和火焰的来源见随图说明。

绘制相似时序结构时，可以在总览对齐时间步和缓存槽，把一次调用中真正改变缓存的操作放大，就近显示监督来源与去向。

使用相同的导出命令，把 `--scene` 参数换成 `examples/self-forcing/overview.scene.json`。生成的预览保留嵌入图片，PPTX 中的图片各自可替换。 [本地导出命令](../../docs/usage.md)
