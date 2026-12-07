# GSE211862 · 第 1 组三靶 · 少测 10%

本组的三个靶点为 **Ascl1、Myod1、Pou5f1**，每个靶点轮流作为一次预测目标。点模型表里的靶点名可打开该次训练与验证曲线。粗体行是上面三行未取整分数的等权算术平均，四项指标均越高越好。

[切换到同一组合的零测](GSE211862-panel1-zero.md) · [其他三靶组合](README.md) · [四组汇总](../README.md) · [指标和基线公式（含负分实例）](../formulas.md) · [未取整数据](scores_by_triplet.csv)

## 模型

| 方法 | 本次还原的靶点 | ATE-Pearson ↑ | ATE-R² ↑ | Top20 Pearson ↑ | Top20 R² ↑ |
|---|---|---:|---:|---:|---:|
| PerturbedVAE | [Ascl1](../../learning-curves/plots/PerturbedVAE/GSE211862/panel1/Ascl1-few10.png) | 0.2201 | 0.0342 | 0.7856 | 0.0034 |
|  | [Myod1](../../learning-curves/plots/PerturbedVAE/GSE211862/panel1/Myod1-few10.png) | 0.6525 | 0.1177 | 0.9328 | -1.9577 |
|  | [Pou5f1](../../learning-curves/plots/PerturbedVAE/GSE211862/panel1/Pou5f1-few10.png) | 0.0377 | -0.1121 | 0.0037 | -0.4341 |
|  | **三靶平均** | **0.3034** | **0.0133** | **0.5740** | **-0.7961** |
| SAMS-VAE | [Ascl1](../../learning-curves/plots/SAMS-VAE/GSE211862/panel1/Ascl1-few10.png) | 0.8065 | 0.6153 | 0.9434 | 0.7174 |
|  | [Myod1](../../learning-curves/plots/SAMS-VAE/GSE211862/panel1/Myod1-few10.png) | 0.8505 | 0.5539 | 0.8754 | -0.3191 |
|  | [Pou5f1](../../learning-curves/plots/SAMS-VAE/GSE211862/panel1/Pou5f1-few10.png) | 0.0009 | -0.6646 | 0.3168 | -0.4895 |
|  | **三靶平均** | **0.5526** | **0.1682** | **0.7119** | **-0.0304** |
| CRADLE-VAE | [Ascl1](../../learning-curves/plots/CRADLE-VAE/GSE211862/panel1/Ascl1-few10.png) | 0.8333 | 0.6405 | 0.9828 | 0.9598 |
|  | [Myod1](../../learning-curves/plots/CRADLE-VAE/GSE211862/panel1/Myod1-few10.png) | 0.8944 | 0.7802 | 0.9500 | 0.8145 |
|  | [Pou5f1](../../learning-curves/plots/CRADLE-VAE/GSE211862/panel1/Pou5f1-few10.png) | 0.1850 | -5.1836 | 0.7612 | 0.3761 |
|  | **三靶平均** | **0.6376** | **-1.2543** | **0.8980** | **0.7168** |
| CellCap | [Ascl1](../../learning-curves/plots/CellCap/GSE211862/panel1/Ascl1-few10.png) | 0.8956 | 0.7099 | 0.9710 | 0.7739 |
|  | [Myod1](../../learning-curves/plots/CellCap/GSE211862/panel1/Myod1-few10.png) | 0.9343 | 0.7610 | 0.9563 | 0.2950 |
|  | [Pou5f1](../../learning-curves/plots/CellCap/GSE211862/panel1/Pou5f1-few10.png) | -0.1638 | -0.4629 | -0.0256 | -0.9344 |
|  | **三靶平均** | **0.5554** | **0.3360** | **0.6339** | **0.0448** |
| scDisInFact | [Ascl1](../../learning-curves/plots/scDisInFact/GSE211862/panel1/Ascl1-few10.png) | 0.7410 | 0.5186 | 0.9558 | 0.6277 |
|  | [Myod1](../../learning-curves/plots/scDisInFact/GSE211862/panel1/Myod1-few10.png) | 0.8696 | 0.3822 | 0.9160 | -0.8849 |
|  | [Pou5f1](../../learning-curves/plots/scDisInFact/GSE211862/panel1/Pou5f1-few10.png) | 0.3189 | -0.2888 | 0.8512 | 0.0804 |
|  | **三靶平均** | **0.6432** | **0.2040** | **0.9077** | **-0.0589** |
| scLAMBDA | [Ascl1](../../learning-curves/plots/scLAMBDA/GSE211862/panel1/Ascl1-few10.png) | 0.9150 | 0.8221 | 0.9823 | 0.9313 |
|  | [Myod1](../../learning-curves/plots/scLAMBDA/GSE211862/panel1/Myod1-few10.png) | 0.9629 | 0.9115 | 0.9827 | 0.8401 |
|  | [Pou5f1](../../learning-curves/plots/scLAMBDA/GSE211862/panel1/Pou5f1-few10.png) | -0.0670 | -0.7626 | 0.1984 | -0.8435 |
|  | **三靶平均** | **0.6036** | **0.3237** | **0.7211** | **0.3093** |
| Scouter | [Ascl1](../../learning-curves/plots/Scouter/GSE211862/panel1/Ascl1-few10.png) | 0.6988 | -0.9246 | 0.9631 | 0.7897 |
|  | [Myod1](../../learning-curves/plots/Scouter/GSE211862/panel1/Myod1-few10.png) | 0.8201 | -0.2642 | 0.9692 | 0.8885 |
|  | [Pou5f1](../../learning-curves/plots/Scouter/GSE211862/panel1/Pou5f1-few10.png) | 0.0247 | -58.6723 | 0.3152 | -5.7044 |
|  | **三靶平均** | **0.5145** | **-19.9537** | **0.7492** | **-1.3421** |
| PerturBench LatentAdditive | [Ascl1](../../learning-curves/plots/LatentAdditive/GSE211862/panel1/Ascl1-few10.png) | 0.9427 | 0.8842 | 0.9930 | 0.9856 |
|  | [Myod1](../../learning-curves/plots/LatentAdditive/GSE211862/panel1/Myod1-few10.png) | 0.9582 | 0.8921 | 0.9926 | 0.9539 |
|  | [Pou5f1](../../learning-curves/plots/LatentAdditive/GSE211862/panel1/Pou5f1-few10.png) | 0.1184 | -0.3703 | 0.6567 | -0.4630 |
|  | **三靶平均** | **0.6731** | **0.4687** | **0.8808** | **0.4921** |
| Set Transformer | [Ascl1](../../learning-curves/plots/SetTransformer/GSE211862/panel1/Ascl1-few10.png) | 0.8525 | 0.6430 | 0.9872 | 0.9743 |
|  | [Myod1](../../learning-curves/plots/SetTransformer/GSE211862/panel1/Myod1-few10.png) | 0.9401 | 0.8473 | 0.9888 | 0.9503 |
|  | [Pou5f1](../../learning-curves/plots/SetTransformer/GSE211862/panel1/Pou5f1-few10.png) | 0.3519 | -1.7169 | 0.9190 | 0.7323 |
|  | **三靶平均** | **0.7148** | **-0.0756** | **0.9650** | **0.8857** |
| Janossy Pooling | [Ascl1](../../learning-curves/plots/JanossyPooling/GSE211862/panel1/Ascl1-few10.png) | 0.8534 | 0.6447 | 0.9873 | 0.9744 |
|  | [Myod1](../../learning-curves/plots/JanossyPooling/GSE211862/panel1/Myod1-few10.png) | 0.9401 | 0.8474 | 0.9888 | 0.9509 |
|  | [Pou5f1](../../learning-curves/plots/JanossyPooling/GSE211862/panel1/Pou5f1-few10.png) | 0.3453 | -1.7109 | 0.9021 | 0.7382 |
|  | **三靶平均** | **0.7129** | **-0.0729** | **0.9594** | **0.8878** |
| NAM | [Ascl1](../../learning-curves/plots/NAM/GSE211862/panel1/Ascl1-few10.png) | 0.8101 | 0.6483 | 0.9842 | 0.8814 |
|  | [Myod1](../../learning-curves/plots/NAM/GSE211862/panel1/Myod1-few10.png) | 0.9522 | 0.8582 | 0.9856 | 0.7204 |
|  | [Pou5f1](../../learning-curves/plots/NAM/GSE211862/panel1/Pou5f1-few10.png) | 0.1279 | -0.3514 | 0.3528 | -0.3640 |
|  | **三靶平均** | **0.6301** | **0.3850** | **0.7742** | **0.4126** |

