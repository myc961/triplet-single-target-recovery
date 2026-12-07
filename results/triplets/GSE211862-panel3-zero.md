# GSE211862 · 第 3 组三靶 · 零测

本组的三个靶点为 **Hnf1a、Myod1、Pou5f1**，每个靶点轮流作为一次预测目标。点模型表里的靶点名可打开该次训练与验证曲线。粗体行是上面三行未取整分数的等权算术平均，四项指标均越高越好。

[切换到同一组合的少测 10%](GSE211862-panel3-few10.md) · [其他三靶组合](README.md) · [四组汇总](../README.md) · [指标和基线公式（含负分实例）](../formulas.md) · [未取整数据](scores_by_triplet.csv)

## 模型

| 方法 | 本次还原的靶点 | ATE-Pearson ↑ | ATE-R² ↑ | Top20 Pearson ↑ | Top20 R² ↑ |
|---|---|---:|---:|---:|---:|
| PerturbedVAE | [Hnf1a](../../learning-curves/plots/PerturbedVAE/GSE211862/panel3/Hnf1a-zero.png) | -0.2574 | -0.3108 | -0.5851 | -0.8603 |
|  | [Myod1](../../learning-curves/plots/PerturbedVAE/GSE211862/panel3/Myod1-zero.png) | 0.2790 | 0.0189 | 0.4450 | -2.1585 |
|  | [Pou5f1](../../learning-curves/plots/PerturbedVAE/GSE211862/panel3/Pou5f1-zero.png) | 0.0773 | -0.1246 | 0.2408 | -0.4163 |
|  | **三靶平均** | **0.0330** | **-0.1388** | **0.0336** | **-1.1450** |
| SAMS-VAE | [Hnf1a](../../learning-curves/plots/SAMS-VAE/GSE211862/panel3/Hnf1a-zero.png) | 0.5959 | 0.0782 | 0.8297 | 0.4335 |
|  | [Myod1](../../learning-curves/plots/SAMS-VAE/GSE211862/panel3/Myod1-zero.png) | 0.8059 | 0.4168 | 0.7642 | -0.9114 |
|  | [Pou5f1](../../learning-curves/plots/SAMS-VAE/GSE211862/panel3/Pou5f1-zero.png) | 0.0519 | -0.4184 | 0.4225 | -0.3323 |
|  | **三靶平均** | **0.4846** | **0.0255** | **0.6721** | **-0.2701** |
| CRADLE-VAE | [Hnf1a](../../learning-curves/plots/CRADLE-VAE/GSE211862/panel3/Hnf1a-zero.png) | 0.7747 | 0.5034 | 0.9128 | 0.6133 |
|  | [Myod1](../../learning-curves/plots/CRADLE-VAE/GSE211862/panel3/Myod1-zero.png) | 0.9412 | 0.8807 | 0.9647 | 0.8733 |
|  | [Pou5f1](../../learning-curves/plots/CRADLE-VAE/GSE211862/panel3/Pou5f1-zero.png) | 0.1494 | -1.1142 | 0.8006 | -0.1442 |
|  | **三靶平均** | **0.6218** | **0.0900** | **0.8927** | **0.4475** |
| CellCap | [Hnf1a](../../learning-curves/plots/CellCap/GSE211862/panel3/Hnf1a-zero.png) | 0.6872 | 0.1512 | 0.9048 | 0.1815 |
|  | [Myod1](../../learning-curves/plots/CellCap/GSE211862/panel3/Myod1-zero.png) | 0.8882 | 0.6580 | 0.8893 | -0.1001 |
|  | [Pou5f1](../../learning-curves/plots/CellCap/GSE211862/panel3/Pou5f1-zero.png) | -0.1430 | -0.3370 | 0.2229 | -0.6674 |
|  | **三靶平均** | **0.4775** | **0.1574** | **0.6723** | **-0.1953** |
| scDisInFact | [Hnf1a](../../learning-curves/plots/scDisInFact/GSE211862/panel3/Hnf1a-zero.png) | 0.6373 | 0.1499 | 0.8662 | 0.2431 |
|  | [Myod1](../../learning-curves/plots/scDisInFact/GSE211862/panel3/Myod1-zero.png) | 0.8040 | 0.3037 | 0.7701 | -1.1744 |
|  | [Pou5f1](../../learning-curves/plots/scDisInFact/GSE211862/panel3/Pou5f1-zero.png) | 0.1055 | -0.2240 | 0.8037 | -0.3249 |
|  | **三靶平均** | **0.5156** | **0.0765** | **0.8133** | **-0.4188** |
| scLAMBDA | [Hnf1a](../../learning-curves/plots/scLAMBDA/GSE211862/panel3/Hnf1a-zero.png) | 0.7879 | 0.3352 | 0.9420 | 0.3842 |
|  | [Myod1](../../learning-curves/plots/scLAMBDA/GSE211862/panel3/Myod1-zero.png) | 0.9602 | 0.8844 | 0.9754 | 0.7024 |
|  | [Pou5f1](../../learning-curves/plots/scLAMBDA/GSE211862/panel3/Pou5f1-zero.png) | 0.0778 | -0.5655 | 0.6639 | -0.3432 |
|  | **三靶平均** | **0.6086** | **0.2180** | **0.8604** | **0.2478** |
| Scouter | [Hnf1a](../../learning-curves/plots/Scouter/GSE211862/panel3/Hnf1a-zero.png) | 0.5696 | 0.0164 | 0.9659 | 0.9218 |
|  | [Myod1](../../learning-curves/plots/Scouter/GSE211862/panel3/Myod1-zero.png) | 0.8231 | -0.2288 | 0.9634 | 0.8809 |
|  | [Pou5f1](../../learning-curves/plots/Scouter/GSE211862/panel3/Pou5f1-zero.png) | 0.0735 | -14.6458 | 0.6234 | -2.6182 |
|  | **三靶平均** | **0.4887** | **-4.9527** | **0.8509** | **-0.2718** |
| PerturBench LatentAdditive | [Hnf1a](../../learning-curves/plots/LatentAdditive/GSE211862/panel3/Hnf1a-zero.png) | 0.8094 | 0.5311 | 0.9507 | 0.6733 |
|  | [Myod1](../../learning-curves/plots/LatentAdditive/GSE211862/panel3/Myod1-zero.png) | 0.9655 | 0.9280 | 0.9787 | 0.8836 |
|  | [Pou5f1](../../learning-curves/plots/LatentAdditive/GSE211862/panel3/Pou5f1-zero.png) | 0.2560 | -0.2889 | 0.7449 | 0.2304 |
|  | **三靶平均** | **0.6770** | **0.3901** | **0.8914** | **0.5958** |
| Set Transformer | [Hnf1a](../../learning-curves/plots/SetTransformer/GSE211862/panel3/Hnf1a-zero.png) | 0.7696 | 0.1607 | 0.9172 | 0.5314 |
|  | [Myod1](../../learning-curves/plots/SetTransformer/GSE211862/panel3/Myod1-zero.png) | 0.9200 | 0.6228 | 0.9685 | 0.6594 |
|  | [Pou5f1](../../learning-curves/plots/SetTransformer/GSE211862/panel3/Pou5f1-zero.png) | 0.1603 | -2.3045 | 0.7297 | -0.0633 |
|  | **三靶平均** | **0.6166** | **-0.5070** | **0.8718** | **0.3758** |
| Janossy Pooling | [Hnf1a](../../learning-curves/plots/JanossyPooling/GSE211862/panel3/Hnf1a-zero.png) | 0.7804 | 0.5498 | 0.9431 | 0.7990 |
|  | [Myod1](../../learning-curves/plots/JanossyPooling/GSE211862/panel3/Myod1-zero.png) | 0.9587 | 0.9162 | 0.9643 | 0.9124 |
|  | [Pou5f1](../../learning-curves/plots/JanossyPooling/GSE211862/panel3/Pou5f1-zero.png) | 0.1153 | -2.5139 | 0.6175 | -0.2474 |
|  | **三靶平均** | **0.6182** | **-0.3493** | **0.8417** | **0.4880** |
| NAM | [Hnf1a](../../learning-curves/plots/NAM/GSE211862/panel3/Hnf1a-zero.png) | 0.5479 | 0.1572 | 0.8366 | 0.5733 |
|  | [Myod1](../../learning-curves/plots/NAM/GSE211862/panel3/Myod1-zero.png) | 0.9419 | 0.8796 | 0.9659 | 0.8001 |
|  | [Pou5f1](../../learning-curves/plots/NAM/GSE211862/panel3/Pou5f1-zero.png) | 0.2073 | -0.0936 | 0.7678 | 0.1105 |
|  | **三靶平均** | **0.5657** | **0.3144** | **0.8568** | **0.4946** |

