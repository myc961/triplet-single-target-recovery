# GSE211862 · 第 4 组三靶 · 零测

本组的三个靶点为 **Ascl1、Hnf1a、Myod1**，每个靶点轮流作为一次预测目标。点模型表里的靶点名可打开该次训练与验证曲线。粗体行是上面三行未取整分数的等权算术平均，四项指标均越高越好。

[切换到同一组合的少测 10%](GSE211862-panel4-few10.md) · [其他三靶组合](README.md) · [四组汇总](../README.md) · [指标和基线公式（含负分实例）](../formulas.md) · [未取整数据](scores_by_triplet.csv)

## 模型

| 方法 | 本次还原的靶点 | ATE-Pearson ↑ | ATE-R² ↑ | Top20 Pearson ↑ | Top20 R² ↑ |
|---|---|---:|---:|---:|---:|
| PerturbedVAE | [Ascl1](../../learning-curves/plots/PerturbedVAE/GSE211862/panel4/Ascl1-zero.png) | 0.2378 | 0.0412 | 0.6795 | 0.0111 |
|  | [Hnf1a](../../learning-curves/plots/PerturbedVAE/GSE211862/panel4/Hnf1a-zero.png) | -0.0276 | -0.2208 | -0.0965 | -0.6921 |
|  | [Myod1](../../learning-curves/plots/PerturbedVAE/GSE211862/panel4/Myod1-zero.png) | 0.2251 | 0.0138 | 0.7673 | -2.2777 |
|  | **三靶平均** | **0.1451** | **-0.0552** | **0.4501** | **-0.9862** |
| SAMS-VAE | [Ascl1](../../learning-curves/plots/SAMS-VAE/GSE211862/panel4/Ascl1-zero.png) | 0.7106 | 0.4800 | 0.8951 | 0.6117 |
|  | [Hnf1a](../../learning-curves/plots/SAMS-VAE/GSE211862/panel4/Hnf1a-zero.png) | 0.4531 | -0.1396 | 0.7252 | 0.0435 |
|  | [Myod1](../../learning-curves/plots/SAMS-VAE/GSE211862/panel4/Myod1-zero.png) | 0.7863 | 0.4995 | 0.7745 | -0.6164 |
|  | **三靶平均** | **0.6500** | **0.2800** | **0.7983** | **0.0129** |
| CRADLE-VAE | [Ascl1](../../learning-curves/plots/CRADLE-VAE/GSE211862/panel4/Ascl1-zero.png) | 0.8512 | 0.7092 | 0.9590 | 0.8635 |
|  | [Hnf1a](../../learning-curves/plots/CRADLE-VAE/GSE211862/panel4/Hnf1a-zero.png) | 0.1453 | -1.2036 | 0.4779 | -0.7227 |
|  | [Myod1](../../learning-curves/plots/CRADLE-VAE/GSE211862/panel4/Myod1-zero.png) | 0.8938 | 0.7121 | 0.9232 | 0.4251 |
|  | **三靶平均** | **0.6301** | **0.0726** | **0.7867** | **0.1886** |
| CellCap | [Ascl1](../../learning-curves/plots/CellCap/GSE211862/panel4/Ascl1-zero.png) | 0.8540 | 0.5030 | 0.9551 | 0.5288 |
|  | [Hnf1a](../../learning-curves/plots/CellCap/GSE211862/panel4/Hnf1a-zero.png) | 0.4190 | -0.0225 | 0.5354 | -0.2941 |
|  | [Myod1](../../learning-curves/plots/CellCap/GSE211862/panel4/Myod1-zero.png) | 0.8828 | 0.4952 | 0.9280 | -0.8339 |
|  | **三靶平均** | **0.7186** | **0.3252** | **0.8062** | **-0.1997** |
| scDisInFact | [Ascl1](../../learning-curves/plots/scDisInFact/GSE211862/panel4/Ascl1-zero.png) | 0.8237 | 0.4943 | 0.9561 | 0.5423 |
|  | [Hnf1a](../../learning-curves/plots/scDisInFact/GSE211862/panel4/Hnf1a-zero.png) | 0.4202 | 0.0082 | 0.7227 | -0.1198 |
|  | [Myod1](../../learning-curves/plots/scDisInFact/GSE211862/panel4/Myod1-zero.png) | 0.8086 | 0.3219 | 0.7662 | -1.1716 |
|  | **三靶平均** | **0.6842** | **0.2748** | **0.8150** | **-0.2497** |
| scLAMBDA | [Ascl1](../../learning-curves/plots/scLAMBDA/GSE211862/panel4/Ascl1-zero.png) | 0.8993 | 0.7631 | 0.9882 | 0.8887 |
|  | [Hnf1a](../../learning-curves/plots/scLAMBDA/GSE211862/panel4/Hnf1a-zero.png) | 0.4407 | -0.0185 | 0.6085 | -0.2864 |
|  | [Myod1](../../learning-curves/plots/scLAMBDA/GSE211862/panel4/Myod1-zero.png) | 0.9237 | 0.7453 | 0.9341 | 0.0761 |
|  | **三靶平均** | **0.7545** | **0.4966** | **0.8436** | **0.2261** |
| Scouter | [Ascl1](../../learning-curves/plots/Scouter/GSE211862/panel4/Ascl1-zero.png) | 0.5414 | -3.2186 | 0.9416 | 0.7729 |
|  | [Hnf1a](../../learning-curves/plots/Scouter/GSE211862/panel4/Hnf1a-zero.png) | 0.2219 | -3.9981 | 0.5178 | -0.2417 |
|  | [Myod1](../../learning-curves/plots/Scouter/GSE211862/panel4/Myod1-zero.png) | 0.6708 | -1.4912 | 0.8915 | 0.6364 |
|  | **三靶平均** | **0.4781** | **-2.9026** | **0.7836** | **0.3892** |
| PerturBench LatentAdditive | [Ascl1](../../learning-curves/plots/LatentAdditive/GSE211862/panel4/Ascl1-zero.png) | 0.8744 | 0.7241 | 0.9801 | 0.8663 |
|  | [Hnf1a](../../learning-curves/plots/LatentAdditive/GSE211862/panel4/Hnf1a-zero.png) | 0.2460 | -0.2544 | 0.4306 | -0.3947 |
|  | [Myod1](../../learning-curves/plots/LatentAdditive/GSE211862/panel4/Myod1-zero.png) | 0.8945 | 0.7553 | 0.8734 | 0.1917 |
|  | **三靶平均** | **0.6716** | **0.4083** | **0.7614** | **0.2211** |
| Set Transformer | [Ascl1](../../learning-curves/plots/SetTransformer/GSE211862/panel4/Ascl1-zero.png) | 0.8256 | 0.4640 | 0.9712 | 0.9147 |
|  | [Hnf1a](../../learning-curves/plots/SetTransformer/GSE211862/panel4/Hnf1a-zero.png) | 0.4312 | -1.4604 | 0.6648 | -0.1420 |
|  | [Myod1](../../learning-curves/plots/SetTransformer/GSE211862/panel4/Myod1-zero.png) | 0.8969 | 0.7443 | 0.9208 | 0.8313 |
|  | **三靶平均** | **0.7179** | **-0.0840** | **0.8523** | **0.5346** |
| Janossy Pooling | [Ascl1](../../learning-curves/plots/JanossyPooling/GSE211862/panel4/Ascl1-zero.png) | 0.8818 | 0.7746 | 0.9828 | 0.9225 |
|  | [Hnf1a](../../learning-curves/plots/JanossyPooling/GSE211862/panel4/Hnf1a-zero.png) | 0.3208 | -0.9087 | 0.6193 | -0.1557 |
|  | [Myod1](../../learning-curves/plots/JanossyPooling/GSE211862/panel4/Myod1-zero.png) | 0.9241 | 0.8479 | 0.9302 | 0.7073 |
|  | **三靶平均** | **0.7089** | **0.2380** | **0.8441** | **0.4913** |
| NAM | [Ascl1](../../learning-curves/plots/NAM/GSE211862/panel4/Ascl1-zero.png) | 0.6887 | 0.4728 | 0.9647 | 0.7379 |
|  | [Hnf1a](../../learning-curves/plots/NAM/GSE211862/panel4/Hnf1a-zero.png) | 0.4596 | 0.0404 | 0.6092 | 0.0684 |
|  | [Myod1](../../learning-curves/plots/NAM/GSE211862/panel4/Myod1-zero.png) | 0.9001 | 0.7097 | 0.9218 | 0.1369 |
|  | **三靶平均** | **0.6828** | **0.4076** | **0.8319** | **0.3144** |

## 简单基线

| 方法 | 本次还原的靶点 | ATE-Pearson ↑ | ATE-R² ↑ | Top20 Pearson ↑ | Top20 R² ↑ |
|---|---|---:|---:|---:|---:|
| 训练条件平均效应 | Ascl1 | 0.6604 | 0.3338 | 0.9465 | 0.8384 |
|  | Hnf1a | 0.0728 | -3.4304 | 0.3017 | -2.0274 |
|  | Myod1 | 0.7921 | 0.5503 | 0.7941 | -0.6537 |
|  | **三靶平均** | **0.5084** | **-0.8488** | **0.6808** | **-0.6143** |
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

零效应基线的预测在所有基因上恒为零，因此两项 Pearson 均无定义，表中记作「—」。
零测没有开放目标单靶训练细胞，因此此页包含五条可计算的基线。