## 简单基线

| 方法 | 本次还原的靶点 | ATE-Pearson ↑ | ATE-R² ↑ | Top20 Pearson ↑ | Top20 R² ↑ |
|---|---|---:|---:|---:|---:|
| 训练条件平均效应 | Ascl1 | 0.7652 | 0.5197 | 0.9512 | 0.8703 |
|  | Myod1 | 0.8839 | 0.7168 | 0.8963 | 0.0131 |
|  | Pou5f1 | -0.1031 | -11.0034 | 0.1587 | -6.1426 |
|  | **三靶平均** | **0.5153** | **-3.2556** | **0.6687** | **-1.7531** |
| 双靶减搭档 | Ascl1 | 0.7812 | 0.6035 | 0.9772 | 0.8784 |
|  | Myod1 | 0.9351 | 0.8311 | 0.9700 | 0.6925 |
|  | Pou5f1 | -0.0965 | -0.7346 | -0.5126 | -1.1787 |
|  | **三靶平均** | **0.5400** | **0.2333** | **0.4782** | **0.1307** |
| 三靶减搭档双靶 | Ascl1 | 0.3816 | -0.0864 | 0.8792 | 0.5681 |
|  | Myod1 | 0.7952 | 0.5386 | 0.9312 | -0.1423 |
|  | Pou5f1 | -0.1305 | -1.6790 | -0.3817 | -1.2157 |
|  | **三靶平均** | **0.3487** | **-0.4089** | **0.4762** | **-0.2633** |
| 三靶校正 | Ascl1 | 0.8201 | 0.5629 | 0.9703 | 0.9374 |
|  | Myod1 | 0.9242 | 0.8350 | 0.9686 | 0.9309 |
|  | Pou5f1 | 0.0086 | -2.9019 | -0.3202 | -1.4393 |
|  | **三靶平均** | **0.5843** | **-0.5014** | **0.5396** | **0.1430** |
| 零效应 | Ascl1 | — | -0.0045 | — | -0.0359 |
|  | Myod1 | — | -0.0021 | — | -2.3475 |
|  | Pou5f1 | — | -0.2709 | — | -0.5325 |
|  | **三靶平均** | **—** | **-0.0925** | **—** | **-0.9720** |
| 可见单靶均值 | Ascl1 | 0.8534 | 0.6446 | 0.9873 | 0.9744 |
|  | Myod1 | 0.9400 | 0.8473 | 0.9888 | 0.9510 |
|  | Pou5f1 | 0.3521 | -1.7157 | 0.9193 | 0.7335 |
|  | **三靶平均** | **0.7152** | **-0.0746** | **0.9652** | **0.8863** |

零效应基线的预测在所有基因上恒为零，因此两项 Pearson 均无定义，表中记作「—」。
