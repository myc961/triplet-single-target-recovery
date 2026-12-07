# GSE90063 · 第 2 组三靶 · 少测 10%

本组的三个靶点为 **Nfkb1、Rel、Stat1**，每个靶点轮流作为一次预测目标。点模型表里的靶点名可打开该次训练与验证曲线。粗体行是上面三行未取整分数的等权算术平均，四项指标均越高越好。

[切换到同一组合的零测](GSE90063-panel2-zero.md) · [其他三靶组合](README.md) · [四组汇总](../README.md) · [指标和基线公式（含负分实例）](../formulas.md) · [未取整数据](scores_by_triplet.csv)

## 模型

| 方法 | 本次还原的靶点 | ATE-Pearson ↑ | ATE-R² ↑ | Top20 Pearson ↑ | Top20 R² ↑ |
|---|---|---:|---:|---:|---:|
| PerturbedVAE | [Nfkb1](../../learning-curves/plots/PerturbedVAE/GSE90063/panel2/Nfkb1-few10.png) | 0.0931 | -0.1128 | 0.5465 | -0.3887 |
|  | [Rel](../../learning-curves/plots/PerturbedVAE/GSE90063/panel2/Rel-few10.png) | -0.0054 | -0.0433 | -0.1922 | -0.0345 |
|  | [Stat1](../../learning-curves/plots/PerturbedVAE/GSE90063/panel2/Stat1-few10.png) | -0.0136 | -0.0365 | -0.2092 | -0.1306 |
|  | **三靶平均** | **0.0247** | **-0.0642** | **0.0484** | **-0.1846** |
| SAMS-VAE | [Nfkb1](../../learning-curves/plots/SAMS-VAE/GSE90063/panel2/Nfkb1-few10.png) | 0.4064 | 0.0271 | 0.7362 | -0.1419 |
|  | [Rel](../../learning-curves/plots/SAMS-VAE/GSE90063/panel2/Rel-few10.png) | 0.4144 | 0.1264 | 0.4415 | 0.1454 |
|  | [Stat1](../../learning-curves/plots/SAMS-VAE/GSE90063/panel2/Stat1-few10.png) | 0.2775 | -0.0919 | -0.0301 | -0.2620 |
|  | **三靶平均** | **0.3661** | **0.0205** | **0.3825** | **-0.0862** |
| CRADLE-VAE | [Nfkb1](../../learning-curves/plots/CRADLE-VAE/GSE90063/panel2/Nfkb1-few10.png) | 0.6723 | 0.3324 | 0.9416 | 0.6670 |
|  | [Rel](../../learning-curves/plots/CRADLE-VAE/GSE90063/panel2/Rel-few10.png) | 0.5412 | 0.1946 | 0.7914 | 0.5814 |
|  | [Stat1](../../learning-curves/plots/CRADLE-VAE/GSE90063/panel2/Stat1-few10.png) | 0.5938 | 0.2191 | 0.7850 | 0.5985 |
|  | **三靶平均** | **0.6024** | **0.2487** | **0.8393** | **0.6156** |
| CellCap | [Nfkb1](../../learning-curves/plots/CellCap/GSE90063/panel2/Nfkb1-few10.png) | 0.0248 | -0.0839 | 0.3037 | -0.4246 |
|  | [Rel](../../learning-curves/plots/CellCap/GSE90063/panel2/Rel-few10.png) | 0.0168 | -0.0316 | -0.1262 | -0.0120 |
|  | [Stat1](../../learning-curves/plots/CellCap/GSE90063/panel2/Stat1-few10.png) | 0.1341 | 0.0101 | 0.4552 | -0.0102 |
|  | **三靶平均** | **0.0586** | **-0.0352** | **0.2109** | **-0.1489** |
| scDisInFact | [Nfkb1](../../learning-curves/plots/scDisInFact/GSE90063/panel2/Nfkb1-few10.png) | 0.4758 | -0.0061 | 0.9167 | 0.4646 |
|  | [Rel](../../learning-curves/plots/scDisInFact/GSE90063/panel2/Rel-few10.png) | 0.2436 | -0.2185 | 0.7396 | 0.4318 |
|  | [Stat1](../../learning-curves/plots/scDisInFact/GSE90063/panel2/Stat1-few10.png) | 0.2467 | -0.3014 | 0.8556 | 0.4127 |
|  | **三靶平均** | **0.3220** | **-0.1753** | **0.8373** | **0.4364** |
| scLAMBDA | [Nfkb1](../../learning-curves/plots/scLAMBDA/GSE90063/panel2/Nfkb1-few10.png) | 0.7529 | 0.5513 | 0.9519 | 0.7444 |
|  | [Rel](../../learning-curves/plots/scLAMBDA/GSE90063/panel2/Rel-few10.png) | 0.6256 | 0.1131 | 0.8455 | 0.6167 |
|  | [Stat1](../../learning-curves/plots/scLAMBDA/GSE90063/panel2/Stat1-few10.png) | 0.7177 | 0.4155 | 0.9616 | 0.8283 |
|  | **三靶平均** | **0.6988** | **0.3600** | **0.9197** | **0.7298** |
| Scouter | [Nfkb1](../../learning-curves/plots/Scouter/GSE90063/panel2/Nfkb1-few10.png) | 0.5753 | 0.0301 | 0.9150 | 0.5624 |
|  | [Rel](../../learning-curves/plots/Scouter/GSE90063/panel2/Rel-few10.png) | 0.4756 | -0.4119 | 0.8468 | 0.6843 |
|  | [Stat1](../../learning-curves/plots/Scouter/GSE90063/panel2/Stat1-few10.png) | 0.5023 | -0.3653 | 0.8186 | 0.6595 |
|  | **三靶平均** | **0.5177** | **-0.2490** | **0.8601** | **0.6354** |
| PerturBench LatentAdditive | [Nfkb1](../../learning-curves/plots/LatentAdditive/GSE90063/panel2/Nfkb1-few10.png) | 0.7712 | 0.5936 | 0.9566 | 0.7161 |
|  | [Rel](../../learning-curves/plots/LatentAdditive/GSE90063/panel2/Rel-few10.png) | 0.6672 | 0.3772 | 0.9270 | 0.7401 |
|  | [Stat1](../../learning-curves/plots/LatentAdditive/GSE90063/panel2/Stat1-few10.png) | 0.7156 | 0.4051 | 0.9225 | 0.8017 |
|  | **三靶平均** | **0.7180** | **0.4587** | **0.9353** | **0.7526** |
| Set Transformer | [Nfkb1](../../learning-curves/plots/SetTransformer/GSE90063/panel2/Nfkb1-few10.png) | 0.6498 | 0.2745 | 0.9232 | 0.7216 |
|  | [Rel](../../learning-curves/plots/SetTransformer/GSE90063/panel2/Rel-few10.png) | 0.4452 | -0.5756 | 0.8778 | 0.6567 |
|  | [Stat1](../../learning-curves/plots/SetTransformer/GSE90063/panel2/Stat1-few10.png) | 0.5811 | -0.3463 | 0.9172 | 0.7049 |
|  | **三靶平均** | **0.5587** | **-0.2158** | **0.9061** | **0.6944** |
| Janossy Pooling | [Nfkb1](../../learning-curves/plots/JanossyPooling/GSE90063/panel2/Nfkb1-few10.png) | 0.6823 | 0.4256 | 0.9463 | 0.6451 |
|  | [Rel](../../learning-curves/plots/JanossyPooling/GSE90063/panel2/Rel-few10.png) | 0.5081 | -0.1858 | 0.8861 | 0.6447 |
|  | [Stat1](../../learning-curves/plots/JanossyPooling/GSE90063/panel2/Stat1-few10.png) | 0.5741 | -0.0697 | 0.9346 | 0.8101 |
|  | **三靶平均** | **0.5882** | **0.0567** | **0.9223** | **0.7000** |
| NAM | [Nfkb1](../../learning-curves/plots/NAM/GSE90063/panel2/Nfkb1-few10.png) | 0.4004 | -0.1538 | 0.9103 | 0.5154 |
|  | [Rel](../../learning-curves/plots/NAM/GSE90063/panel2/Rel-few10.png) | 0.2276 | -0.7719 | 0.7748 | 0.3871 |
|  | [Stat1](../../learning-curves/plots/NAM/GSE90063/panel2/Stat1-few10.png) | 0.1912 | -0.9322 | 0.6612 | 0.3619 |
|  | **三靶平均** | **0.2731** | **-0.6193** | **0.7821** | **0.4214** |

