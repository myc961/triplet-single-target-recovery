# GSE90063 · 第 4 组三靶 · 少测 10%

本组的三个靶点为 **Maff、Nfkb1、Stat1**，每个靶点轮流作为一次预测目标。点模型表里的靶点名可打开该次训练与验证曲线。粗体行是上面三行未取整分数的等权算术平均，四项指标均越高越好。

[切换到同一组合的零测](GSE90063-panel4-zero.md) · [其他三靶组合](README.md) · [四组汇总](../README.md) · [指标和基线公式（含负分实例）](../formulas.md) · [未取整数据](scores_by_triplet.csv)

## 模型

| 方法 | 本次还原的靶点 | ATE-Pearson ↑ | ATE-R² ↑ | Top20 Pearson ↑ | Top20 R² ↑ |
|---|---|---:|---:|---:|---:|
| PerturbedVAE | [Maff](../../learning-curves/plots/PerturbedVAE/GSE90063/panel4/Maff-few10.png) | 0.0295 | -0.0398 | -0.1327 | -0.0345 |
|  | [Nfkb1](../../learning-curves/plots/PerturbedVAE/GSE90063/panel4/Nfkb1-few10.png) | -0.0256 | -0.2398 | -0.1813 | -0.6055 |
|  | [Stat1](../../learning-curves/plots/PerturbedVAE/GSE90063/panel4/Stat1-few10.png) | -0.0005 | -0.0442 | 0.0950 | -0.0895 |
|  | **三靶平均** | **0.0011** | **-0.1079** | **-0.0730** | **-0.2432** |
| SAMS-VAE | [Maff](../../learning-curves/plots/SAMS-VAE/GSE90063/panel4/Maff-few10.png) | 0.3120 | 0.0862 | 0.7276 | 0.2431 |
|  | [Nfkb1](../../learning-curves/plots/SAMS-VAE/GSE90063/panel4/Nfkb1-few10.png) | 0.3989 | 0.0294 | 0.8027 | -0.1124 |
|  | [Stat1](../../learning-curves/plots/SAMS-VAE/GSE90063/panel4/Stat1-few10.png) | 0.2847 | -0.0320 | 0.1697 | -0.0840 |
|  | **三靶平均** | **0.3319** | **0.0279** | **0.5667** | **0.0156** |
| CRADLE-VAE | [Maff](../../learning-curves/plots/CRADLE-VAE/GSE90063/panel4/Maff-few10.png) | 0.5150 | 0.2398 | 0.7922 | 0.5718 |
|  | [Nfkb1](../../learning-curves/plots/CRADLE-VAE/GSE90063/panel4/Nfkb1-few10.png) | 0.6690 | 0.2905 | 0.9396 | 0.7280 |
|  | [Stat1](../../learning-curves/plots/CRADLE-VAE/GSE90063/panel4/Stat1-few10.png) | 0.5601 | 0.1849 | 0.8023 | 0.6233 |
|  | **三靶平均** | **0.5814** | **0.2384** | **0.8447** | **0.6410** |
| CellCap | [Maff](../../learning-curves/plots/CellCap/GSE90063/panel4/Maff-few10.png) | 0.0558 | -0.0044 | 0.5682 | 0.0307 |
|  | [Nfkb1](../../learning-curves/plots/CellCap/GSE90063/panel4/Nfkb1-few10.png) | 0.0999 | -0.0663 | 0.0571 | -0.3695 |
|  | [Stat1](../../learning-curves/plots/CellCap/GSE90063/panel4/Stat1-few10.png) | -0.0010 | -0.0104 | 0.0502 | -0.0915 |
|  | **三靶平均** | **0.0516** | **-0.0270** | **0.2252** | **-0.1434** |
| scDisInFact | [Maff](../../learning-curves/plots/scDisInFact/GSE90063/panel4/Maff-few10.png) | 0.0625 | -1.1336 | -0.0563 | -0.3132 |
|  | [Nfkb1](../../learning-curves/plots/scDisInFact/GSE90063/panel4/Nfkb1-few10.png) | 0.4734 | 0.0300 | 0.9075 | 0.4850 |
|  | [Stat1](../../learning-curves/plots/scDisInFact/GSE90063/panel4/Stat1-few10.png) | 0.2278 | -0.4048 | 0.8957 | 0.5523 |
|  | **三靶平均** | **0.2546** | **-0.5028** | **0.5823** | **0.2414** |
| scLAMBDA | [Maff](../../learning-curves/plots/scLAMBDA/GSE90063/panel4/Maff-few10.png) | 0.5804 | 0.1799 | 0.7960 | 0.5877 |
|  | [Nfkb1](../../learning-curves/plots/scLAMBDA/GSE90063/panel4/Nfkb1-few10.png) | 0.7604 | 0.5537 | 0.9501 | 0.7309 |
|  | [Stat1](../../learning-curves/plots/scLAMBDA/GSE90063/panel4/Stat1-few10.png) | 0.6696 | 0.2894 | 0.9407 | 0.7674 |
|  | **三靶平均** | **0.6701** | **0.3410** | **0.8956** | **0.6953** |
| Scouter | [Maff](../../learning-curves/plots/Scouter/GSE90063/panel4/Maff-few10.png) | 0.2922 | -1.3250 | 0.4423 | 0.0667 |
|  | [Nfkb1](../../learning-curves/plots/Scouter/GSE90063/panel4/Nfkb1-few10.png) | 0.5544 | -0.1030 | 0.9538 | 0.6712 |
|  | [Stat1](../../learning-curves/plots/Scouter/GSE90063/panel4/Stat1-few10.png) | 0.4484 | -1.4225 | 0.7017 | 0.3870 |
|  | **三靶平均** | **0.4316** | **-0.9501** | **0.6993** | **0.3749** |
| PerturBench LatentAdditive | [Maff](../../learning-curves/plots/LatentAdditive/GSE90063/panel4/Maff-few10.png) | 0.5556 | 0.2355 | 0.8273 | 0.6467 |
|  | [Nfkb1](../../learning-curves/plots/LatentAdditive/GSE90063/panel4/Nfkb1-few10.png) | 0.7954 | 0.6173 | 0.9733 | 0.8108 |
|  | [Stat1](../../learning-curves/plots/LatentAdditive/GSE90063/panel4/Stat1-few10.png) | 0.7077 | 0.4651 | 0.9333 | 0.8393 |
|  | **三靶平均** | **0.6862** | **0.4393** | **0.9113** | **0.7656** |
| Set Transformer | [Maff](../../learning-curves/plots/SetTransformer/GSE90063/panel4/Maff-few10.png) | 0.3467 | -1.1276 | 0.6832 | 0.4495 |
|  | [Nfkb1](../../learning-curves/plots/SetTransformer/GSE90063/panel4/Nfkb1-few10.png) | 0.6402 | 0.2455 | 0.9163 | 0.7092 |
|  | [Stat1](../../learning-curves/plots/SetTransformer/GSE90063/panel4/Stat1-few10.png) | 0.5713 | -0.2320 | 0.8211 | 0.6275 |
|  | **三靶平均** | **0.5194** | **-0.3713** | **0.8068** | **0.5954** |
| Janossy Pooling | [Maff](../../learning-curves/plots/JanossyPooling/GSE90063/panel4/Maff-few10.png) | 0.4085 | -0.2708 | 0.7306 | 0.4940 |
|  | [Nfkb1](../../learning-curves/plots/JanossyPooling/GSE90063/panel4/Nfkb1-few10.png) | 0.6774 | 0.4078 | 0.9189 | 0.5961 |
|  | [Stat1](../../learning-curves/plots/JanossyPooling/GSE90063/panel4/Stat1-few10.png) | 0.5768 | -0.0197 | 0.9069 | 0.7244 |
|  | **三靶平均** | **0.5542** | **0.0391** | **0.8521** | **0.6049** |
| NAM | [Maff](../../learning-curves/plots/NAM/GSE90063/panel4/Maff-few10.png) | 0.0862 | -1.3126 | 0.2197 | -0.0830 |
|  | [Nfkb1](../../learning-curves/plots/NAM/GSE90063/panel4/Nfkb1-few10.png) | 0.2207 | -0.6644 | 0.7286 | 0.1118 |
|  | [Stat1](../../learning-curves/plots/NAM/GSE90063/panel4/Stat1-few10.png) | 0.1144 | -1.3139 | 0.1964 | -0.1568 |
|  | **三靶平均** | **0.1405** | **-1.0970** | **0.3816** | **-0.0427** |

