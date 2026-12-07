# GSE90063 · 第 3 组三靶 · 少测 10%

本组的三个靶点为 **Nfkb1、Spi1、Stat1**，每个靶点轮流作为一次预测目标。点模型表里的靶点名可打开该次训练与验证曲线。粗体行是上面三行未取整分数的等权算术平均，四项指标均越高越好。

[切换到同一组合的零测](GSE90063-panel3-zero.md) · [其他三靶组合](README.md) · [四组汇总](../README.md) · [指标和基线公式（含负分实例）](../formulas.md) · [未取整数据](scores_by_triplet.csv)

## 模型

| 方法 | 本次还原的靶点 | ATE-Pearson ↑ | ATE-R² ↑ | Top20 Pearson ↑ | Top20 R² ↑ |
|---|---|---:|---:|---:|---:|
| PerturbedVAE | [Nfkb1](../../learning-curves/plots/PerturbedVAE/GSE90063/panel3/Nfkb1-few10.png) | 0.0712 | -0.1258 | 0.4848 | -0.4119 |
|  | [Spi1](../../learning-curves/plots/PerturbedVAE/GSE90063/panel3/Spi1-few10.png) | -0.0584 | -0.1758 | -0.4637 | -0.7488 |
|  | [Stat1](../../learning-curves/plots/PerturbedVAE/GSE90063/panel3/Stat1-few10.png) | 0.0043 | -0.0404 | 0.0115 | -0.0872 |
|  | **三靶平均** | **0.0057** | **-0.1140** | **0.0109** | **-0.4159** |
| SAMS-VAE | [Nfkb1](../../learning-curves/plots/SAMS-VAE/GSE90063/panel3/Nfkb1-few10.png) | 0.4197 | 0.0744 | 0.5732 | -0.2303 |
|  | [Spi1](../../learning-curves/plots/SAMS-VAE/GSE90063/panel3/Spi1-few10.png) | 0.2665 | 0.0127 | 0.4403 | -0.4430 |
|  | [Stat1](../../learning-curves/plots/SAMS-VAE/GSE90063/panel3/Stat1-few10.png) | 0.3273 | 0.0322 | 0.0393 | -0.1321 |
|  | **三靶平均** | **0.3379** | **0.0398** | **0.3509** | **-0.2685** |
| CRADLE-VAE | [Nfkb1](../../learning-curves/plots/CRADLE-VAE/GSE90063/panel3/Nfkb1-few10.png) | 0.6428 | 0.2141 | 0.9337 | 0.6593 |
|  | [Spi1](../../learning-curves/plots/CRADLE-VAE/GSE90063/panel3/Spi1-few10.png) | 0.5777 | 0.2754 | 0.8689 | 0.5464 |
|  | [Stat1](../../learning-curves/plots/CRADLE-VAE/GSE90063/panel3/Stat1-few10.png) | 0.4770 | -0.4068 | 0.8032 | 0.6396 |
|  | **三靶平均** | **0.5658** | **0.0276** | **0.8686** | **0.6151** |
| CellCap | [Nfkb1](../../learning-curves/plots/CellCap/GSE90063/panel3/Nfkb1-few10.png) | 0.2172 | -0.0311 | 0.5351 | -0.2514 |
|  | [Spi1](../../learning-curves/plots/CellCap/GSE90063/panel3/Spi1-few10.png) | 0.2252 | 0.0264 | 0.6650 | -0.3307 |
|  | [Stat1](../../learning-curves/plots/CellCap/GSE90063/panel3/Stat1-few10.png) | 0.0243 | -0.0165 | -0.0105 | -0.0855 |
|  | **三靶平均** | **0.1556** | **-0.0071** | **0.3965** | **-0.2225** |
| scDisInFact | [Nfkb1](../../learning-curves/plots/scDisInFact/GSE90063/panel3/Nfkb1-few10.png) | 0.4144 | -0.0804 | 0.8921 | 0.3759 |
|  | [Spi1](../../learning-curves/plots/scDisInFact/GSE90063/panel3/Spi1-few10.png) | 0.2859 | -0.6477 | 0.7881 | 0.3481 |
|  | [Stat1](../../learning-curves/plots/scDisInFact/GSE90063/panel3/Stat1-few10.png) | 0.2715 | -0.1381 | 0.8188 | 0.4367 |
|  | **三靶平均** | **0.3239** | **-0.2887** | **0.8330** | **0.3869** |
| scLAMBDA | [Nfkb1](../../learning-curves/plots/scLAMBDA/GSE90063/panel3/Nfkb1-few10.png) | 0.7601 | 0.5652 | 0.9324 | 0.5028 |
|  | [Spi1](../../learning-curves/plots/scLAMBDA/GSE90063/panel3/Spi1-few10.png) | 0.6906 | 0.4665 | 0.9182 | 0.6993 |
|  | [Stat1](../../learning-curves/plots/scLAMBDA/GSE90063/panel3/Stat1-few10.png) | 0.7004 | 0.3879 | 0.9644 | 0.8523 |
|  | **三靶平均** | **0.7170** | **0.4732** | **0.9384** | **0.6848** |
| Scouter | [Nfkb1](../../learning-curves/plots/Scouter/GSE90063/panel3/Nfkb1-few10.png) | 0.3272 | -6.0005 | 0.8700 | -0.7317 |
|  | [Spi1](../../learning-curves/plots/Scouter/GSE90063/panel3/Spi1-few10.png) | 0.4200 | -0.6506 | 0.8600 | 0.7296 |
|  | [Stat1](../../learning-curves/plots/Scouter/GSE90063/panel3/Stat1-few10.png) | 0.4540 | -1.1659 | 0.8420 | 0.5966 |
|  | **三靶平均** | **0.4004** | **-2.6056** | **0.8573** | **0.1982** |
| PerturBench LatentAdditive | [Nfkb1](../../learning-curves/plots/LatentAdditive/GSE90063/panel3/Nfkb1-few10.png) | 0.8085 | 0.6467 | 0.9713 | 0.8004 |
|  | [Spi1](../../learning-curves/plots/LatentAdditive/GSE90063/panel3/Spi1-few10.png) | 0.6508 | 0.4180 | 0.9089 | 0.6914 |
|  | [Stat1](../../learning-curves/plots/LatentAdditive/GSE90063/panel3/Stat1-few10.png) | 0.7010 | 0.4184 | 0.9359 | 0.8466 |
|  | **三靶平均** | **0.7201** | **0.4944** | **0.9387** | **0.7795** |
| Set Transformer | [Nfkb1](../../learning-curves/plots/SetTransformer/GSE90063/panel3/Nfkb1-few10.png) | 0.6935 | 0.3356 | 0.9361 | 0.7701 |
|  | [Spi1](../../learning-curves/plots/SetTransformer/GSE90063/panel3/Spi1-few10.png) | 0.4934 | -0.4247 | 0.8613 | 0.7338 |
|  | [Stat1](../../learning-curves/plots/SetTransformer/GSE90063/panel3/Stat1-few10.png) | 0.6017 | -0.1089 | 0.9122 | 0.8087 |
|  | **三靶平均** | **0.5962** | **-0.0660** | **0.9032** | **0.7709** |
| Janossy Pooling | [Nfkb1](../../learning-curves/plots/JanossyPooling/GSE90063/panel3/Nfkb1-few10.png) | 0.7101 | 0.4662 | 0.9377 | 0.6511 |
|  | [Spi1](../../learning-curves/plots/JanossyPooling/GSE90063/panel3/Spi1-few10.png) | 0.5103 | 0.0442 | 0.9005 | 0.5375 |
|  | [Stat1](../../learning-curves/plots/JanossyPooling/GSE90063/panel3/Stat1-few10.png) | 0.5974 | 0.0107 | 0.9260 | 0.8152 |
|  | **三靶平均** | **0.6059** | **0.1737** | **0.9214** | **0.6679** |
| NAM | [Nfkb1](../../learning-curves/plots/NAM/GSE90063/panel3/Nfkb1-few10.png) | 0.3364 | -0.3173 | 0.6984 | 0.2181 |
|  | [Spi1](../../learning-curves/plots/NAM/GSE90063/panel3/Spi1-few10.png) | 0.2621 | -0.3820 | 0.7865 | 0.3729 |
|  | [Stat1](../../learning-curves/plots/NAM/GSE90063/panel3/Stat1-few10.png) | 0.1469 | -0.8159 | 0.4598 | 0.1903 |
|  | **三靶平均** | **0.2485** | **-0.5051** | **0.6482** | **0.2605** |

