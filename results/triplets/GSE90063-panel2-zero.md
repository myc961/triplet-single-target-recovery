# GSE90063 · 第 2 组三靶 · 零测

本组的三个靶点为 **Nfkb1、Rel、Stat1**，每个靶点轮流作为一次预测目标。点模型表里的靶点名可打开该次训练与验证曲线。粗体行是上面三行未取整分数的等权算术平均，四项指标均越高越好。

[切换到同一组合的少测 10%](GSE90063-panel2-few10.md) · [其他三靶组合](README.md) · [四组汇总](../README.md) · [指标和基线公式（含负分实例）](../formulas.md) · [未取整数据](scores_by_triplet.csv)

## 模型

| 方法 | 本次还原的靶点 | ATE-Pearson ↑ | ATE-R² ↑ | Top20 Pearson ↑ | Top20 R² ↑ |
|---|---|---:|---:|---:|---:|
| PerturbedVAE | [Nfkb1](../../learning-curves/plots/PerturbedVAE/GSE90063/panel2/Nfkb1-zero.png) | 0.0433 | -0.2763 | 0.2002 | -0.5031 |
|  | [Rel](../../learning-curves/plots/PerturbedVAE/GSE90063/panel2/Rel-zero.png) | 0.0236 | -0.0216 | -0.1217 | -0.0132 |
|  | [Stat1](../../learning-curves/plots/PerturbedVAE/GSE90063/panel2/Stat1-zero.png) | -0.0282 | -0.0652 | 0.1055 | -0.0687 |
|  | **三靶平均** | **0.0129** | **-0.1210** | **0.0613** | **-0.1950** |
| SAMS-VAE | [Nfkb1](../../learning-curves/plots/SAMS-VAE/GSE90063/panel2/Nfkb1-zero.png) | 0.3701 | 0.0196 | 0.5909 | -0.2153 |
|  | [Rel](../../learning-curves/plots/SAMS-VAE/GSE90063/panel2/Rel-zero.png) | 0.3654 | 0.0797 | 0.4986 | 0.1482 |
|  | [Stat1](../../learning-curves/plots/SAMS-VAE/GSE90063/panel2/Stat1-zero.png) | 0.1833 | -0.2896 | 0.0623 | -0.1799 |
|  | **三靶平均** | **0.3063** | **-0.0634** | **0.3839** | **-0.0823** |
| CRADLE-VAE | [Nfkb1](../../learning-curves/plots/CRADLE-VAE/GSE90063/panel2/Nfkb1-zero.png) | 0.6497 | 0.1777 | 0.9120 | 0.6387 |
|  | [Rel](../../learning-curves/plots/CRADLE-VAE/GSE90063/panel2/Rel-zero.png) | 0.5149 | 0.0073 | 0.7694 | 0.5483 |
|  | [Stat1](../../learning-curves/plots/CRADLE-VAE/GSE90063/panel2/Stat1-zero.png) | 0.5594 | 0.0002 | 0.7458 | 0.4892 |
|  | **三靶平均** | **0.5747** | **0.0617** | **0.8091** | **0.5587** |
| CellCap | [Nfkb1](../../learning-curves/plots/CellCap/GSE90063/panel2/Nfkb1-zero.png) | 0.0907 | -0.0760 | 0.6539 | -0.3813 |
|  | [Rel](../../learning-curves/plots/CellCap/GSE90063/panel2/Rel-zero.png) | 0.1094 | -0.0274 | 0.5240 | 0.0421 |
|  | [Stat1](../../learning-curves/plots/CellCap/GSE90063/panel2/Stat1-zero.png) | 0.1501 | 0.0150 | 0.7112 | 0.0849 |
|  | **三靶平均** | **0.1167** | **-0.0295** | **0.6297** | **-0.0848** |
| scDisInFact | [Nfkb1](../../learning-curves/plots/scDisInFact/GSE90063/panel2/Nfkb1-zero.png) | 0.3692 | -0.0948 | 0.9326 | 0.4837 |
|  | [Rel](../../learning-curves/plots/scDisInFact/GSE90063/panel2/Rel-zero.png) | 0.2558 | -0.5737 | 0.7779 | 0.5254 |
|  | [Stat1](../../learning-curves/plots/scDisInFact/GSE90063/panel2/Stat1-zero.png) | 0.1579 | -0.7105 | 0.6606 | 0.3675 |
|  | **三靶平均** | **0.2610** | **-0.4597** | **0.7904** | **0.4588** |
| scLAMBDA | [Nfkb1](../../learning-curves/plots/scLAMBDA/GSE90063/panel2/Nfkb1-zero.png) | 0.7659 | 0.5771 | 0.9273 | 0.7137 |
|  | [Rel](../../learning-curves/plots/scLAMBDA/GSE90063/panel2/Rel-zero.png) | 0.5964 | -0.1081 | 0.8650 | 0.6725 |
|  | [Stat1](../../learning-curves/plots/scLAMBDA/GSE90063/panel2/Stat1-zero.png) | 0.6495 | -0.0993 | 0.9456 | 0.7481 |
|  | **三靶平均** | **0.6706** | **0.1232** | **0.9126** | **0.7114** |
| Scouter | [Nfkb1](../../learning-curves/plots/Scouter/GSE90063/panel2/Nfkb1-zero.png) | 0.4123 | -0.8629 | 0.8403 | 0.7056 |
|  | [Rel](../../learning-curves/plots/Scouter/GSE90063/panel2/Rel-zero.png) | 0.4608 | -1.0008 | 0.7849 | 0.5341 |
|  | [Stat1](../../learning-curves/plots/Scouter/GSE90063/panel2/Stat1-zero.png) | 0.3634 | -1.6899 | 0.7291 | 0.5151 |
|  | **三靶平均** | **0.4122** | **-1.1845** | **0.7848** | **0.5849** |
| PerturBench LatentAdditive | [Nfkb1](../../learning-curves/plots/LatentAdditive/GSE90063/panel2/Nfkb1-zero.png) | 0.7775 | 0.5856 | 0.9388 | 0.7923 |
|  | [Rel](../../learning-curves/plots/LatentAdditive/GSE90063/panel2/Rel-zero.png) | 0.5915 | -0.4427 | 0.8690 | 0.6067 |
|  | [Stat1](../../learning-curves/plots/LatentAdditive/GSE90063/panel2/Stat1-zero.png) | 0.7021 | 0.2931 | 0.9240 | 0.7654 |
|  | **三靶平均** | **0.6904** | **0.1453** | **0.9106** | **0.7214** |
| Set Transformer | [Nfkb1](../../learning-curves/plots/SetTransformer/GSE90063/panel2/Nfkb1-zero.png) | 0.5857 | -0.9552 | 0.8897 | 0.7718 |
|  | [Rel](../../learning-curves/plots/SetTransformer/GSE90063/panel2/Rel-zero.png) | 0.4562 | -5.5378 | 0.8457 | -0.3626 |
|  | [Stat1](../../learning-curves/plots/SetTransformer/GSE90063/panel2/Stat1-zero.png) | 0.4825 | -2.2819 | 0.9073 | 0.2480 |
|  | **三靶平均** | **0.5081** | **-2.9250** | **0.8809** | **0.2191** |
| Janossy Pooling | [Nfkb1](../../learning-curves/plots/JanossyPooling/GSE90063/panel2/Nfkb1-zero.png) | 0.6364 | 0.3540 | 0.9313 | 0.6475 |
|  | [Rel](../../learning-curves/plots/JanossyPooling/GSE90063/panel2/Rel-zero.png) | 0.4874 | -0.4628 | 0.9003 | 0.6494 |
|  | [Stat1](../../learning-curves/plots/JanossyPooling/GSE90063/panel2/Stat1-zero.png) | 0.5152 | -0.2589 | 0.9382 | 0.7662 |
|  | **三靶平均** | **0.5463** | **-0.1226** | **0.9233** | **0.6877** |
| NAM | [Nfkb1](../../learning-curves/plots/NAM/GSE90063/panel2/Nfkb1-zero.png) | 0.3277 | -0.4556 | 0.8669 | 0.5187 |
|  | [Rel](../../learning-curves/plots/NAM/GSE90063/panel2/Rel-zero.png) | 0.1748 | -1.1487 | 0.6168 | 0.2194 |
|  | [Stat1](../../learning-curves/plots/NAM/GSE90063/panel2/Stat1-zero.png) | 0.1055 | -1.4839 | 0.5890 | 0.2621 |
|  | **三靶平均** | **0.2027** | **-1.0294** | **0.6909** | **0.3334** |

