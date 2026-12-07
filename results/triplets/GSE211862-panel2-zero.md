# GSE211862 · 第 2 组三靶 · 零测

本组的三个靶点为 **Ascl1、Hnf1a、Pou5f1**，每个靶点轮流作为一次预测目标。点模型表里的靶点名可打开该次训练与验证曲线。粗体行是上面三行未取整分数的等权算术平均，四项指标均越高越好。

[切换到同一组合的少测 10%](GSE211862-panel2-few10.md) · [其他三靶组合](README.md) · [四组汇总](../README.md) · [指标和基线公式（含负分实例）](../formulas.md) · [未取整数据](scores_by_triplet.csv)

## 模型

| 方法 | 本次还原的靶点 | ATE-Pearson ↑ | ATE-R² ↑ | Top20 Pearson ↑ | Top20 R² ↑ |
|---|---|---:|---:|---:|---:|
| PerturbedVAE | [Ascl1](../../learning-curves/plots/PerturbedVAE/GSE211862/panel2/Ascl1-zero.png) | 0.2284 | 0.0421 | 0.7312 | 0.0166 |
|  | [Hnf1a](../../learning-curves/plots/PerturbedVAE/GSE211862/panel2/Hnf1a-zero.png) | -0.1277 | -0.2983 | -0.4042 | -1.2897 |
|  | [Pou5f1](../../learning-curves/plots/PerturbedVAE/GSE211862/panel2/Pou5f1-zero.png) | 0.0493 | -0.1926 | 0.0218 | -0.4954 |
|  | **三靶平均** | **0.0500** | **-0.1496** | **0.1163** | **-0.5895** |
| SAMS-VAE | [Ascl1](../../learning-curves/plots/SAMS-VAE/GSE211862/panel2/Ascl1-zero.png) | 0.8396 | 0.6893 | 0.9677 | 0.8295 |
|  | [Hnf1a](../../learning-curves/plots/SAMS-VAE/GSE211862/panel2/Hnf1a-zero.png) | 0.6867 | 0.2103 | 0.8929 | 0.5302 |
|  | [Pou5f1](../../learning-curves/plots/SAMS-VAE/GSE211862/panel2/Pou5f1-zero.png) | 0.1860 | -0.2430 | 0.7784 | 0.0224 |
|  | **三靶平均** | **0.5708** | **0.2189** | **0.8797** | **0.4607** |
| CRADLE-VAE | [Ascl1](../../learning-curves/plots/CRADLE-VAE/GSE211862/panel2/Ascl1-zero.png) | 0.8707 | 0.7266 | 0.9792 | 0.9371 |
|  | [Hnf1a](../../learning-curves/plots/CRADLE-VAE/GSE211862/panel2/Hnf1a-zero.png) | 0.7262 | 0.4080 | 0.9048 | 0.5809 |
|  | [Pou5f1](../../learning-curves/plots/CRADLE-VAE/GSE211862/panel2/Pou5f1-zero.png) | 0.0564 | -1.1967 | 0.7296 | -0.3035 |
|  | **三靶平均** | **0.5511** | **-0.0207** | **0.8712** | **0.4048** |
| CellCap | [Ascl1](../../learning-curves/plots/CellCap/GSE211862/panel2/Ascl1-zero.png) | 0.8727 | 0.7154 | 0.9639 | 0.8177 |
|  | [Hnf1a](../../learning-curves/plots/CellCap/GSE211862/panel2/Hnf1a-zero.png) | 0.7582 | 0.1957 | 0.9614 | -0.0795 |
|  | [Pou5f1](../../learning-curves/plots/CellCap/GSE211862/panel2/Pou5f1-zero.png) | 0.0514 | -0.2428 | 0.6947 | -0.3901 |
|  | **三靶平均** | **0.5608** | **0.2228** | **0.8733** | **0.1161** |
| scDisInFact | [Ascl1](../../learning-curves/plots/scDisInFact/GSE211862/panel2/Ascl1-zero.png) | 0.8278 | 0.5311 | 0.9698 | 0.6166 |
|  | [Hnf1a](../../learning-curves/plots/scDisInFact/GSE211862/panel2/Hnf1a-zero.png) | 0.6282 | 0.1440 | 0.7520 | -0.0559 |
|  | [Pou5f1](../../learning-curves/plots/scDisInFact/GSE211862/panel2/Pou5f1-zero.png) | 0.0852 | -0.2833 | 0.8057 | -0.4367 |
|  | **三靶平均** | **0.5137** | **0.1306** | **0.8425** | **0.0414** |
| scLAMBDA | [Ascl1](../../learning-curves/plots/scLAMBDA/GSE211862/panel2/Ascl1-zero.png) | 0.9222 | 0.8384 | 0.9888 | 0.9571 |
|  | [Hnf1a](../../learning-curves/plots/scLAMBDA/GSE211862/panel2/Hnf1a-zero.png) | 0.8335 | 0.5760 | 0.9346 | 0.6285 |
|  | [Pou5f1](../../learning-curves/plots/scLAMBDA/GSE211862/panel2/Pou5f1-zero.png) | 0.0718 | -0.3340 | 0.6462 | -0.2287 |
|  | **三靶平均** | **0.6092** | **0.3601** | **0.8565** | **0.4523** |
| Scouter | [Ascl1](../../learning-curves/plots/Scouter/GSE211862/panel2/Ascl1-zero.png) | 0.8065 | 0.1761 | 0.9843 | 0.8966 |
|  | [Hnf1a](../../learning-curves/plots/Scouter/GSE211862/panel2/Hnf1a-zero.png) | 0.3595 | -5.7774 | 0.8630 | 0.3006 |
|  | [Pou5f1](../../learning-curves/plots/Scouter/GSE211862/panel2/Pou5f1-zero.png) | 0.2139 | -4.2724 | 0.8560 | 0.6213 |
|  | **三靶平均** | **0.4600** | **-3.2912** | **0.9011** | **0.6062** |
| PerturBench LatentAdditive | [Ascl1](../../learning-curves/plots/LatentAdditive/GSE211862/panel2/Ascl1-zero.png) | 0.9247 | 0.8497 | 0.9914 | 0.9762 |
|  | [Hnf1a](../../learning-curves/plots/LatentAdditive/GSE211862/panel2/Hnf1a-zero.png) | 0.7900 | 0.3863 | 0.8935 | 0.3245 |
|  | [Pou5f1](../../learning-curves/plots/LatentAdditive/GSE211862/panel2/Pou5f1-zero.png) | 0.1816 | -0.2817 | 0.8080 | -0.2588 |
|  | **三靶平均** | **0.6321** | **0.3181** | **0.8976** | **0.3473** |
| Set Transformer | [Ascl1](../../learning-curves/plots/SetTransformer/GSE211862/panel2/Ascl1-zero.png) | 0.7990 | 0.0672 | 0.9855 | 0.8465 |
|  | [Hnf1a](../../learning-curves/plots/SetTransformer/GSE211862/panel2/Hnf1a-zero.png) | 0.7628 | -0.0394 | 0.9182 | -0.0406 |
|  | [Pou5f1](../../learning-curves/plots/SetTransformer/GSE211862/panel2/Pou5f1-zero.png) | 0.1650 | -2.3568 | 0.8591 | 0.3136 |
|  | **三靶平均** | **0.5756** | **-0.7763** | **0.9209** | **0.3732** |
| Janossy Pooling | [Ascl1](../../learning-curves/plots/JanossyPooling/GSE211862/panel2/Ascl1-zero.png) | 0.9127 | 0.8102 | 0.9899 | 0.9792 |
|  | [Hnf1a](../../learning-curves/plots/JanossyPooling/GSE211862/panel2/Hnf1a-zero.png) | 0.7635 | 0.5387 | 0.9171 | 0.7998 |
|  | [Pou5f1](../../learning-curves/plots/JanossyPooling/GSE211862/panel2/Pou5f1-zero.png) | 0.2267 | -1.0228 | 0.8638 | 0.5530 |
|  | **三靶平均** | **0.6343** | **0.1087** | **0.9236** | **0.7773** |
| NAM | [Ascl1](../../learning-curves/plots/NAM/GSE211862/panel2/Ascl1-zero.png) | 0.8968 | 0.7896 | 0.9801 | 0.9592 |
|  | [Hnf1a](../../learning-curves/plots/NAM/GSE211862/panel2/Hnf1a-zero.png) | 0.7066 | 0.4464 | 0.9040 | 0.6353 |
|  | [Pou5f1](../../learning-curves/plots/NAM/GSE211862/panel2/Pou5f1-zero.png) | 0.1663 | -0.2157 | 0.8079 | -0.1576 |
|  | **三靶平均** | **0.5899** | **0.3401** | **0.8973** | **0.4790** |

