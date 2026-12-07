# GSE211862 · 第 2 组三靶 · 少测 10%

本组的三个靶点为 **Ascl1、Hnf1a、Pou5f1**，每个靶点轮流作为一次预测目标。点模型表里的靶点名可打开该次训练与验证曲线。粗体行是上面三行未取整分数的等权算术平均，四项指标均越高越好。

[切换到同一组合的零测](GSE211862-panel2-zero.md) · [其他三靶组合](README.md) · [四组汇总](../README.md) · [指标和基线公式（含负分实例）](../formulas.md) · [未取整数据](scores_by_triplet.csv)

## 模型

| 方法 | 本次还原的靶点 | ATE-Pearson ↑ | ATE-R² ↑ | Top20 Pearson ↑ | Top20 R² ↑ |
|---|---|---:|---:|---:|---:|
| PerturbedVAE | [Ascl1](../../learning-curves/plots/PerturbedVAE/GSE211862/panel2/Ascl1-few10.png) | 0.2079 | 0.0356 | 0.7477 | 0.0116 |
|  | [Hnf1a](../../learning-curves/plots/PerturbedVAE/GSE211862/panel2/Hnf1a-few10.png) | -0.0222 | -0.1922 | -0.2987 | -1.2261 |
|  | [Pou5f1](../../learning-curves/plots/PerturbedVAE/GSE211862/panel2/Pou5f1-few10.png) | -0.0296 | -0.2255 | 0.4290 | -0.4816 |
|  | **三靶平均** | **0.0520** | **-0.1274** | **0.2927** | **-0.5654** |
| SAMS-VAE | [Ascl1](../../learning-curves/plots/SAMS-VAE/GSE211862/panel2/Ascl1-few10.png) | 0.8593 | 0.7308 | 0.9719 | 0.8654 |
|  | [Hnf1a](../../learning-curves/plots/SAMS-VAE/GSE211862/panel2/Hnf1a-few10.png) | 0.6942 | 0.1866 | 0.8956 | 0.5370 |
|  | [Pou5f1](../../learning-curves/plots/SAMS-VAE/GSE211862/panel2/Pou5f1-few10.png) | 0.2119 | -0.2599 | 0.7872 | 0.0485 |
|  | **三靶平均** | **0.5885** | **0.2192** | **0.8849** | **0.4837** |
| CRADLE-VAE | [Ascl1](../../learning-curves/plots/CRADLE-VAE/GSE211862/panel2/Ascl1-few10.png) | 0.8558 | 0.7000 | 0.9810 | 0.9533 |
|  | [Hnf1a](../../learning-curves/plots/CRADLE-VAE/GSE211862/panel2/Hnf1a-few10.png) | 0.6457 | -0.1300 | 0.9290 | 0.7647 |
|  | [Pou5f1](../../learning-curves/plots/CRADLE-VAE/GSE211862/panel2/Pou5f1-few10.png) | 0.2780 | -1.4997 | 0.8743 | 0.4944 |
|  | **三靶平均** | **0.5931** | **-0.3099** | **0.9281** | **0.7375** |
| CellCap | [Ascl1](../../learning-curves/plots/CellCap/GSE211862/panel2/Ascl1-few10.png) | 0.8880 | 0.7760 | 0.9671 | 0.8920 |
|  | [Hnf1a](../../learning-curves/plots/CellCap/GSE211862/panel2/Hnf1a-few10.png) | 0.8195 | 0.4259 | 0.9316 | 0.5723 |
|  | [Pou5f1](../../learning-curves/plots/CellCap/GSE211862/panel2/Pou5f1-few10.png) | 0.0836 | -0.2544 | 0.7696 | -0.4089 |
|  | **三靶平均** | **0.5970** | **0.3158** | **0.8895** | **0.3518** |
| scDisInFact | [Ascl1](../../learning-curves/plots/scDisInFact/GSE211862/panel2/Ascl1-few10.png) | 0.7908 | 0.5239 | 0.9669 | 0.6250 |
|  | [Hnf1a](../../learning-curves/plots/scDisInFact/GSE211862/panel2/Hnf1a-few10.png) | 0.6427 | 0.1900 | 0.8618 | 0.0850 |
|  | [Pou5f1](../../learning-curves/plots/scDisInFact/GSE211862/panel2/Pou5f1-few10.png) | 0.2488 | -0.3102 | 0.7748 | -0.1302 |
|  | **三靶平均** | **0.5608** | **0.1346** | **0.8678** | **0.1933** |
| scLAMBDA | [Ascl1](../../learning-curves/plots/scLAMBDA/GSE211862/panel2/Ascl1-few10.png) | 0.9272 | 0.8591 | 0.9891 | 0.9781 |
|  | [Hnf1a](../../learning-curves/plots/scLAMBDA/GSE211862/panel2/Hnf1a-few10.png) | 0.8429 | 0.5387 | 0.9245 | 0.5929 |
|  | [Pou5f1](../../learning-curves/plots/scLAMBDA/GSE211862/panel2/Pou5f1-few10.png) | 0.2281 | -0.0766 | 0.8544 | -0.0408 |
|  | **三靶平均** | **0.6661** | **0.4404** | **0.9226** | **0.5101** |
| Scouter | [Ascl1](../../learning-curves/plots/Scouter/GSE211862/panel2/Ascl1-few10.png) | 0.7679 | -0.0631 | 0.9784 | 0.8638 |
|  | [Hnf1a](../../learning-curves/plots/Scouter/GSE211862/panel2/Hnf1a-few10.png) | 0.5193 | -1.9141 | 0.9365 | 0.6438 |
|  | [Pou5f1](../../learning-curves/plots/Scouter/GSE211862/panel2/Pou5f1-few10.png) | 0.1816 | -21.6454 | 0.8508 | -1.0294 |
|  | **三靶平均** | **0.4896** | **-7.8742** | **0.9219** | **0.1594** |
| PerturBench LatentAdditive | [Ascl1](../../learning-curves/plots/LatentAdditive/GSE211862/panel2/Ascl1-few10.png) | 0.9396 | 0.8775 | 0.9955 | 0.9901 |
|  | [Hnf1a](../../learning-curves/plots/LatentAdditive/GSE211862/panel2/Hnf1a-few10.png) | 0.8512 | 0.6588 | 0.9435 | 0.8529 |
|  | [Pou5f1](../../learning-curves/plots/LatentAdditive/GSE211862/panel2/Pou5f1-few10.png) | 0.3485 | -0.1397 | 0.8792 | -0.1098 |
|  | **三靶平均** | **0.7131** | **0.4655** | **0.9394** | **0.5778** |
| Set Transformer | [Ascl1](../../learning-curves/plots/SetTransformer/GSE211862/panel2/Ascl1-few10.png) | 0.8507 | 0.6399 | 0.9872 | 0.9742 |
|  | [Hnf1a](../../learning-curves/plots/SetTransformer/GSE211862/panel2/Hnf1a-few10.png) | 0.7090 | 0.0603 | 0.9067 | 0.7319 |
|  | [Pou5f1](../../learning-curves/plots/SetTransformer/GSE211862/panel2/Pou5f1-few10.png) | 0.3543 | -1.7669 | 0.9206 | 0.7325 |
|  | **三靶平均** | **0.6380** | **-0.3556** | **0.9381** | **0.8129** |
| Janossy Pooling | [Ascl1](../../learning-curves/plots/JanossyPooling/GSE211862/panel2/Ascl1-few10.png) | 0.8510 | 0.6412 | 0.9872 | 0.9743 |
|  | [Hnf1a](../../learning-curves/plots/JanossyPooling/GSE211862/panel2/Hnf1a-few10.png) | 0.7098 | 0.0629 | 0.9069 | 0.7319 |
|  | [Pou5f1](../../learning-curves/plots/JanossyPooling/GSE211862/panel2/Pou5f1-few10.png) | 0.3548 | -1.7659 | 0.9212 | 0.7350 |
|  | **三靶平均** | **0.6385** | **-0.3539** | **0.9384** | **0.8137** |
| NAM | [Ascl1](../../learning-curves/plots/NAM/GSE211862/panel2/Ascl1-few10.png) | 0.9085 | 0.8103 | 0.9844 | 0.9674 |
|  | [Hnf1a](../../learning-curves/plots/NAM/GSE211862/panel2/Hnf1a-few10.png) | 0.7705 | 0.5356 | 0.9123 | 0.7091 |
|  | [Pou5f1](../../learning-curves/plots/NAM/GSE211862/panel2/Pou5f1-few10.png) | 0.2951 | -0.1715 | 0.8706 | 0.0359 |
|  | **三靶平均** | **0.6580** | **0.3915** | **0.9224** | **0.5708** |

## 简单基线

| 方法 | 本次还原的靶点 | ATE-Pearson ↑ | ATE-R² ↑ | Top20 Pearson ↑ | Top20 R² ↑ |
|---|---|---:|---:|---:|---:|
| 训练条件平均效应 | Ascl1 | 0.8325 | 0.5896 | 0.9860 | 0.7436 |
|  | Hnf1a | 0.3187 | -0.3265 | 0.5876 | -0.4421 |
|  | Pou5f1 | 0.0471 | -2.6488 | 0.5553 | -0.7616 |
|  | **三靶平均** | **0.3994** | **-0.7952** | **0.7096** | **-0.1534** |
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
| 可见单靶均值 | Ascl1 | 0.8508 | 0.6405 | 0.9872 | 0.9743 |
|  | Hnf1a | 0.7097 | 0.0629 | 0.9070 | 0.7321 |
|  | Pou5f1 | 0.3548 | -1.7643 | 0.9212 | 0.7346 |
|  | **三靶平均** | **0.6384** | **-0.3537** | **0.9385** | **0.8137** |

零效应基线的预测在所有基因上恒为零，因此两项 Pearson 均无定义，表中记作「—」。
