# SAMS-VAE · 三靶轮换

[按组合逐一查看三靶分数和组均值](../results/triplets/README.md) · [SAMS-VAE 的全部 48 张训练曲线](../learning-curves/methods/SAMS-VAE.md)

这组图单独展示 SAMS-VAE 在本实验中的预测。主图用 GSE211862 第一组的 Myod1 举例，展示真实单靶效应和模型预测；合并成绩请读完整四组的逐靶表。

[中文主图](myod1-zh.png) · [English figure](myod1-en.png) · [中英文图注](captions.txt) · [中文 SVG](myod1-zh.svg) · [English SVG](myod1-en.svg)

[任务设计与结果六图 PDF](design-and-results.pdf) · [训练曲线与逐靶结果四图 PDF](target-results-and-loss.pdf) · [所有方法的结果表](../results/README.md) · [查找和重画任意一轮训练曲线](../learning-curves/README.md)

## 图上的分数对应结果表的哪一列？

| 在哪里看 | 对应的结果列与读法 |
|---|---|
| [设计六图，第 4 页](design-and-results.pdf#page=4) | 四行自上而下依次为 **ATE-Pearson、ATE-R²、Top20 Pearson、Top20 R²**。蓝点表示逐靶分数，橙色菱形表示四组等权平均。 |
| [设计六图，第 5 页](design-and-results.pdf#page=5) | 只看 Myod1 实测绝对效应最大的 20 个基因。图下注明 **Top20 Pearson = 0.8358、Top20 R² = −0.2947**。 |
| [逐靶四图，第 4 页](target-results-and-loss.pdf#page=4) | 每幅散点图对应一个靶点。图上第一行列出 **ATE-Pearson、ATE-R²**，使用全部 2,000 个基因；第二行列出 **Top20 Pearson、Top20 R²**，使用方形标记的 20 个基因。 |
| [训练曲线，第 3 页](target-results-and-loss.pdf#page=3) | 训练和验证按优化步记录损失。标题旁的**测试 ATE-Pearson** 来自最终选中检查点在留出单靶细胞上的评分。 |

[四项指标、六条基线的公式及负分实例](../results/formulas.md) · [对应折的逐靶原始分数](../results/triplets/GSE211862-panel1-zero.md)
