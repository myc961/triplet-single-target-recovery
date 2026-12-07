# GSE211862 · 第 4 组三靶 · 少测 10%

本组的三个靶点为 **Ascl1、Hnf1a、Myod1**，每个靶点轮流作为一次预测目标。点模型表里的靶点名可打开该次训练与验证曲线。粗体行是上面三行未取整分数的等权算术平均，四项指标均越高越好。

[切换到同一组合的零测](GSE211862-panel4-zero.md) · [其他三靶组合](README.md) · [四组汇总](../README.md) · [指标和基线公式（含负分实例）](../formulas.md) · [未取整数据](scores_by_triplet.csv)

## 模型

| 方法 | 本次还原的靶点 | ATE-Pearson ↑ | ATE-R² ↑ | Top20 Pearson ↑ | Top20 R² ↑ |
|---|---|---:|---:|---:|---:|
| PerturbedVAE | [Ascl1](../../learning-curves/plots/PerturbedVAE/GSE211862/panel4/Ascl1-few10.png) | 0.1147 | 0.0118 | 0.3382 | -0.0187 |
|  | [Hnf1a](../../learning-curves/plots/PerturbedVAE/GSE211862/panel4/Hnf1a-few10.png) | -0.1311 | -0.2703 | -0.3383 | -0.7384 |
|  | [Myod1](../../learning-curves/plots/PerturbedVAE/GSE211862/panel4/Myod1-few10.png) | 0.4825 | 0.0393 | 0.8707 | -2.1794 |
|  | **三靶平均** | **0.1554** | **-0.0731** | **0.2902** | **-0.9788** |
| SAMS-VAE | [Ascl1](../../learning-curves/plots/SAMS-VAE/GSE211862/panel4/Ascl1-few10.png) | 0.7455 | 0.5248 | 0.9304 | 0.6536 |
|  | [Hnf1a](../../learning-curves/plots/SAMS-VAE/GSE211862/panel4/Hnf1a-few10.png) | 0.5096 | -0.1317 | 0.7788 | 0.2128 |
|  | [Myod1](../../learning-curves/plots/SAMS-VAE/GSE211862/panel4/Myod1-few10.png) | 0.8106 | 0.5345 | 0.8241 | -0.4550 |
|  | **三靶平均** | **0.6886** | **0.3092** | **0.8445** | **0.1371** |
| CRADLE-VAE | [Ascl1](../../learning-curves/plots/CRADLE-VAE/GSE211862/panel4/Ascl1-few10.png) | 0.8595 | 0.7149 | 0.9847 | 0.9561 |
|  | [Hnf1a](../../learning-curves/plots/CRADLE-VAE/GSE211862/panel4/Hnf1a-few10.png) | 0.5637 | -0.0263 | 0.8675 | 0.4396 |
|  | [Myod1](../../learning-curves/plots/CRADLE-VAE/GSE211862/panel4/Myod1-few10.png) | 0.9007 | 0.7868 | 0.9599 | 0.8427 |
|  | **三靶平均** | **0.7747** | **0.4918** | **0.9374** | **0.7461** |
| CellCap | [Ascl1](../../learning-curves/plots/CellCap/GSE211862/panel4/Ascl1-few10.png) | 0.8784 | 0.6324 | 0.9710 | 0.6880 |
|  | [Hnf1a](../../learning-curves/plots/CellCap/GSE211862/panel4/Hnf1a-few10.png) | 0.5319 | 0.1278 | 0.7132 | -0.0761 |
|  | [Myod1](../../learning-curves/plots/CellCap/GSE211862/panel4/Myod1-few10.png) | 0.9011 | 0.5865 | 0.9273 | -0.4531 |
|  | **三靶平均** | **0.7705** | **0.4489** | **0.8705** | **0.0530** |
| scDisInFact | [Ascl1](../../learning-curves/plots/scDisInFact/GSE211862/panel4/Ascl1-few10.png) | 0.7934 | 0.5292 | 0.9476 | 0.5855 |
|  | [Hnf1a](../../learning-curves/plots/scDisInFact/GSE211862/panel4/Hnf1a-few10.png) | 0.6063 | 0.1767 | 0.9064 | 0.3280 |
|  | [Myod1](../../learning-curves/plots/scDisInFact/GSE211862/panel4/Myod1-few10.png) | 0.7769 | 0.2785 | 0.7711 | -1.4228 |
|  | **三靶平均** | **0.7255** | **0.3281** | **0.8750** | **-0.1698** |
| scLAMBDA | [Ascl1](../../learning-curves/plots/scLAMBDA/GSE211862/panel4/Ascl1-few10.png) | 0.9144 | 0.8048 | 0.9904 | 0.9241 |
|  | [Hnf1a](../../learning-curves/plots/scLAMBDA/GSE211862/panel4/Hnf1a-few10.png) | 0.3234 | -0.3377 | 0.5691 | -0.4152 |
|  | [Myod1](../../learning-curves/plots/scLAMBDA/GSE211862/panel4/Myod1-few10.png) | 0.9285 | 0.7658 | 0.9434 | 0.1749 |
|  | **三靶平均** | **0.7221** | **0.4109** | **0.8343** | **0.2279** |
| Scouter | [Ascl1](../../learning-curves/plots/Scouter/GSE211862/panel4/Ascl1-few10.png) | 0.8479 | 0.6069 | 0.9867 | 0.9380 |
|  | [Hnf1a](../../learning-curves/plots/Scouter/GSE211862/panel4/Hnf1a-few10.png) | 0.3628 | -6.5077 | 0.7114 | 0.2191 |
|  | [Myod1](../../learning-curves/plots/Scouter/GSE211862/panel4/Myod1-few10.png) | 0.9414 | 0.7799 | 0.9863 | 0.9411 |
|  | **三靶平均** | **0.7174** | **-1.7070** | **0.8948** | **0.6994** |
| PerturBench LatentAdditive | [Ascl1](../../learning-curves/plots/LatentAdditive/GSE211862/panel4/Ascl1-few10.png) | 0.9127 | 0.8116 | 0.9866 | 0.9727 |
|  | [Hnf1a](../../learning-curves/plots/LatentAdditive/GSE211862/panel4/Hnf1a-few10.png) | 0.7080 | 0.2538 | 0.9271 | 0.8094 |
|  | [Myod1](../../learning-curves/plots/LatentAdditive/GSE211862/panel4/Myod1-few10.png) | 0.9498 | 0.8925 | 0.9762 | 0.9411 |
|  | **三靶平均** | **0.8568** | **0.6526** | **0.9633** | **0.9077** |
| Set Transformer | [Ascl1](../../learning-curves/plots/SetTransformer/GSE211862/panel4/Ascl1-few10.png) | 0.8501 | 0.6351 | 0.9873 | 0.9744 |
|  | [Hnf1a](../../learning-curves/plots/SetTransformer/GSE211862/panel4/Hnf1a-few10.png) | 0.6990 | 0.0219 | 0.9166 | 0.7979 |
|  | [Myod1](../../learning-curves/plots/SetTransformer/GSE211862/panel4/Myod1-few10.png) | 0.9392 | 0.8453 | 0.9888 | 0.9507 |
|  | **三靶平均** | **0.8294** | **0.5008** | **0.9642** | **0.9077** |
| Janossy Pooling | [Ascl1](../../learning-curves/plots/JanossyPooling/GSE211862/panel4/Ascl1-few10.png) | 0.8502 | 0.6349 | 0.9873 | 0.9743 |
|  | [Hnf1a](../../learning-curves/plots/JanossyPooling/GSE211862/panel4/Hnf1a-few10.png) | 0.6989 | 0.0210 | 0.9167 | 0.7983 |
|  | [Myod1](../../learning-curves/plots/JanossyPooling/GSE211862/panel4/Myod1-few10.png) | 0.9392 | 0.8453 | 0.9888 | 0.9506 |
|  | **三靶平均** | **0.8294** | **0.5004** | **0.9643** | **0.9077** |
| NAM | [Ascl1](../../learning-curves/plots/NAM/GSE211862/panel4/Ascl1-few10.png) | 0.7820 | 0.6042 | 0.9782 | 0.8273 |
|  | [Hnf1a](../../learning-curves/plots/NAM/GSE211862/panel4/Hnf1a-few10.png) | 0.6127 | 0.2638 | 0.8033 | 0.4311 |
|  | [Myod1](../../learning-curves/plots/NAM/GSE211862/panel4/Myod1-few10.png) | 0.9368 | 0.8056 | 0.9751 | 0.4417 |
|  | **三靶平均** | **0.7772** | **0.5579** | **0.9189** | **0.5667** |

