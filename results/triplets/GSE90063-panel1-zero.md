# GSE90063 · 第 1 组三靶 · 零测

本组的三个靶点为 **Nfkb1、Stat1、Stat3**，每个靶点轮流作为一次预测目标。点模型表里的靶点名可打开该次训练与验证曲线。粗体行是上面三行未取整分数的等权算术平均，四项指标均越高越好。

[切换到同一组合的少测 10%](GSE90063-panel1-few10.md) · [其他三靶组合](README.md) · [四组汇总](../README.md) · [指标和基线公式（含负分实例）](../formulas.md) · [未取整数据](scores_by_triplet.csv)

## 模型

| 方法 | 本次还原的靶点 | ATE-Pearson ↑ | ATE-R² ↑ | Top20 Pearson ↑ | Top20 R² ↑ |
|---|---|---:|---:|---:|---:|
| PerturbedVAE | [Nfkb1](../../learning-curves/plots/PerturbedVAE/GSE90063/panel1/Nfkb1-zero.png) | 0.0685 | -0.1690 | 0.5154 | -0.4188 |
|  | [Stat1](../../learning-curves/plots/PerturbedVAE/GSE90063/panel1/Stat1-zero.png) | -0.0492 | -0.1150 | -0.6890 | -0.2585 |
|  | [Stat3](../../learning-curves/plots/PerturbedVAE/GSE90063/panel1/Stat3-zero.png) | -0.0023 | -0.1249 | 0.4296 | -0.0834 |
|  | **三靶平均** | **0.0057** | **-0.1363** | **0.0853** | **-0.2536** |
| SAMS-VAE | [Nfkb1](../../learning-curves/plots/SAMS-VAE/GSE90063/panel1/Nfkb1-zero.png) | 0.3174 | -0.0442 | 0.5467 | -0.3118 |
|  | [Stat1](../../learning-curves/plots/SAMS-VAE/GSE90063/panel1/Stat1-zero.png) | 0.2479 | -0.0245 | -0.0450 | -0.1426 |
|  | [Stat3](../../learning-curves/plots/SAMS-VAE/GSE90063/panel1/Stat3-zero.png) | 0.3621 | 0.1120 | 0.6373 | 0.1448 |
|  | **三靶平均** | **0.3091** | **0.0144** | **0.3796** | **-0.1032** |
| CRADLE-VAE | [Nfkb1](../../learning-curves/plots/CRADLE-VAE/GSE90063/panel1/Nfkb1-zero.png) | 0.6763 | 0.2584 | 0.9641 | 0.6668 |
|  | [Stat1](../../learning-curves/plots/CRADLE-VAE/GSE90063/panel1/Stat1-zero.png) | 0.5926 | 0.2939 | 0.8896 | 0.6657 |
|  | [Stat3](../../learning-curves/plots/CRADLE-VAE/GSE90063/panel1/Stat3-zero.png) | 0.4972 | 0.1331 | 0.8805 | 0.6174 |
|  | **三靶平均** | **0.5887** | **0.2284** | **0.9114** | **0.6499** |
| CellCap | [Nfkb1](../../learning-curves/plots/CellCap/GSE90063/panel1/Nfkb1-zero.png) | 0.1042 | -0.0684 | 0.2539 | -0.3706 |
|  | [Stat1](../../learning-curves/plots/CellCap/GSE90063/panel1/Stat1-zero.png) | 0.0254 | -0.0101 | 0.2045 | -0.0833 |
|  | [Stat3](../../learning-curves/plots/CellCap/GSE90063/panel1/Stat3-zero.png) | -0.0078 | -0.0157 | -0.3313 | -0.1427 |
|  | **三靶平均** | **0.0406** | **-0.0314** | **0.0424** | **-0.1989** |
| scDisInFact | [Nfkb1](../../learning-curves/plots/scDisInFact/GSE90063/panel1/Nfkb1-zero.png) | 0.4810 | 0.0164 | 0.9458 | 0.7424 |
|  | [Stat1](../../learning-curves/plots/scDisInFact/GSE90063/panel1/Stat1-zero.png) | 0.2932 | -0.3828 | 0.8385 | 0.6411 |
|  | [Stat3](../../learning-curves/plots/scDisInFact/GSE90063/panel1/Stat3-zero.png) | 0.2771 | -0.6019 | 0.6206 | 0.3601 |
|  | **三靶平均** | **0.3504** | **-0.3228** | **0.8016** | **0.5812** |
| scLAMBDA | [Nfkb1](../../learning-curves/plots/scLAMBDA/GSE90063/panel1/Nfkb1-zero.png) | 0.7138 | 0.4867 | 0.8985 | 0.6482 |
|  | [Stat1](../../learning-curves/plots/scLAMBDA/GSE90063/panel1/Stat1-zero.png) | 0.6912 | 0.2536 | 0.9599 | 0.8201 |
|  | [Stat3](../../learning-curves/plots/scLAMBDA/GSE90063/panel1/Stat3-zero.png) | 0.6201 | 0.2656 | 0.8827 | 0.6937 |
|  | **三靶平均** | **0.6750** | **0.3353** | **0.9137** | **0.7207** |
| Scouter | [Nfkb1](../../learning-curves/plots/Scouter/GSE90063/panel1/Nfkb1-zero.png) | 0.5831 | 0.0389 | 0.9395 | 0.8694 |
|  | [Stat1](../../learning-curves/plots/Scouter/GSE90063/panel1/Stat1-zero.png) | 0.5831 | -0.2193 | 0.9303 | 0.8069 |
|  | [Stat3](../../learning-curves/plots/Scouter/GSE90063/panel1/Stat3-zero.png) | 0.4888 | -0.9793 | 0.9005 | 0.6549 |
|  | **三靶平均** | **0.5516** | **-0.3866** | **0.9234** | **0.7771** |
| PerturBench LatentAdditive | [Nfkb1](../../learning-curves/plots/LatentAdditive/GSE90063/panel1/Nfkb1-zero.png) | 0.7784 | 0.6011 | 0.9513 | 0.7474 |
|  | [Stat1](../../learning-curves/plots/LatentAdditive/GSE90063/panel1/Stat1-zero.png) | 0.6473 | -0.2579 | 0.9433 | 0.6798 |
|  | [Stat3](../../learning-curves/plots/LatentAdditive/GSE90063/panel1/Stat3-zero.png) | 0.5955 | -0.0512 | 0.8985 | 0.7059 |
|  | **三靶平均** | **0.6737** | **0.0973** | **0.9311** | **0.7110** |
| Set Transformer | [Nfkb1](../../learning-curves/plots/SetTransformer/GSE90063/panel1/Nfkb1-zero.png) | 0.5852 | -0.4413 | 0.8869 | 0.7484 |
|  | [Stat1](../../learning-curves/plots/SetTransformer/GSE90063/panel1/Stat1-zero.png) | 0.5231 | -1.6744 | 0.9168 | 0.7181 |
|  | [Stat3](../../learning-curves/plots/SetTransformer/GSE90063/panel1/Stat3-zero.png) | 0.5120 | -1.4191 | 0.8934 | 0.6246 |
|  | **三靶平均** | **0.5401** | **-1.1783** | **0.8990** | **0.6970** |
| Janossy Pooling | [Nfkb1](../../learning-curves/plots/JanossyPooling/GSE90063/panel1/Nfkb1-zero.png) | 0.6694 | 0.4401 | 0.9098 | 0.4847 |
|  | [Stat1](../../learning-curves/plots/JanossyPooling/GSE90063/panel1/Stat1-zero.png) | 0.5604 | 0.0544 | 0.9257 | 0.7475 |
|  | [Stat3](../../learning-curves/plots/JanossyPooling/GSE90063/panel1/Stat3-zero.png) | 0.5383 | 0.1009 | 0.8953 | 0.6250 |
|  | **三靶平均** | **0.5894** | **0.1985** | **0.9103** | **0.6191** |
| NAM | [Nfkb1](../../learning-curves/plots/NAM/GSE90063/panel1/Nfkb1-zero.png) | 0.2192 | -0.2448 | 0.9122 | 0.3812 |
|  | [Stat1](../../learning-curves/plots/NAM/GSE90063/panel1/Stat1-zero.png) | 0.0741 | -0.6835 | -0.0436 | -0.1810 |
|  | [Stat3](../../learning-curves/plots/NAM/GSE90063/panel1/Stat3-zero.png) | 0.1744 | -0.3424 | 0.5772 | 0.2615 |
|  | **三靶平均** | **0.1559** | **-0.4236** | **0.4819** | **0.1539** |

## 简单基线

| 方法 | 本次还原的靶点 | ATE-Pearson ↑ | ATE-R² ↑ | Top20 Pearson ↑ | Top20 R² ↑ |
|---|---|---:|---:|---:|---:|
| 训练条件平均效应 | Nfkb1 | 0.7748 | 0.5598 | 0.9385 | 0.7863 |
|  | Stat1 | 0.6892 | 0.0791 | 0.9577 | 0.7970 |
|  | Stat3 | 0.6085 | 0.0908 | 0.8934 | 0.7350 |
|  | **三靶平均** | **0.6908** | **0.2433** | **0.9299** | **0.7728** |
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

零效应基线的预测在所有基因上恒为零，因此两项 Pearson 均无定义，表中记作「—」。
零测没有开放目标单靶训练细胞，因此此页包含五条可计算的基线。
