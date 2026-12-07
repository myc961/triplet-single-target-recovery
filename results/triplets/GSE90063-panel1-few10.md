# GSE90063 · 第 1 组三靶 · 少测 10%

本组的三个靶点为 **Nfkb1、Stat1、Stat3**，每个靶点轮流作为一次预测目标。点模型表里的靶点名可打开该次训练与验证曲线。粗体行是上面三行未取整分数的等权算术平均，四项指标均越高越好。

[切换到同一组合的零测](GSE90063-panel1-zero.md) · [其他三靶组合](README.md) · [四组汇总](../README.md) · [指标和基线公式（含负分实例）](../formulas.md) · [未取整数据](scores_by_triplet.csv)

## 模型

| 方法 | 本次还原的靶点 | ATE-Pearson ↑ | ATE-R² ↑ | Top20 Pearson ↑ | Top20 R² ↑ |
|---|---|---:|---:|---:|---:|
| PerturbedVAE | [Nfkb1](../../learning-curves/plots/PerturbedVAE/GSE90063/panel1/Nfkb1-few10.png) | 0.1006 | -0.0899 | 0.7533 | -0.2927 |
|  | [Stat1](../../learning-curves/plots/PerturbedVAE/GSE90063/panel1/Stat1-few10.png) | -0.0642 | -0.1718 | -0.5126 | -0.2846 |
|  | [Stat3](../../learning-curves/plots/PerturbedVAE/GSE90063/panel1/Stat3-few10.png) | -0.0362 | -0.3642 | -0.2071 | -0.3934 |
|  | **三靶平均** | **0.0001** | **-0.2086** | **0.0112** | **-0.3235** |
| SAMS-VAE | [Nfkb1](../../learning-curves/plots/SAMS-VAE/GSE90063/panel1/Nfkb1-few10.png) | 0.3349 | 0.0248 | 0.6562 | -0.2371 |
|  | [Stat1](../../learning-curves/plots/SAMS-VAE/GSE90063/panel1/Stat1-few10.png) | 0.2543 | -0.0367 | -0.1850 | -0.2519 |
|  | [Stat3](../../learning-curves/plots/SAMS-VAE/GSE90063/panel1/Stat3-few10.png) | 0.3312 | 0.0866 | 0.5536 | 0.0963 |
|  | **三靶平均** | **0.3068** | **0.0249** | **0.3416** | **-0.1309** |
| CRADLE-VAE | [Nfkb1](../../learning-curves/plots/CRADLE-VAE/GSE90063/panel1/Nfkb1-few10.png) | 0.6859 | 0.4227 | 0.9635 | 0.6472 |
|  | [Stat1](../../learning-curves/plots/CRADLE-VAE/GSE90063/panel1/Stat1-few10.png) | 0.5749 | 0.1710 | 0.9266 | 0.7082 |
|  | [Stat3](../../learning-curves/plots/CRADLE-VAE/GSE90063/panel1/Stat3-few10.png) | 0.4957 | 0.1213 | 0.8649 | 0.6218 |
|  | **三靶平均** | **0.5855** | **0.2383** | **0.9183** | **0.6591** |
| CellCap | [Nfkb1](../../learning-curves/plots/CellCap/GSE90063/panel1/Nfkb1-few10.png) | -0.0416 | -0.0842 | -0.4438 | -0.4290 |
|  | [Stat1](../../learning-curves/plots/CellCap/GSE90063/panel1/Stat1-few10.png) | 0.0462 | -0.0085 | 0.1343 | -0.0924 |
|  | [Stat3](../../learning-curves/plots/CellCap/GSE90063/panel1/Stat3-few10.png) | 0.0271 | -0.0122 | 0.2726 | -0.1347 |
|  | **三靶平均** | **0.0106** | **-0.0350** | **-0.0123** | **-0.2187** |
| scDisInFact | [Nfkb1](../../learning-curves/plots/scDisInFact/GSE90063/panel1/Nfkb1-few10.png) | 0.4242 | -0.0538 | 0.9104 | 0.4324 |
|  | [Stat1](../../learning-curves/plots/scDisInFact/GSE90063/panel1/Stat1-few10.png) | 0.2461 | -0.3440 | 0.7128 | 0.3707 |
|  | [Stat3](../../learning-curves/plots/scDisInFact/GSE90063/panel1/Stat3-few10.png) | 0.1935 | -1.0155 | 0.5410 | 0.2134 |
|  | **三靶平均** | **0.2879** | **-0.4711** | **0.7214** | **0.3388** |
| scLAMBDA | [Nfkb1](../../learning-curves/plots/scLAMBDA/GSE90063/panel1/Nfkb1-few10.png) | 0.7495 | 0.5568 | 0.9247 | 0.5749 |
|  | [Stat1](../../learning-curves/plots/scLAMBDA/GSE90063/panel1/Stat1-few10.png) | 0.6979 | 0.4364 | 0.9445 | 0.7339 |
|  | [Stat3](../../learning-curves/plots/scLAMBDA/GSE90063/panel1/Stat3-few10.png) | 0.6670 | 0.4365 | 0.9362 | 0.6788 |
|  | **三靶平均** | **0.7048** | **0.4765** | **0.9351** | **0.6626** |
| Scouter | [Nfkb1](../../learning-curves/plots/Scouter/GSE90063/panel1/Nfkb1-few10.png) | 0.6214 | 0.0315 | 0.9626 | 0.6627 |
|  | [Stat1](../../learning-curves/plots/Scouter/GSE90063/panel1/Stat1-few10.png) | 0.5098 | -0.6203 | 0.7732 | 0.4971 |
|  | [Stat3](../../learning-curves/plots/Scouter/GSE90063/panel1/Stat3-few10.png) | 0.4851 | -0.5302 | 0.8481 | 0.6865 |
|  | **三靶平均** | **0.5388** | **-0.3730** | **0.8613** | **0.6154** |
| PerturBench LatentAdditive | [Nfkb1](../../learning-curves/plots/LatentAdditive/GSE90063/panel1/Nfkb1-few10.png) | 0.7701 | 0.5844 | 0.9514 | 0.6879 |
|  | [Stat1](../../learning-curves/plots/LatentAdditive/GSE90063/panel1/Stat1-few10.png) | 0.7077 | 0.3943 | 0.9581 | 0.8584 |
|  | [Stat3](../../learning-curves/plots/LatentAdditive/GSE90063/panel1/Stat3-few10.png) | 0.6073 | 0.3350 | 0.9191 | 0.6648 |
|  | **三靶平均** | **0.6951** | **0.4379** | **0.9429** | **0.7371** |
| Set Transformer | [Nfkb1](../../learning-curves/plots/SetTransformer/GSE90063/panel1/Nfkb1-few10.png) | 0.6749 | 0.3539 | 0.8899 | 0.6344 |
|  | [Stat1](../../learning-curves/plots/SetTransformer/GSE90063/panel1/Stat1-few10.png) | 0.5685 | -0.3020 | 0.9144 | 0.8077 |
|  | [Stat3](../../learning-curves/plots/SetTransformer/GSE90063/panel1/Stat3-few10.png) | 0.4616 | -0.4649 | 0.8718 | 0.7195 |
|  | **三靶平均** | **0.5683** | **-0.1376** | **0.8920** | **0.7205** |
| Janossy Pooling | [Nfkb1](../../learning-curves/plots/JanossyPooling/GSE90063/panel1/Nfkb1-few10.png) | 0.6964 | 0.4721 | 0.9235 | 0.5665 |
|  | [Stat1](../../learning-curves/plots/JanossyPooling/GSE90063/panel1/Stat1-few10.png) | 0.5870 | 0.0257 | 0.9308 | 0.7985 |
|  | [Stat3](../../learning-curves/plots/JanossyPooling/GSE90063/panel1/Stat3-few10.png) | 0.5258 | 0.0160 | 0.8995 | 0.7112 |
|  | **三靶平均** | **0.6031** | **0.1713** | **0.9180** | **0.6920** |
| NAM | [Nfkb1](../../learning-curves/plots/NAM/GSE90063/panel1/Nfkb1-few10.png) | 0.3412 | 0.0057 | 0.9374 | 0.3715 |
|  | [Stat1](../../learning-curves/plots/NAM/GSE90063/panel1/Stat1-few10.png) | 0.1893 | -0.2847 | 0.2089 | -0.0106 |
|  | [Stat3](../../learning-curves/plots/NAM/GSE90063/panel1/Stat3-few10.png) | 0.2312 | -0.1831 | 0.6313 | 0.2840 |
|  | **三靶平均** | **0.2539** | **-0.1540** | **0.5925** | **0.2150** |