## 简单基线

| 方法 | 本次还原的靶点 | ATE-Pearson ↑ | ATE-R² ↑ | Top20 Pearson ↑ | Top20 R² ↑ |
|---|---|---:|---:|---:|---:|
| 训练条件平均效应 | Nfkb1 | 0.7682 | 0.4938 | 0.9581 | 0.9055 |
|  | Rel | 0.5744 | -0.3926 | 0.9088 | 0.7028 |
|  | Stat1 | 0.6372 | -0.1890 | 0.8875 | 0.5182 |
|  | **三靶平均** | **0.6599** | **-0.0293** | **0.9181** | **0.7088** |
| 双靶减搭档 | Nfkb1 | 0.3600 | -0.4507 | 0.8808 | 0.7210 |
|  | Rel | 0.1249 | -1.5999 | 0.4297 | 0.0007 |
|  | Stat1 | 0.1059 | -1.5991 | 0.7166 | 0.2746 |
|  | **三靶平均** | **0.1969** | **-1.2166** | **0.6757** | **0.3321** |
| 三靶减搭档双靶 | Nfkb1 | 0.0308 | -6.8234 | 0.0138 | -1.8183 |
|  | Rel | 0.0670 | -6.7066 | 0.4928 | -0.3617 |
|  | Stat1 | -0.0281 | -10.1848 | -0.1636 | -2.3502 |
|  | **三靶平均** | **0.0232** | **-7.9050** | **0.1143** | **-1.5100** |
| 三靶校正 | Nfkb1 | 0.2019 | -10.3308 | 0.7464 | -1.3586 |
|  | Rel | 0.0364 | -11.4662 | 0.0238 | -2.0392 |
|  | Stat1 | 0.0900 | -15.1445 | 0.5331 | -2.8056 |
|  | **三靶平均** | **0.1094** | **-12.3138** | **0.4344** | **-2.0678** |
| 零效应 | Nfkb1 | — | -0.0843 | — | -0.4258 |
|  | Rel | — | -0.0319 | — | -0.0112 |
|  | Stat1 | — | -0.0089 | — | -0.0934 |
|  | **三靶平均** | **—** | **-0.0417** | **—** | **-0.1768** |
| 可见单靶均值 | Nfkb1 | 0.5356 | -0.2505 | 0.9095 | 0.5688 |
|  | Rel | 0.3215 | -1.1954 | 0.6970 | 0.4446 |
|  | Stat1 | 0.4457 | -1.0373 | 0.7358 | 0.5095 |
|  | **三靶平均** | **0.4343** | **-0.8278** | **0.7808** | **0.5076** |

零效应基线的预测在所有基因上恒为零，因此两项 Pearson 均无定义，表中记作「—」。