## 简单基线

| 方法 | 本次还原的靶点 | ATE-Pearson ↑ | ATE-R² ↑ | Top20 Pearson ↑ | Top20 R² ↑ |
|---|---|---:|---:|---:|---:|
| 训练条件平均效应 | Hnf1a | 0.2268 | -2.0318 | 0.6077 | -0.6770 |
|  | Myod1 | 0.8926 | 0.5728 | 0.9676 | -0.2576 |
|  | Pou5f1 | -0.0972 | -10.0009 | 0.2692 | -4.5832 |
|  | **三靶平均** | **0.3407** | **-3.8200** | **0.6149** | **-1.8393** |
| 双靶减搭档 | Hnf1a | 0.5627 | 0.1605 | 0.8064 | 0.5727 |
|  | Myod1 | 0.9396 | 0.8783 | 0.9676 | 0.8536 |
|  | Pou5f1 | 0.0468 | -0.4963 | 0.2899 | -0.2700 |
|  | **三靶平均** | **0.5164** | **0.1808** | **0.6880** | **0.3854** |
| 三靶减搭档双靶 | Hnf1a | 0.3024 | -0.5442 | 0.5442 | 0.1877 |
|  | Myod1 | 0.9027 | 0.8019 | 0.9400 | 0.5656 |
|  | Pou5f1 | 0.1390 | -0.7038 | 0.3112 | -0.1404 |
|  | **三靶平均** | **0.4480** | **-0.1487** | **0.5984** | **0.2043** |
| 三靶校正 | Hnf1a | 0.5233 | -0.2842 | 0.7810 | 0.5591 |
|  | Myod1 | 0.9207 | 0.8196 | 0.9713 | 0.9387 |
|  | Pou5f1 | -0.0426 | -3.3757 | 0.0507 | -1.3181 |
|  | **三靶平均** | **0.4671** | **-0.9468** | **0.6010** | **0.0599** |
| 零效应 | Hnf1a | — | -0.2629 | — | -0.7336 |
|  | Myod1 | — | -0.0050 | — | -2.3338 |
|  | Pou5f1 | — | -0.2700 | — | -0.5446 |
|  | **三靶平均** | **—** | **-0.1793** | **—** | **-1.2040** |

零效应基线的预测在所有基因上恒为零，因此两项 Pearson 均无定义，表中记作「—」。
零测没有开放目标单靶训练细胞，因此此页包含五条可计算的基线。
