# GSE211862 · 第 1 组三靶 · 零测

本组的三个靶点为 **Ascl1、Myod1、Pou5f1**，每个靶点轮流作为一次预测目标。点模型表里的靶点名可打开该次训练与验证曲线。粗体行是上面三行未取整分数的等权算术平均，四项指标均越高越好。

[切换到同一组合的少测 10%](GSE211862-panel1-few10.md) · [其他三靶组合](README.md) · [四组汇总](../README.md) · [指标和基线公式（含负分实例）](../formulas.md) · [未取整数据](scores_by_triplet.csv)

## 模型

| 方法 | 本次还原的靶点 | ATE-Pearson ↑ | ATE-R² ↑ | Top20 Pearson ↑ | Top20 R² ↑ |
|---|---|---:|---:|---:|---:|
| PerturbedVAE | [Ascl1](../../learning-curves/plots/PerturbedVAE/GSE211862/panel1/Ascl1-zero.png) | -0.0065 | -0.0171 | -0.1617 | -0.0466 |
|  | [Myod1](../../learning-curves/plots/PerturbedVAE/GSE211862/panel1/Myod1-zero.png) | 0.5885 | 0.0767 | 0.8614 | -2.0421 |
|  | [Pou5f1](../../learning-curves/plots/PerturbedVAE/GSE211862/panel1/Pou5f1-zero.png) | 0.0824 | -0.1372 | 0.0882 | -0.4507 |
|  | **三靶平均** | **0.2215** | **-0.0259** | **0.2626** | **-0.8465** |
| SAMS-VAE | [Ascl1](../../learning-curves/plots/SAMS-VAE/GSE211862/panel1/Ascl1-zero.png) | 0.8017 | 0.5784 | 0.9328 | 0.6371 |
|  | [Myod1](../../learning-curves/plots/SAMS-VAE/GSE211862/panel1/Myod1-zero.png) | 0.8380 | 0.5565 | 0.8358 | -0.2947 |
|  | [Pou5f1](../../learning-curves/plots/SAMS-VAE/GSE211862/panel1/Pou5f1-zero.png) | -0.0504 | -0.7010 | 0.1805 | -0.6163 |
|  | **三靶平均** | **0.5298** | **0.1447** | **0.6497** | **-0.0913** |
| CRADLE-VAE | [Ascl1](../../learning-curves/plots/CRADLE-VAE/GSE211862/panel1/Ascl1-zero.png) | 0.8297 | 0.6302 | 0.9455 | 0.8725 |
|  | [Myod1](../../learning-curves/plots/CRADLE-VAE/GSE211862/panel1/Myod1-zero.png) | 0.9085 | 0.8022 | 0.9284 | 0.6911 |
|  | [Pou5f1](../../learning-curves/plots/CRADLE-VAE/GSE211862/panel1/Pou5f1-zero.png) | -0.1275 | -6.8939 | 0.1123 | -4.2492 |
|  | **三靶平均** | **0.5369** | **-1.8205** | **0.6621** | **-0.8952** |
| CellCap | [Ascl1](../../learning-curves/plots/CellCap/GSE211862/panel1/Ascl1-zero.png) | 0.8750 | 0.6874 | 0.9609 | 0.7535 |
|  | [Myod1](../../learning-curves/plots/CellCap/GSE211862/panel1/Myod1-zero.png) | 0.9156 | 0.6301 | 0.9486 | -0.3103 |
|  | [Pou5f1](../../learning-curves/plots/CellCap/GSE211862/panel1/Pou5f1-zero.png) | -0.1682 | -0.6118 | 0.0067 | -1.0191 |
|  | **三靶平均** | **0.5408** | **0.2352** | **0.6387** | **-0.1920** |
| scDisInFact | [Ascl1](../../learning-curves/plots/scDisInFact/GSE211862/panel1/Ascl1-zero.png) | 0.8644 | 0.5499 | 0.9726 | 0.5943 |
|  | [Myod1](../../learning-curves/plots/scDisInFact/GSE211862/panel1/Myod1-zero.png) | 0.8469 | 0.3227 | 0.8256 | -1.1044 |
|  | [Pou5f1](../../learning-curves/plots/scDisInFact/GSE211862/panel1/Pou5f1-zero.png) | -0.1367 | -0.3567 | 0.1835 | -0.6917 |
|  | **三靶平均** | **0.5249** | **0.1719** | **0.6606** | **-0.4006** |
| scLAMBDA | [Ascl1](../../learning-curves/plots/scLAMBDA/GSE211862/panel1/Ascl1-zero.png) | 0.8849 | 0.7776 | 0.9696 | 0.9125 |
|  | [Myod1](../../learning-curves/plots/scLAMBDA/GSE211862/panel1/Myod1-zero.png) | 0.9536 | 0.8474 | 0.9665 | 0.5152 |
|  | [Pou5f1](../../learning-curves/plots/scLAMBDA/GSE211862/panel1/Pou5f1-zero.png) | -0.1413 | -4.5417 | 0.0569 | -3.0581 |
|  | **三靶平均** | **0.5657** | **-0.9722** | **0.6644** | **-0.5435** |
| Scouter | [Ascl1](../../learning-curves/plots/Scouter/GSE211862/panel1/Ascl1-zero.png) | 0.8704 | 0.7380 | 0.9848 | 0.8867 |
|  | [Myod1](../../learning-curves/plots/Scouter/GSE211862/panel1/Myod1-zero.png) | 0.9266 | 0.7890 | 0.9631 | 0.7356 |
|  | [Pou5f1](../../learning-curves/plots/Scouter/GSE211862/panel1/Pou5f1-zero.png) | -0.1046 | -52.0883 | 0.0787 | -6.0426 |
|  | **三靶平均** | **0.5641** | **-16.8538** | **0.6755** | **-1.4734** |
| PerturBench LatentAdditive | [Ascl1](../../learning-curves/plots/LatentAdditive/GSE211862/panel1/Ascl1-zero.png) | 0.9038 | 0.8127 | 0.9727 | 0.9418 |
|  | [Myod1](../../learning-curves/plots/LatentAdditive/GSE211862/panel1/Myod1-zero.png) | 0.9399 | 0.8670 | 0.9381 | 0.6796 |
|  | [Pou5f1](../../learning-curves/plots/LatentAdditive/GSE211862/panel1/Pou5f1-zero.png) | -0.1285 | -0.9957 | 0.0167 | -1.0385 |
|  | **三靶平均** | **0.5718** | **0.2280** | **0.6425** | **0.1943** |
| Set Transformer | [Ascl1](../../learning-curves/plots/SetTransformer/GSE211862/panel1/Ascl1-zero.png) | 0.8870 | 0.5377 | 0.9894 | 0.8658 |
|  | [Myod1](../../learning-curves/plots/SetTransformer/GSE211862/panel1/Myod1-zero.png) | 0.9411 | 0.7401 | 0.9617 | 0.5803 |
|  | [Pou5f1](../../learning-curves/plots/SetTransformer/GSE211862/panel1/Pou5f1-zero.png) | -0.1369 | -10.7929 | -0.0096 | -6.4388 |
|  | **三靶平均** | **0.5637** | **-3.1717** | **0.6472** | **-1.6643** |
| Janossy Pooling | [Ascl1](../../learning-curves/plots/JanossyPooling/GSE211862/panel1/Ascl1-zero.png) | 0.9162 | 0.8308 | 0.9907 | 0.9780 |
|  | [Myod1](../../learning-curves/plots/JanossyPooling/GSE211862/panel1/Myod1-zero.png) | 0.9473 | 0.8951 | 0.9685 | 0.9088 |
|  | [Pou5f1](../../learning-curves/plots/JanossyPooling/GSE211862/panel1/Pou5f1-zero.png) | -0.1264 | -7.7865 | 0.0142 | -4.5363 |
|  | **三靶平均** | **0.5790** | **-2.0202** | **0.6578** | **-0.8832** |
| NAM | [Ascl1](../../learning-curves/plots/NAM/GSE211862/panel1/Ascl1-zero.png) | 0.7240 | 0.5173 | 0.9738 | 0.8198 |
|  | [Myod1](../../learning-curves/plots/NAM/GSE211862/panel1/Myod1-zero.png) | 0.9295 | 0.7839 | 0.9674 | 0.5250 |
|  | [Pou5f1](../../learning-curves/plots/NAM/GSE211862/panel1/Pou5f1-zero.png) | -0.1865 | -0.9286 | -0.3777 | -1.2980 |
|  | **三靶平均** | **0.4890** | **0.1242** | **0.5211** | **0.0156** |

## 简单基线

| 方法 | 本次还原的靶点 | ATE-Pearson ↑ | ATE-R² ↑ | Top20 Pearson ↑ | Top20 R² ↑ |
|---|---|---:|---:|---:|---:|
| 训练条件平均效应 | Ascl1 | 0.7088 | 0.3811 | 0.9296 | 0.8247 |
|  | Myod1 | 0.8210 | 0.6129 | 0.8054 | -0.3970 |
|  | Pou5f1 | -0.1294 | -14.7669 | 0.0976 | -8.3937 |
|  | **三靶平均** | **0.4668** | **-4.5910** | **0.6109** | **-2.6553** |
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

零效应基线的预测在所有基因上恒为零，因此两项 Pearson 均无定义，表中记作「—」。
零测没有开放目标单靶训练细胞，因此此页包含五条可计算的基线。