## 简单基线

| 方法 | 本次还原的靶点 | ATE-Pearson ↑ | ATE-R² ↑ | Top20 Pearson ↑ | Top20 R² ↑ |
|---|---|---:|---:|---:|---:|
| 训练条件平均效应 | Ascl1 | 0.7303 | 0.4866 | 0.9622 | 0.8779 |
|  | Hnf1a | 0.1514 | -2.3698 | 0.4175 | -1.2721 |
|  | Myod1 | 0.8699 | 0.6722 | 0.8945 | -0.1715 |
|  | **三靶平均** | **0.5839** | **-0.4037** | **0.7581** | **-0.1886** |
| 双靶减搭档 | Ascl1 | 0.6732 | 0.4399 | 0.9494 | 0.7610 |
|  | Hnf1a | 0.3891 | -0.1878 | 0.6387 | 0.1769 |
|  | Myod1 | 0.8878 | 0.7181 | 0.9191 | 0.2717 |
|  | **三靶平均** | **0.6501** | **0.3234** | **0.8358** | **0.4032** |
| 三靶减搭档双靶 | Ascl1 | 0.3799 | 0.0422 | 0.8994 | 0.5433 |
|  | Hnf1a | 0.3240 | -0.3714 | 0.2078 | -0.3495 |
|  | Myod1 | 0.7790 | 0.5239 | 0.8852 | -0.4719 |
|  | **三靶平均** | **0.4943** | **0.0649** | **0.6641** | **-0.0927** |
| 三靶校正 | Ascl1 | 0.6744 | 0.2136 | 0.9160 | 0.7864 |
|  | Hnf1a | 0.2715 | -1.2575 | 0.7293 | 0.4149 |
|  | Myod1 | 0.8400 | 0.6927 | 0.9051 | 0.6861 |
|  | **三靶平均** | **0.5953** | **-0.1171** | **0.8502** | **0.6291** |
| 零效应 | Ascl1 | — | -0.0026 | — | -0.0366 |
|  | Hnf1a | — | -0.2469 | — | -0.7034 |
|  | Myod1 | — | -0.0035 | — | -2.3534 |
|  | **三靶平均** | **—** | **-0.0843** | **—** | **-1.0311** |
| 可见单靶均值 | Ascl1 | 0.8501 | 0.6350 | 0.9873 | 0.9743 |
|  | Hnf1a | 0.6989 | 0.0225 | 0.9167 | 0.7983 |
|  | Myod1 | 0.9394 | 0.8457 | 0.9888 | 0.9510 |
|  | **三靶平均** | **0.8295** | **0.5011** | **0.9642** | **0.9079** |

零效应基线的预测在所有基因上恒为零，因此两项 Pearson 均无定义，表中记作「—」。