## 简单基线

| 方法 | 本次还原的靶点 | ATE-Pearson ↑ | ATE-R² ↑ | Top20 Pearson ↑ | Top20 R² ↑ |
|---|---|---:|---:|---:|---:|
| 训练条件平均效应 | Ascl1 | 0.7492 | 0.4641 | 0.9798 | 0.6568 |
|  | Hnf1a | 0.1826 | -0.7175 | 0.4660 | -0.9294 |
|  | Pou5f1 | -0.0018 | -3.6562 | 0.4796 | -1.2412 |
|  | **三靶平均** | **0.3100** | **-1.3032** | **0.6418** | **-0.5046** |
| 双靶减搭档 | Ascl1 | 0.8809 | 0.7487 | 0.9809 | 0.9608 |
|  | Hnf1a | 0.6838 | 0.3624 | 0.8157 | 0.6174 |
|  | Pou5f1 | 0.0164 | -0.6108 | 0.1443 | -0.5131 |
|  | **三靶平均** | **0.5270** | **0.1668** | **0.6470** | **0.3550** |
| 三靶减搭档双靶 | Ascl1 | 0.8417 | 0.6866 | 0.9533 | 0.9084 |
|  | Hnf1a | 0.5318 | 0.0824 | 0.7909 | 0.2455 |
|  | Pou5f1 | 0.0893 | -0.8601 | 0.3835 | -0.5424 |
|  | **三靶平均** | **0.4876** | **-0.0303** | **0.7092** | **0.2038** |
| 三靶校正 | Ascl1 | 0.7902 | 0.4701 | 0.9730 | 0.9456 |
|  | Hnf1a | 0.5292 | -0.4331 | 0.6345 | 0.1340 |
|  | Pou5f1 | -0.0403 | -3.6265 | -0.0825 | -0.9798 |
|  | **三靶平均** | **0.4264** | **-1.1965** | **0.5083** | **0.0333** |
| 零效应 | Ascl1 | — | -0.0001 | — | -0.0371 |
|  | Hnf1a | — | -0.2595 | — | -1.1754 |
|  | Pou5f1 | — | -0.2789 | — | -0.5458 |
|  | **三靶平均** | **—** | **-0.1795** | **—** | **-0.5861** |

零效应基线的预测在所有基因上恒为零，因此两项 Pearson 均无定义，表中记作「—」。
零测没有开放目标单靶训练细胞，因此此页包含五条可计算的基线。
