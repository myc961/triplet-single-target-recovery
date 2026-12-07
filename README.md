# 从三靶组合恢复单靶效应

**Single-target recovery from combinatorial perturbations.** A retrospective benchmark of eleven methods on two mouse single-cell datasets, with held-out single-target test cells, four effect metrics, training histories and figure code.

如果测过 A+B、A+C、B+C 和 A+B+C，能否预测单独施加 A 后哪些基因的表达会上升或下降？我们把一个三靶组合中的 A、B、C 轮流作为预测目标，让十一个已有模型各答同一道题，再用事先留出的真实单靶细胞核对。

![三靶轮流还原，以及 Stat3 的零测和少测划分](gallery/figures/01_task.png)

**图 1**　同一组合需要分别拟合三次。以 GSE90063 的 Stat3 为例，零测时所有 Stat3 单靶细胞退出训练和验证；少测时开放候选训练池约 10%，即 78 个细胞。两种预算都在同一批 355 个留出的 Stat3 单靶细胞上评分。

## 结果一览

**逐组读结果**　[八个三靶组合的逐靶明细](results/triplets/README.md)列出每个方法和基线在 A、B、C 上分别得到的四项分数，紧接着列出三靶平均。只看组间差异时，可以打开[各组三靶均值表](results/panel_means.md)或下载[原始精度 CSV](results/panel_means.csv)。两个数据集分别编号，零测与少测分别评分。

两套数据各选 4 个三靶组合，每组轮流还原 3 个靶点，比较零测和少测。**11 个方法各有 48 项测试，合计 528 项。** 其中 504 项新训、5 项续训、19 项复用。另有 264 项基线评分。全部分数均可从逐基因效应向量复算。[全部方法和基线的四张表](results/README.md) · [逐靶结果 CSV](results/per_target.csv) · [汇总 CSV](results/summary.csv) · [发布前核验范围](VERIFICATION.md)

点击下表的方法名，可直接查看它与 GSE90063、GSE211862 分别结合时改了哪些输入或训练步骤、为什么这样改，以及对应的代码。