## 简单基线

| 方法 | 本次还原的靶点 | ATE-Pearson ↑ | ATE-R² ↑ | Top20 Pearson ↑ | Top20 R² ↑ |
|---|---|---:|---:|---:|---:|
| 训练条件平均效应 | Nfkb1 | 0.7451 | 0.3983 | 0.9314 | 0.8547 |
|  | Rel | 0.5545 | -0.6864 | 0.8956 | 0.6114 |
|  | Stat1 | 0.6165 | -0.3768 | 0.8869 | 0.4176 |
|  | **三靶平均** | **0.6387** | **-0.2216** | **0.9046** | **0.6279** |
| 双靶减搭档 | Nfkb1 | 0.3600 | -0.4507 | 0.8808 | 0.7210 |
|  | Rel | 0.1249 | -1.5999 | 0.4297 | 0.0007 |
|  | Stat1 | 0.1059 | -1.5991 | 0.7166 | 0.2746 |
|  | **三靶平均** | **0.1969** | **-1.2166** | **0.6757** | **0.3321** |
| 三靶减搭档双靶 | Nfkb1 | 0.0308 | -6.8234 | 0.0138 | -1.8183 |
|  | Rel | 0.0670 | -6.7066 | 0.4928 | -0.3617 |
|  | Stat1 | -0.0281 | -10.1848 | -0.1636 | -2.3502 |
|  | **三靶平均** | **0.0232** | **-7.9050** | **0.1143** | **-1.5100** |
| 三靶校正 | Nfkb1 | 0.2019 | -10.3308 | 0.7464 | -1.3586 |
|  | Rel | 0.0364 | -11.4662 | 0.0238 | -2.0392 |
|  | Stat1 | 0.0900 | -15.1445 | 0.5331 | -2.8056 |
|  | **三靶平均** | **0.1094** | **-12.3138** | **0.4344** | **-2.0678** |
| 零效应 | Nfkb1 | — | -0.0843 | — | -0.4258 |
|  | Rel | — | -0.0319 | — | -0.0112 |
|  | Stat1 | — | -0.0089 | — | -0.0934 |
|  | **三靶平均** | **—** | **-0.0417** | **—** | **-0.1768** |

零效应基线的预测在所有基因上恒为零，因此两项 Pearson 均无定义，表中记作「—」。
零测没有开放目标单靶训练细胞，因此此页包含五条可计算的基线。