## 简单基线

| 方法 | 本次还原的靶点 | ATE-Pearson ↑ | ATE-R² ↑ | Top20 Pearson ↑ | Top20 R² ↑ |
|---|---|---:|---:|---:|---:|
| 训练条件平均效应 | Nfkb1 | 0.7585 | 0.4123 | 0.9719 | 0.9107 |
|  | Spi1 | 0.6136 | 0.0993 | 0.9075 | 0.8187 |
|  | Stat1 | 0.6133 | -0.4766 | 0.9102 | 0.4235 |
|  | **三靶平均** | **0.6618** | **0.0117** | **0.9299** | **0.7176** |
| 双靶减搭档 | Nfkb1 | 0.3125 | -0.4423 | 0.8556 | 0.6502 |
|  | Spi1 | 0.2537 | -0.9601 | 0.8944 | 0.7845 |
|  | Stat1 | 0.0802 | -1.2746 | 0.6332 | 0.3905 |
|  | **三靶平均** | **0.2154** | **-0.8923** | **0.7944** | **0.6084** |
| 三靶减搭档双靶 | Nfkb1 | 0.0118 | -8.4733 | -0.5808 | -3.3990 |
|  | Spi1 | 0.0677 | -5.8555 | -0.0242 | -0.7821 |
|  | Stat1 | -0.0365 | -12.6152 | -0.2783 | -4.8521 |
|  | **三靶平均** | **0.0143** | **-8.9813** | **-0.2944** | **-3.0110** |
| 三靶校正 | Nfkb1 | 0.1671 | -12.1588 | 0.8322 | -1.5442 |
|  | Spi1 | 0.1340 | -10.5223 | 0.9146 | -0.4084 |
|  | Stat1 | 0.0738 | -17.7135 | 0.4931 | -4.1409 |
|  | **三靶平均** | **0.1250** | **-13.4649** | **0.7467** | **-2.0312** |
| 零效应 | Nfkb1 | — | -0.0833 | — | -0.4258 |
|  | Spi1 | — | -0.0291 | — | -0.4949 |
|  | Stat1 | — | -0.0098 | — | -0.0934 |
|  | **三靶平均** | **—** | **-0.0407** | **—** | **-0.3381** |
| 可见单靶均值 | Nfkb1 | 0.5320 | -0.2554 | 0.9095 | 0.5688 |
|  | Spi1 | 0.2973 | -1.4585 | 0.5131 | 0.2012 |
|  | Stat1 | 0.4439 | -1.0423 | 0.7358 | 0.5095 |
|  | **三靶平均** | **0.4244** | **-0.9187** | **0.7195** | **0.4265** |

零效应基线的预测在所有基因上恒为零，因此两项 Pearson 均无定义，表中记作「—」。