| 全部 2,000 个评估基因的平均 ATE-Pearson ↑ | GSE90063 零测 | GSE90063 少测 | GSE211862 零测 | GSE211862 少测 |
|---|---:|---:|---:|---:|
| [PerturBench LatentAdditive](training/ADAPTATIONS.md#perturbench-latentadditive) | 0.6797 | 0.7049 | 0.6381 | 0.7389 |
| [scLAMBDA](training/ADAPTATIONS.md#sclambda) | 0.6677 | 0.6977 | 0.6345 | 0.6679 |
| [CRADLE-VAE](training/ADAPTATIONS.md#cradle-vae) | 0.5589 | 0.5838 | 0.5850 | 0.6694 |
| [Janossy Pooling](training/ADAPTATIONS.md#janossy-pooling) | 0.5564 | 0.5879 | 0.6351 | 0.7119 |
| [Set Transformer](training/ADAPTATIONS.md#set-transformer) | 0.5077 | 0.5607 | 0.6185 | 0.7123 |
| [Scouter](training/ADAPTATIONS.md#scouter) | 0.4369 | 0.4721 | 0.4977 | 0.5509 |
| [SAMS-VAE](training/ADAPTATIONS.md#sams-vae) | 0.2928 | 0.3357 | 0.5588 | 0.5773 |
| [scDisInFact](training/ADAPTATIONS.md#scdisinfact) | 0.2491 | 0.2971 | 0.5596 | 0.6200 |
| [NAM](training/ADAPTATIONS.md#nam) | 0.1606 | 0.2290 | 0.5819 | 0.6802 |
| [CellCap](training/ADAPTATIONS.md#cellcap) | 0.0797 | 0.0691 | 0.5744 | 0.6033 |
| [PerturbedVAE](training/ADAPTATIONS.md#perturbedvae) | 0.0078 | 0.0079 | 0.1124 | 0.1558 |
| 该列最高的简单基线 | 0.6321 | 0.6514 | 0.5584 | 0.7124 |
| 对应基线 | 训练条件平均效应 | 训练条件平均效应 | 双靶减搭档 | 可见单靶均值 |

ATE 是相对匹配对照的平均表达变化。全基因 Pearson 衡量预测与实测变化的线性相关程度，R² 还体现数值偏差。Top20 两项只评价本轮实测绝对效应最大的 20 个基因。在 GSE211862 少测条件下，LatentAdditive 的全基因 Pearson 为 **0.7389**，可见单靶均值为 **0.7124**；在同一设置下，Top20 R² 分别为 **0.6342** 和 **0.8617**。读者可以从完整表判断哪种方法适合所关心的指标。

每列先在组合内等权平均三个靶点，再等权平均四个组合。组间存在重复靶点和测试细胞；每列的 12 个靶次属于相关观测。最高简单基线按该列测试汇总的平均 ATE-Pearson 描述性选出。该回顾性实验衡量在两套特定数据上恢复单靶效应的能力，实际节约的实验成本仍需前瞻验证。

## 看图、查分与复现

| 读者想做什么 | 入口 |
|---|---|
| 按细胞数筛选 GSE90063 和 GSE211862 的恢复方向，查看本次使用的 24 个方向 | [下载可筛选的 Excel 表格](protocol/recovery-direction-feasibility.xlsx?raw=1)。两个数据集分别排名，三靶、搭档双靶、目标单靶、对照四组中的最少细胞数越多，排名越靠前。 |
| 看全部方法和简单基线，在四项指标上逐一对比 | [四张表与解读](results/README.md) |
| 看任务图、三种方法的原理和三张结果图 | [中文图解](gallery/README.md) · [五图 PDF](gallery/figures/five_figures.pdf) |
| 单独查看 SAMS-VAE 的机制、训练损失和还原案例 | [中英文主图与两份图集](sams-vae/README.md) |
| 跟着一轮真实实验，读懂验证分数和测试分数 | [Myod1 零测示例](gallery/docs/myod1-example.md) |
| 直接查看任意一次训练的损失、验证曲线和选中的检查点 | [逐折训练与验证曲线](learning-curves/README.md) · [同一 Myod1 零测折的十页 PDF](learning-curves/myod1-zero-ten-methods.pdf) |
| 判断训练末段是否趋稳、为什么保留这个检查点 | [选点依据、停训原因及逐次核验](learning-curves/selection/README.md) |
| 查看每种方法实际改了什么、为什么要改，以及怎样从组合预测单靶 | [逐方法适配说明](training/ADAPTATIONS.md) |
| 从发布的预测向量重新计算分数 | [指标复算脚本](results/verify_scores.py) |
| 查四项指标和六条基线的公式，理解负分 | [计算公式与 Nfkb1 实例](results/formulas.md) |
| 从 GEO 输入恢复三靶子集、固定细胞划分和评估基因 | [数据与划分](protocol/README.md) |
| 重新训练单个方法、选择预算和数据集 | [各方法的训练入口与上游依赖](training/README.md) |
| 从训练细胞重算简单基线 | [基线说明与代码](baselines/README.md) |

### 先核对结果

从仓库根目录执行。第一条只需要 Python 标准库，后两条复算和重画随附结果时使用 NumPy、pandas 和 Matplotlib，无需 GPU。

```shell
python gallery/scripts/read_example.py
python -m pip install -r gallery/requirements.txt
python results/verify_scores.py
python gallery/scripts/plot_results.py
```

复核脚本的预期输出为 `Verified 792 target-level rows (528 model, 264 baseline) and 66 macro rows.` 重画的三张结果图保存到 `gallery/figures/`。数据准备代码已用两套 GEO 原始文件重建全部 24 个目标折，并与原实验输入逐项核对。从这些训练细胞重算的 264 条基线，预测向量与存档的最大逐基因绝对差为 0。在第一组三靶的 Myod1 零测折，逐个加载十种方法原先选中的权重，在重新准备的细胞上生成 2,000 维效应；与各自存档预测的最大逐基因绝对差均小于 4.3 × 10⁻⁸。本次发布复用已完成的训练记录；从头拟合全部模型需要另外运行训练文档中的命令。

### 数据与方法

GSE90063 使用未刺激的小鼠骨髓来源树突细胞；GSE211862 使用 48 小时的小鼠胚胎成纤维细胞（重复 1）。两套数据各自沿用其预处理口径。比较方法表现时，请在同一数据集、同一三靶组、同一靶点和预算内对照。[GSE90063](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE90063) · [GSE211862](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE211862)

十一种方法为 PerturbedVAE、SAMS-VAE、CRADLE-VAE、CellCap、scDisInFact、scLAMBDA、Scouter、PerturBench LatentAdditive、Set Transformer、Janossy Pooling 和 NAM。图集中三种方法用以说明不同建模路径；全部十一种方法均纳入结果表。
