# GSE90063 · 第 3 组三靶 · 零测

本组的三个靶点为 **Nfkb1、Spi1、Stat1**，每个靶点轮流作为一次预测目标。点模型表里的靶点名可打开该次训练与验证曲线。粗体行是上面三行未取整分数的等权算术平均，四项指标均越高越好。

[切换到同一组合的少测 10%](GSE90063-panel3-few10.md) · [其他三靶组合](README.md) · [四组汇总](../README.md) · [指标和基线公式（含负分实例）](../formulas.md) · [未取整数据](scores_by_triplet.csv)

## 模型

| 方法 | 本次还原的靶点 | ATE-Pearson ↑ | ATE-R² ↑ | Top20 Pearson ↑ | Top20 R² ↑ |
|---|---|---:|---:|---:|---:|
| PerturbedVAE | [Nfkb1](../../learning-curves/plots/PerturbedVAE/GSE90063/panel3/Nfkb1-zero.png) | 0.0372 | -0.1441 | 0.3051 | -0.4273 |
|  | [Spi1](../../learning-curves/plots/PerturbedVAE/GSE90063/panel3/Spi1-zero.png) | 0.0329 | -0.0471 | -0.1323 | -0.4916 |
|  | [Stat1](../../learning-curves/plots/PerturbedVAE/GSE90063/panel3/Stat1-zero.png) | -0.0872 | -0.0762 | -0.5764 | -0.1871 |
|  | **三靶平均** | **-0.0057** | **-0.0891** | **-0.1345** | **-0.3687** |
| SAMS-VAE | [Nfkb1](../../learning-curves/plots/SAMS-VAE/GSE90063/panel3/Nfkb1-zero.png) | 0.3380 | 0.0174 | 0.3666 | -0.4156 |
|  | [Spi1](../../learning-curves/plots/SAMS-VAE/GSE90063/panel3/Spi1-zero.png) | 0.2921 | 0.0200 | 0.5449 | -0.3957 |
|  | [Stat1](../../learning-curves/plots/SAMS-VAE/GSE90063/panel3/Stat1-zero.png) | 0.2549 | -0.1185 | 0.2299 | -0.0397 |
|  | **三靶平均** | **0.2950** | **-0.0271** | **0.3805** | **-0.2836** |
| CRADLE-VAE | [Nfkb1](../../learning-curves/plots/CRADLE-VAE/GSE90063/panel3/Nfkb1-zero.png) | 0.6658 | 0.2087 | 0.9474 | 0.7917 |
|  | [Spi1](../../learning-curves/plots/CRADLE-VAE/GSE90063/panel3/Spi1-zero.png) | 0.5766 | 0.2621 | 0.8798 | 0.6167 |
|  | [Stat1](../../learning-curves/plots/CRADLE-VAE/GSE90063/panel3/Stat1-zero.png) | 0.3145 | -1.0594 | 0.7259 | 0.4898 |
|  | **三靶平均** | **0.5190** | **-0.1962** | **0.8510** | **0.6327** |
| CellCap | [Nfkb1](../../learning-curves/plots/CellCap/GSE90063/panel3/Nfkb1-zero.png) | 0.1180 | -0.0595 | 0.3640 | -0.3169 |
|  | [Spi1](../../learning-curves/plots/CellCap/GSE90063/panel3/Spi1-zero.png) | 0.1722 | 0.0037 | 0.4972 | -0.3807 |
|  | [Stat1](../../learning-curves/plots/CellCap/GSE90063/panel3/Stat1-zero.png) | 0.0006 | -0.0131 | 0.4410 | -0.0706 |
|  | **三靶平均** | **0.0969** | **-0.0230** | **0.4341** | **-0.2561** |
| scDisInFact | [Nfkb1](../../learning-curves/plots/scDisInFact/GSE90063/panel3/Nfkb1-zero.png) | 0.2829 | -0.6938 | 0.8133 | 0.3904 |
|  | [Spi1](../../learning-curves/plots/scDisInFact/GSE90063/panel3/Spi1-zero.png) | 0.3092 | -1.3653 | 0.8424 | 0.3320 |
|  | [Stat1](../../learning-curves/plots/scDisInFact/GSE90063/panel3/Stat1-zero.png) | 0.0573 | -0.9923 | 0.4015 | 0.1304 |
|  | **三靶平均** | **0.2165** | **-1.0171** | **0.6857** | **0.2843** |
| scLAMBDA | [Nfkb1](../../learning-curves/plots/scLAMBDA/GSE90063/panel3/Nfkb1-zero.png) | 0.7410 | 0.5355 | 0.9191 | 0.6689 |
|  | [Spi1](../../learning-curves/plots/scLAMBDA/GSE90063/panel3/Spi1-zero.png) | 0.6609 | 0.3477 | 0.9286 | 0.8242 |
|  | [Stat1](../../learning-curves/plots/scLAMBDA/GSE90063/panel3/Stat1-zero.png) | 0.6481 | 0.1086 | 0.9543 | 0.8167 |
|  | **三靶平均** | **0.6833** | **0.3306** | **0.9340** | **0.7699** |
| Scouter | [Nfkb1](../../learning-curves/plots/Scouter/GSE90063/panel3/Nfkb1-zero.png) | 0.4376 | -0.9615 | 0.9007 | 0.7806 |
|  | [Spi1](../../learning-curves/plots/Scouter/GSE90063/panel3/Spi1-zero.png) | 0.4587 | -1.3445 | 0.9143 | 0.2121 |
|  | [Stat1](../../learning-curves/plots/Scouter/GSE90063/panel3/Stat1-zero.png) | 0.4046 | -1.3909 | 0.9265 | 0.8552 |
|  | **三靶平均** | **0.4337** | **-1.2323** | **0.9138** | **0.6160** |
| PerturBench LatentAdditive | [Nfkb1](../../learning-curves/plots/LatentAdditive/GSE90063/panel3/Nfkb1-zero.png) | 0.7781 | 0.5864 | 0.9492 | 0.7690 |
|  | [Spi1](../../learning-curves/plots/LatentAdditive/GSE90063/panel3/Spi1-zero.png) | 0.6120 | -0.2049 | 0.9295 | 0.7344 |
|  | [Stat1](../../learning-curves/plots/LatentAdditive/GSE90063/panel3/Stat1-zero.png) | 0.6852 | 0.3767 | 0.9335 | 0.8204 |
|  | **三靶平均** | **0.6918** | **0.2527** | **0.9374** | **0.7746** |
| Set Transformer | [Nfkb1](../../learning-curves/plots/SetTransformer/GSE90063/panel3/Nfkb1-zero.png) | 0.5954 | -1.0322 | 0.8551 | 0.7251 |
|  | [Spi1](../../learning-curves/plots/SetTransformer/GSE90063/panel3/Spi1-zero.png) | 0.4726 | -2.7920 | 0.8345 | 0.4481 |
|  | [Stat1](../../learning-curves/plots/SetTransformer/GSE90063/panel3/Stat1-zero.png) | 0.5209 | -1.4854 | 0.8871 | 0.6363 |
|  | **三靶平均** | **0.5296** | **-1.7698** | **0.8589** | **0.6031** |
| Janossy Pooling | [Nfkb1](../../learning-curves/plots/JanossyPooling/GSE90063/panel3/Nfkb1-zero.png) | 0.6785 | 0.4325 | 0.9255 | 0.5277 |
|  | [Spi1](../../learning-curves/plots/JanossyPooling/GSE90063/panel3/Spi1-zero.png) | 0.4908 | 0.0256 | 0.9176 | 0.5033 |
|  | [Stat1](../../learning-curves/plots/JanossyPooling/GSE90063/panel3/Stat1-zero.png) | 0.5579 | -0.0963 | 0.9222 | 0.7713 |
|  | **三靶平均** | **0.5757** | **0.1206** | **0.9218** | **0.6008** |
| NAM | [Nfkb1](../../learning-curves/plots/NAM/GSE90063/panel3/Nfkb1-zero.png) | 0.2930 | -0.6395 | 0.6698 | 0.3117 |
|  | [Spi1](../../learning-curves/plots/NAM/GSE90063/panel3/Spi1-zero.png) | 0.2059 | -0.2833 | 0.7760 | 0.1769 |
|  | [Stat1](../../learning-curves/plots/NAM/GSE90063/panel3/Stat1-zero.png) | 0.0818 | -1.3155 | 0.4212 | 0.1684 |
|  | **三靶平均** | **0.1936** | **-0.7461** | **0.6224** | **0.2190** |

## 简单基线

| 方法 | 本次还原的靶点 | ATE-Pearson ↑ | ATE-R² ↑ | Top20 Pearson ↑ | Top20 R² ↑ |
|---|---|---:|---:|---:|---:|
| 训练条件平均效应 | Nfkb1 | 0.7352 | 0.2858 | 0.9570 | 0.8420 |
|  | Spi1 | 0.6077 | 0.0111 | 0.9155 | 0.8177 |
|  | Stat1 | 0.5898 | -0.7583 | 0.9127 | 0.2763 |
|  | **三靶平均** | **0.6442** | **-0.1538** | **0.9284** | **0.6453** |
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

零效应基线的预测在所有基因上恒为零，因此两项 Pearson 均无定义，表中记作「—」。
零测没有开放目标单靶训练细胞，因此此页包含五条可计算的基线。
