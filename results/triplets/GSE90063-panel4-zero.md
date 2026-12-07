# GSE90063 · 第 4 组三靶 · 零测

本组的三个靶点为 **Maff、Nfkb1、Stat1**，每个靶点轮流作为一次预测目标。点模型表里的靶点名可打开该次训练与验证曲线。粗体行是上面三行未取整分数的等权算术平均，四项指标均越高越好。

[切换到同一组合的少测 10%](GSE90063-panel4-few10.md) · [其他三靶组合](README.md) · [四组汇总](../README.md) · [指标和基线公式（含负分实例）](../formulas.md) · [未取整数据](scores_by_triplet.csv)

## 模型

| 方法 | 本次还原的靶点 | ATE-Pearson ↑ | ATE-R² ↑ | Top20 Pearson ↑ | Top20 R² ↑ |
|---|---|---:|---:|---:|---:|
| PerturbedVAE | [Maff](../../learning-curves/plots/PerturbedVAE/GSE90063/panel4/Maff-zero.png) | 0.0763 | -0.1269 | 0.0351 | -0.0171 |
|  | [Nfkb1](../../learning-curves/plots/PerturbedVAE/GSE90063/panel4/Nfkb1-zero.png) | -0.0154 | -0.2544 | -0.1910 | -0.5862 |
|  | [Stat1](../../learning-curves/plots/PerturbedVAE/GSE90063/panel4/Stat1-zero.png) | -0.0060 | -0.1086 | -0.1091 | -0.1528 |
|  | **三靶平均** | **0.0183** | **-0.1633** | **-0.0883** | **-0.2520** |
| SAMS-VAE | [Maff](../../learning-curves/plots/SAMS-VAE/GSE90063/panel4/Maff-zero.png) | 0.2451 | 0.0220 | 0.4727 | 0.1210 |
|  | [Nfkb1](../../learning-curves/plots/SAMS-VAE/GSE90063/panel4/Nfkb1-zero.png) | 0.3118 | -0.0373 | 0.6981 | -0.2630 |
|  | [Stat1](../../learning-curves/plots/SAMS-VAE/GSE90063/panel4/Stat1-zero.png) | 0.2250 | -0.1736 | 0.0605 | -0.1533 |
|  | **三靶平均** | **0.2606** | **-0.0629** | **0.4104** | **-0.0984** |
| CRADLE-VAE | [Maff](../../learning-curves/plots/CRADLE-VAE/GSE90063/panel4/Maff-zero.png) | 0.5233 | 0.2721 | 0.7756 | 0.5440 |
|  | [Nfkb1](../../learning-curves/plots/CRADLE-VAE/GSE90063/panel4/Nfkb1-zero.png) | 0.6728 | 0.3006 | 0.9465 | 0.6656 |
|  | [Stat1](../../learning-curves/plots/CRADLE-VAE/GSE90063/panel4/Stat1-zero.png) | 0.4632 | -0.3352 | 0.7556 | 0.5550 |
|  | **三靶平均** | **0.5531** | **0.0792** | **0.8259** | **0.5882** |
| CellCap | [Maff](../../learning-curves/plots/CellCap/GSE90063/panel4/Maff-zero.png) | 0.0364 | -0.0116 | 0.1821 | 0.0019 |
|  | [Nfkb1](../../learning-curves/plots/CellCap/GSE90063/panel4/Nfkb1-zero.png) | 0.0567 | -0.0783 | -0.1067 | -0.3952 |
|  | [Stat1](../../learning-curves/plots/CellCap/GSE90063/panel4/Stat1-zero.png) | 0.1003 | 0.0004 | 0.7625 | -0.0455 |
|  | **三靶平均** | **0.0645** | **-0.0298** | **0.2793** | **-0.1462** |
| scDisInFact | [Maff](../../learning-curves/plots/scDisInFact/GSE90063/panel4/Maff-zero.png) | 0.1148 | -2.4224 | 0.3063 | -0.2159 |
|  | [Nfkb1](../../learning-curves/plots/scDisInFact/GSE90063/panel4/Nfkb1-zero.png) | 0.3036 | -0.5403 | 0.8121 | 0.3294 |
|  | [Stat1](../../learning-curves/plots/scDisInFact/GSE90063/panel4/Stat1-zero.png) | 0.0877 | -2.5835 | 0.3959 | 0.0544 |
|  | **三靶平均** | **0.1687** | **-1.8487** | **0.5048** | **0.0560** |
| scLAMBDA | [Maff](../../learning-curves/plots/scLAMBDA/GSE90063/panel4/Maff-zero.png) | 0.5724 | 0.2173 | 0.7889 | 0.6022 |
|  | [Nfkb1](../../learning-curves/plots/scLAMBDA/GSE90063/panel4/Nfkb1-zero.png) | 0.6965 | 0.4518 | 0.8536 | 0.4763 |
|  | [Stat1](../../learning-curves/plots/scLAMBDA/GSE90063/panel4/Stat1-zero.png) | 0.6568 | 0.1967 | 0.9452 | 0.8154 |
|  | **三靶平均** | **0.6419** | **0.2886** | **0.8625** | **0.6313** |
| Scouter | [Maff](../../learning-curves/plots/Scouter/GSE90063/panel4/Maff-zero.png) | 0.2804 | -2.4645 | 0.5374 | -0.1378 |
|  | [Nfkb1](../../learning-curves/plots/Scouter/GSE90063/panel4/Nfkb1-zero.png) | 0.3439 | -2.4139 | 0.8125 | 0.3575 |
|  | [Stat1](../../learning-curves/plots/Scouter/GSE90063/panel4/Stat1-zero.png) | 0.4263 | -1.4098 | 0.8488 | 0.5349 |
|  | **三靶平均** | **0.3502** | **-2.0961** | **0.7329** | **0.2515** |
| PerturBench LatentAdditive | [Maff](../../learning-curves/plots/LatentAdditive/GSE90063/panel4/Maff-zero.png) | 0.5100 | -0.0349 | 0.7742 | 0.5908 |
|  | [Nfkb1](../../learning-curves/plots/LatentAdditive/GSE90063/panel4/Nfkb1-zero.png) | 0.7857 | 0.5937 | 0.9721 | 0.8228 |
|  | [Stat1](../../learning-curves/plots/LatentAdditive/GSE90063/panel4/Stat1-zero.png) | 0.6930 | 0.4029 | 0.9234 | 0.8041 |
|  | **三靶平均** | **0.6629** | **0.3206** | **0.8899** | **0.7392** |
| Set Transformer | [Maff](../../learning-curves/plots/SetTransformer/GSE90063/panel4/Maff-zero.png) | 0.3089 | -4.4412 | 0.6687 | -0.0560 |
|  | [Nfkb1](../../learning-curves/plots/SetTransformer/GSE90063/panel4/Nfkb1-zero.png) | 0.5856 | -1.8547 | 0.8776 | 0.6639 |
|  | [Stat1](../../learning-curves/plots/SetTransformer/GSE90063/panel4/Stat1-zero.png) | 0.4642 | -2.5465 | 0.7781 | 0.1250 |
|  | **三靶平均** | **0.4529** | **-2.9474** | **0.7748** | **0.2443** |
| Janossy Pooling | [Maff](../../learning-curves/plots/JanossyPooling/GSE90063/panel4/Maff-zero.png) | 0.3817 | -0.3470 | 0.7334 | 0.5064 |
|  | [Nfkb1](../../learning-curves/plots/JanossyPooling/GSE90063/panel4/Nfkb1-zero.png) | 0.6244 | 0.2976 | 0.9350 | 0.5937 |
|  | [Stat1](../../learning-curves/plots/JanossyPooling/GSE90063/panel4/Stat1-zero.png) | 0.5368 | -0.1064 | 0.9052 | 0.6696 |
|  | **三靶平均** | **0.5143** | **-0.0520** | **0.8579** | **0.5899** |
| NAM | [Maff](../../learning-curves/plots/NAM/GSE90063/panel4/Maff-zero.png) | 0.0689 | -1.7294 | 0.2229 | -0.1605 |
|  | [Nfkb1](../../learning-curves/plots/NAM/GSE90063/panel4/Nfkb1-zero.png) | 0.1466 | -0.5019 | 0.7366 | 0.0955 |
|  | [Stat1](../../learning-curves/plots/NAM/GSE90063/panel4/Stat1-zero.png) | 0.0552 | -1.7249 | 0.1057 | -0.2362 |
|  | **三靶平均** | **0.0902** | **-1.3187** | **0.3550** | **-0.1004** |

## 简单基线

| 方法 | 本次还原的靶点 | ATE-Pearson ↑ | ATE-R² ↑ | Top20 Pearson ↑ | Top20 R² ↑ |
|---|---|---:|---:|---:|---:|
| 训练条件平均效应 | Maff | 0.4361 | -0.5541 | 0.7783 | 0.5508 |
|  | Nfkb1 | 0.6840 | 0.1546 | 0.9339 | 0.8263 |
|  | Stat1 | 0.5436 | -0.8853 | 0.8570 | 0.4324 |
|  | **三靶平均** | **0.5546** | **-0.4283** | **0.8564** | **0.6032** |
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

零效应基线的预测在所有基因上恒为零，因此两项 Pearson 均无定义，表中记作「—」。
零测没有开放目标单靶训练细胞，因此此页包含五条可计算的基线。
