# GSE211862 · 第 3 组三靶 · 少测 10%

本组的三个靶点为 **Hnf1a、Myod1、Pou5f1**，每个靶点轮流作为一次预测目标。点模型表里的靶点名可打开该次训练与验证曲线。粗体行是上面三行未取整分数的等权算术平均，四项指标均越高越好。

[切换到同一组合的零测](GSE211862-panel3-zero.md) · [其他三靶组合](README.md) · [四组汇总](../README.md) · [指标和基线公式（含负分实例）](../formulas.md) · [未取整数据](scores_by_triplet.csv)

## 模型

| 方法 | 本次还原的靶点 | ATE-Pearson ↑ | ATE-R² ↑ | Top20 Pearson ↑ | Top20 R² ↑ |
|---|---|---:|---:|---:|---:|
| PerturbedVAE | [Hnf1a](../../learning-curves/plots/PerturbedVAE/GSE211862/panel3/Hnf1a-few10.png) | -0.1576 | -0.2637 | -0.2831 | -0.7709 |
|  | [Myod1](../../learning-curves/plots/PerturbedVAE/GSE211862/panel3/Myod1-few10.png) | 0.4263 | 0.0418 | 0.4603 | -2.0991 |
|  | [Pou5f1](../../learning-curves/plots/PerturbedVAE/GSE211862/panel3/Pou5f1-few10.png) | 0.0688 | -0.1936 | 0.2672 | -0.4781 |
|  | **三靶平均** | **0.1125** | **-0.1385** | **0.1482** | **-1.1160** |
| SAMS-VAE | [Hnf1a](../../learning-curves/plots/SAMS-VAE/GSE211862/panel3/Hnf1a-few10.png) | 0.5710 | 0.0745 | 0.8253 | 0.3341 |
|  | [Myod1](../../learning-curves/plots/SAMS-VAE/GSE211862/panel3/Myod1-few10.png) | 0.8044 | 0.4465 | 0.7886 | -0.7975 |
|  | [Pou5f1](../../learning-curves/plots/SAMS-VAE/GSE211862/panel3/Pou5f1-few10.png) | 0.0628 | -0.4141 | 0.3792 | -0.3077 |
|  | **三靶平均** | **0.4794** | **0.0356** | **0.6643** | **-0.2570** |
| CRADLE-VAE | [Hnf1a](../../learning-curves/plots/CRADLE-VAE/GSE211862/panel3/Hnf1a-few10.png) | 0.7988 | 0.4642 | 0.9306 | 0.7267 |
|  | [Myod1](../../learning-curves/plots/CRADLE-VAE/GSE211862/panel3/Myod1-few10.png) | 0.9470 | 0.8853 | 0.9768 | 0.9335 |
|  | [Pou5f1](../../learning-curves/plots/CRADLE-VAE/GSE211862/panel3/Pou5f1-few10.png) | 0.2703 | -0.1912 | 0.8920 | 0.1822 |
|  | **三靶平均** | **0.6720** | **0.3861** | **0.9331** | **0.6141** |
| CellCap | [Hnf1a](../../learning-curves/plots/CellCap/GSE211862/panel3/Hnf1a-few10.png) | 0.6574 | 0.0993 | 0.8925 | -0.0179 |
|  | [Myod1](../../learning-curves/plots/CellCap/GSE211862/panel3/Myod1-few10.png) | 0.9161 | 0.7300 | 0.9105 | 0.1583 |
|  | [Pou5f1](../../learning-curves/plots/CellCap/GSE211862/panel3/Pou5f1-few10.png) | -0.1032 | -0.3387 | 0.4462 | -0.6008 |
|  | **三靶平均** | **0.4901** | **0.1635** | **0.7497** | **-0.1534** |
| scDisInFact | [Hnf1a](../../learning-curves/plots/scDisInFact/GSE211862/panel3/Hnf1a-few10.png) | 0.5973 | 0.1485 | 0.8812 | 0.3721 |
|  | [Myod1](../../learning-curves/plots/scDisInFact/GSE211862/panel3/Myod1-few10.png) | 0.7831 | 0.3646 | 0.8238 | -0.9221 |
|  | [Pou5f1](../../learning-curves/plots/scDisInFact/GSE211862/panel3/Pou5f1-few10.png) | 0.2713 | -0.2298 | 0.8314 | -0.0500 |
|  | **三靶平均** | **0.5506** | **0.0944** | **0.8455** | **-0.2000** |
| scLAMBDA | [Hnf1a](../../learning-curves/plots/scLAMBDA/GSE211862/panel3/Hnf1a-few10.png) | 0.8119 | 0.4808 | 0.9418 | 0.6898 |
|  | [Myod1](../../learning-curves/plots/scLAMBDA/GSE211862/panel3/Myod1-few10.png) | 0.9650 | 0.9111 | 0.9798 | 0.8057 |
|  | [Pou5f1](../../learning-curves/plots/scLAMBDA/GSE211862/panel3/Pou5f1-few10.png) | 0.2620 | -0.1415 | 0.8141 | 0.0567 |
|  | **三靶平均** | **0.6796** | **0.4168** | **0.9119** | **0.5174** |
| Scouter | [Hnf1a](../../learning-curves/plots/Scouter/GSE211862/panel3/Hnf1a-few10.png) | 0.4990 | -2.5696 | 0.9280 | 0.6431 |
|  | [Myod1](../../learning-curves/plots/Scouter/GSE211862/panel3/Myod1-few10.png) | 0.8340 | -0.5575 | 0.9850 | 0.7803 |
|  | [Pou5f1](../../learning-curves/plots/Scouter/GSE211862/panel3/Pou5f1-few10.png) | 0.1130 | -63.6280 | 0.7320 | -4.0377 |
|  | **三靶平均** | **0.4820** | **-22.2517** | **0.8816** | **-0.8714** |
| PerturBench LatentAdditive | [Hnf1a](../../learning-curves/plots/LatentAdditive/GSE211862/panel3/Hnf1a-few10.png) | 0.8603 | 0.6814 | 0.9643 | 0.8878 |
|  | [Myod1](../../learning-curves/plots/LatentAdditive/GSE211862/panel3/Myod1-few10.png) | 0.9686 | 0.9273 | 0.9928 | 0.9787 |
|  | [Pou5f1](../../learning-curves/plots/LatentAdditive/GSE211862/panel3/Pou5f1-few10.png) | 0.3085 | -0.3237 | 0.8747 | -0.1887 |
|  | **三靶平均** | **0.7125** | **0.4283** | **0.9439** | **0.5593** |
| Set Transformer | [Hnf1a](../../learning-curves/plots/SetTransformer/GSE211862/panel3/Hnf1a-few10.png) | 0.7089 | 0.0612 | 0.9224 | 0.8057 |
|  | [Myod1](../../learning-curves/plots/SetTransformer/GSE211862/panel3/Myod1-few10.png) | 0.9419 | 0.8523 | 0.9888 | 0.9508 |
|  | [Pou5f1](../../learning-curves/plots/SetTransformer/GSE211862/panel3/Pou5f1-few10.png) | 0.3499 | -1.7455 | 0.9252 | 0.7643 |
|  | **三靶平均** | **0.6669** | **-0.2773** | **0.9455** | **0.8402** |
| Janossy Pooling | [Hnf1a](../../learning-curves/plots/JanossyPooling/GSE211862/panel3/Hnf1a-few10.png) | 0.7093 | 0.0637 | 0.9224 | 0.8057 |
|  | [Myod1](../../learning-curves/plots/JanossyPooling/GSE211862/panel3/Myod1-few10.png) | 0.9421 | 0.8525 | 0.9889 | 0.9508 |
|  | [Pou5f1](../../learning-curves/plots/JanossyPooling/GSE211862/panel3/Pou5f1-few10.png) | 0.3490 | -1.7525 | 0.9243 | 0.7612 |
|  | **三靶平均** | **0.6668** | **-0.2788** | **0.9452** | **0.8392** |
| NAM | [Hnf1a](../../learning-curves/plots/NAM/GSE211862/panel3/Hnf1a-few10.png) | 0.6782 | 0.3719 | 0.8908 | 0.7018 |
|  | [Myod1](../../learning-curves/plots/NAM/GSE211862/panel3/Myod1-few10.png) | 0.9555 | 0.9078 | 0.9840 | 0.8769 |
|  | [Pou5f1](../../learning-curves/plots/NAM/GSE211862/panel3/Pou5f1-few10.png) | 0.3330 | -0.0479 | 0.8850 | 0.2779 |
|  | **三靶平均** | **0.6556** | **0.4106** | **0.9199** | **0.6189** |

## 简单基线

| 方法 | 本次还原的靶点 | ATE-Pearson ↑ | ATE-R² ↑ | Top20 Pearson ↑ | Top20 R² ↑ |
|---|---|---:|---:|---:|---:|
| 训练条件平均效应 | Hnf1a | 0.3087 | -1.3453 | 0.6926 | -0.2592 |
|  | Myod1 | 0.9339 | 0.6903 | 0.9837 | 0.1149 |
|  | Pou5f1 | -0.0658 | -7.4548 | 0.3464 | -3.2918 |
|  | **三靶平均** | **0.3923** | **-2.7032** | **0.6743** | **-1.1454** |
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
| 可见单靶均值 | Hnf1a | 0.7091 | 0.0631 | 0.9223 | 0.8057 |
|  | Myod1 | 0.9421 | 0.8524 | 0.9889 | 0.9507 |
|  | Pou5f1 | 0.3490 | -1.7530 | 0.9242 | 0.7610 |
|  | **三靶平均** | **0.6667** | **-0.2792** | **0.9451** | **0.8391** |

零效应基线的预测在所有基因上恒为零，因此两项 Pearson 均无定义，表中记作「—」。