## 简单基线

| 方法 | 本次还原的靶点 | ATE-Pearson ↑ | ATE-R² ↑ | Top20 Pearson ↑ | Top20 R² ↑ |
|---|---|---:|---:|---:|---:|
| 训练条件平均效应 | Maff | 0.4536 | -0.3958 | 0.7716 | 0.5619 |
|  | Nfkb1 | 0.7150 | 0.3077 | 0.9484 | 0.8636 |
|  | Stat1 | 0.5741 | -0.5771 | 0.8614 | 0.5222 |
|  | **三靶平均** | **0.5809** | **-0.2217** | **0.8604** | **0.6492** |
| 双靶减搭档 | Maff | 0.0317 | -1.7548 | 0.0956 | -0.2370 |
|  | Nfkb1 | 0.2422 | -0.7205 | 0.7699 | 0.4478 |
|  | Stat1 | 0.0366 | -1.7836 | 0.4341 | 0.1654 |
|  | **三靶平均** | **0.1035** | **-1.4196** | **0.4332** | **0.1254** |
| 三靶减搭档双靶 | Maff | -0.0151 | -9.9012 | 0.0644 | -2.2555 |
|  | Nfkb1 | -0.0323 | -13.6971 | -0.3525 | -3.4111 |
|  | Stat1 | -0.0457 | -17.7340 | -0.2364 | -7.9823 |
|  | **三靶平均** | **-0.0310** | **-13.7774** | **-0.1748** | **-4.5496** |
| 三靶校正 | Maff | 0.0316 | -15.8838 | -0.0071 | -3.6384 |
|  | Nfkb1 | 0.1494 | -16.7725 | 0.7352 | -1.0094 |
|  | Stat1 | 0.0568 | -24.6535 | 0.3512 | -7.4639 |
|  | **三靶平均** | **0.0792** | **-19.1032** | **0.3598** | **-4.0373** |
| 零效应 | Maff | — | -0.0062 | — | -0.0092 |
|  | Nfkb1 | — | -0.0840 | — | -0.4258 |
|  | Stat1 | — | -0.0101 | — | -0.0934 |
|  | **三靶平均** | **—** | **-0.0334** | **—** | **-0.1761** |
| 可见单靶均值 | Maff | 0.2175 | -2.5170 | 0.4304 | -0.0423 |
|  | Nfkb1 | 0.5363 | -0.2497 | 0.9095 | 0.5688 |
|  | Stat1 | 0.4431 | -1.0444 | 0.7358 | 0.5095 |
|  | **三靶平均** | **0.3990** | **-1.2704** | **0.6919** | **0.3453** |

零效应基线的预测在所有基因上恒为零，因此两项 Pearson 均无定义，表中记作「—」。