## 简单基线

| 方法 | 本次还原的靶点 | ATE-Pearson ↑ | ATE-R² ↑ | Top20 Pearson ↑ | Top20 R² ↑ |
|---|---|---:|---:|---:|---:|
| 训练条件平均效应 | Nfkb1 | 0.7942 | 0.6069 | 0.9676 | 0.8288 |
|  | Stat1 | 0.6975 | 0.1520 | 0.9561 | 0.8209 |
|  | Stat3 | 0.6177 | 0.1653 | 0.9183 | 0.7877 |
|  | **三靶平均** | **0.7031** | **0.3080** | **0.9473** | **0.8125** |
| 双靶减搭档 | Nfkb1 | 0.3288 | -0.2043 | 0.9217 | 0.7304 |
|  | Stat1 | 0.0852 | -0.9344 | 0.5282 | 0.2608 |
|  | Stat3 | 0.1526 | -0.8246 | 0.5738 | 0.3271 |
|  | **三靶平均** | **0.1889** | **-0.6545** | **0.6746** | **0.4394** |
| 三靶减搭档双靶 | Nfkb1 | -0.2241 | -4.1144 | -0.5134 | -2.3295 |
|  | Stat1 | -0.1484 | -4.6105 | -0.6510 | -4.2238 |
|  | Stat3 | -0.1215 | -2.5586 | -0.4640 | -1.5730 |
|  | **三靶平均** | **-0.1646** | **-3.7612** | **-0.5428** | **-2.7088** |
| 三靶校正 | Nfkb1 | 0.3604 | -6.1167 | 0.8932 | -0.5220 |
|  | Stat1 | 0.1569 | -9.0253 | 0.6771 | -1.6066 |
|  | Stat3 | 0.1798 | -7.5114 | 0.6240 | -1.0802 |
|  | **三靶平均** | **0.2324** | **-7.5511** | **0.7314** | **-1.0696** |
| 零效应 | Nfkb1 | — | -0.0835 | — | -0.4258 |
|  | Stat1 | — | -0.0098 | — | -0.0934 |
|  | Stat3 | — | -0.0122 | — | -0.1348 |
|  | **三靶平均** | **—** | **-0.0351** | **—** | **-0.2180** |
| 可见单靶均值 | Nfkb1 | 0.5332 | -0.2526 | 0.9095 | 0.5688 |
|  | Stat1 | 0.4429 | -1.0411 | 0.7358 | 0.5095 |
|  | Stat3 | 0.3075 | -1.7358 | 0.6614 | 0.2783 |
|  | **三靶平均** | **0.4279** | **-1.0098** | **0.7689** | **0.4522** |

零效应基线的预测在所有基因上恒为零，因此两项 Pearson 均无定义，表中记作「—」。
