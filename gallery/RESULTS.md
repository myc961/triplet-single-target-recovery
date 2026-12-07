# 从组合扰动中恢复单靶效应

这是一项对三种既有模型的回顾性比较。给定含有 A 的双靶、三靶细胞，模型能否在 A 单独施加时预测其表达效应？用 GSE90063 和 GSE211862 的真实单靶细胞检验。三种方法共 144 个逐靶测试结果。

## 图 1　三靶轮换任务与数据划分

![三种单靶、三种双靶、一种三靶和对照。以 Stat3 为例，零测和少测分别开放 0 个和 78 个单靶训练细胞，统一在 355 个留出的单靶细胞上评分。](figures/01_task.png)

GSE90063 采用未刺激的小鼠骨髓来源树突细胞，GSE211862 采用 48 小时的小鼠胚胎成纤维细胞（重复 1）。两个数据集分别选 4 个三靶组合。对每个组合，轮流将 A、B、C 设为待恢复单靶，每轮独立拟合。对照、搭档单靶、双靶和三靶条件提供训练细胞。

- **零测**。目标单靶的所有细胞均退出训练和验证。
- **少测**。开放目标单靶候选训练池约 10% 的细胞，其他条件的训练和验证划分保持一致。图中 Stat3 示例按捕获批次内取整，从 819 个候选细胞中实际开放 78 个。
- **固定测试**。同一目标使用同一批测试细胞比较预算。每个“数据集 × 预算”有 12 个组内逐靶分数。组间会共享靶点和部分细胞，这 12 个观测不构成 12 个独立生物重复。

[可编辑 SVG](figures/01_task.svg) · [矢量 PDF](figures/01_task.pdf) · [GSE90063 数据登记](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE90063) · [GSE211862 数据登记](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE211862)

## 图 2　三种模型怎样预测单靶 A

![LatentAdditive 编码对照与整组靶点标签，scLAMBDA 结合细胞状态与基因语义向量，Set Transformer 用自注意力汇总靶点集合。三条路径最后都评估单靶平均表达效应。](figures/02_mechanisms.png)

| 本地适配 | 计算路径 |
|---|---|
| PerturBench LatentAdditive | 编码对照表达和批次信息，再编码整组扰动的多热标签。两种潜在表示相加后解码表达。 |
| scLAMBDA | 训练中把细胞基础状态与扰动表示分开。将小鼠靶点映射到人类同源基因的 GenePT 向量，先对组合内向量求和，再编码和解码。该模型使用了外部基因语义信息。 |
| Set Transformer | 把靶点视作无序集合，每个靶点对应一个输入元素。两层集合自注意力和单个种子的注意力汇聚输出条件级效应。训练监督来自条件平均变化，查询时取单靶读出与对照读出之差。 |

[可编辑 SVG](figures/02_mechanisms.svg) · [矢量 PDF](figures/02_mechanisms.pdf)

## 三种方法的实测结果

表中为全 2,000 个评估基因上的平均 ATE-Pearson。先在每个三靶组合内对三个靶点等权平均，再对四个组合等权平均。

| 方法 | GSE90063 零测 | GSE90063 少测 | GSE211862 零测 | GSE211862 少测 |
|---|---:|---:|---:|---:|
| LatentAdditive | 0.6797 | 0.7049 | 0.6381 | 0.7389 |
| scLAMBDA | 0.6677 | 0.6977 | 0.6345 | 0.6679 |
| Set Transformer | 0.5077 | 0.5607 | 0.6185 | 0.7123 |
| 该设置下平均 ATE-Pearson 最高的简单基线 | 0.6321 | 0.6514 | 0.5584 | 0.7124 |

三张图使用同一种读法。**a** 中每个点匹配同一组合、同一靶点、同一预算的模型与基线成绩。点在虚线上方表示模型的 ATE-Pearson 更高。**b** 统一展示 GSE211862 原组 Myod1 零测的训练与验证，检查点依据各自的非目标验证指标选择。**c** 的 Model / ATE-Pearson 列是模型的平均 ATE-Pearson。随后四列依次给出 ATE-Pearson、ATE-R²、Top20 Pearson、Top20 R² 的差值（Δ = 模型分数 − 同一基线分数）。正值表示模型分数较高，负值表示基线分数较高。差值从未取整的分数计算；图中通常保留四位小数，极小的非零差值保留五位。[四项指标、六条基线与负分的计算公式](../results/formulas.md)

### 图 3　PerturBench LatentAdditive

![两套数据和两种预算下，LatentAdditive 的平均 ATE-Pearson 均高于候选基线；同图展示每折比较和 Myod1 的训练记录。](figures/03_latentadditive.png)

四种设置的平均 ATE-Pearson 均超过相应基线。GSE211862 少测时，全基因 ATE-R² 为 0.5038，基线为 −0.0516；只看实测变化最强的 20 个基因时，模型的 Top20 R² 为 0.6342，低于基线的 0.8617。示例训练依据验证重建损失选择第 168 轮，训练至第 218 轮结束。

[矢量 PDF](figures/03_latentadditive.pdf) · [可编辑 SVG](figures/03_latentadditive.svg)

### 图 4　scLAMBDA

![scLAMBDA 的平均 ATE-Pearson 在四种设置中有三种超过基线，GSE211862 少测时为 0.6679，低于 0.7124。](figures/04_sclambda.png)

GSE211862 少测时，scLAMBDA 的 ATE-Pearson 低于可见单靶均值基线，ATE-R² 更高（0.3979 对 −0.0516）。同一对预测可能在趋势相关性和数值误差上给出不同的排序。示例训练按非目标验证效应 Pearson 选择第 340 轮，第 390 轮停止。

[矢量 PDF](figures/04_sclambda.pdf) · [可编辑 SVG](figures/04_sclambda.svg)

### 图 5　Set Transformer

![Set Transformer 在 GSE211862 零测时超过双靶减搭档基线，少测时与可见单靶均值接近；在 GSE90063 上低于训练条件平均效应基线。](figures/05_settransformer.png)

GSE211862 零测时，Set Transformer 的 ATE-Pearson 为 0.6185，高于双靶减搭档的 0.5584，ATE-R² 为 −1.1348，低于基线的 0.2261。少测时，比较基线换成可见单靶均值。模型与该基线的 ATE-Pearson 分别为 0.7123 和 0.7124。示例训练按验证 RMSE 选择第 2,310 个优化步，第 2,410 步停止。

[矢量 PDF](figures/05_settransformer.pdf) · [可编辑 SVG](figures/05_settransformer.svg)

## 指标、基线与数据文件

ATE 是相对匹配对照的平均表达变化。每次测试在 2,000 个基因上计算 ATE-Pearson 和 ATE-R²。Top20 Pearson 和 Top20 R² 使用本折实测绝对 ATE 最大的 20 个基因，仅用于最终评分，保留变化方向。R² 可取负值。不同数据集沿用各自的归一化口径，方法与基线应在相同数据集、预算和目标下比较。

三张图在每个设置中用测试汇总时平均 ATE-Pearson 最高的简单基线作参照，同一行的四个指标都使用这个基线。GSE90063 两种预算的对应基线都是训练条件平均效应；GSE211862 零测为双靶减搭档，少测为可见单靶均值。基线的预测只使用训练细胞。图中报告描述性差异；本次设计不能据此断言某种机制导致提升，也没有测量实际节约的实验成本。

- [逐靶分数](data/tidy_scores.csv)含 144 条模型记录和 264 条基线记录。主键为 panel、dataset、budget、target、method。Zero 基线预测恒为零，它的 Pearson 留空。
- [示例训练日志](data/example_history.csv)保留了三个模型在原组 Myod1 零测时的实际记录。横轴由 x_unit 指定。epoch 和 best_epoch 两列对 Set Transformer 均以优化步计。scLAMBDA 的验证空值表示该轮没有安排验证。
- [完整五图 PDF](figures/five_figures.pdf)便于离线阅读。PNG 用于 README 预览，每张图另有矢量 PDF 和 SVG。

## 复画

在本目录运行以下命令可从随附数据重画三张结果图。两张原理性示意图的编辑源即为 SVG。

```shell
python -m pip install -r requirements.txt
python scripts/plot_results.py
```

## 方法与制图参考

- PerturBench 使用相同基准任务比较多种架构。本文借鉴原文图 3 同时呈现单次观测与汇总表现的做法，本实验点的单位是“组合内的还原靶点”。[论文](https://papers.nips.cc/paper_files/paper/2025/hash/8aee537279a66ced96319dfca3c00002-Abstract-Datasets_and_Benchmarks_Track.html) · [作者代码](https://github.com/altoslabs/perturbench)
- scLAMBDA 的原文图 2 用互补指标检查模型表现。这里同样分别考察趋势和数值准确度。[论文](https://pmc.ncbi.nlm.nih.gov/articles/PMC11643044/) · [作者代码](https://github.com/gefeiwang/scLAMBDA)
- Set Transformer 的原文图 1 展示集合编码、集合内交互及汇聚之间的关系。[论文](https://proceedings.mlr.press/v97/lee19d.html) · [作者代码](https://github.com/juho-lee/set_transformer)
- 图包借鉴了 scCross 用一份数据串起步骤的写法，以及 GraphMAE 将汇总成绩与可运行入口连接的做法。[scCross 教程](https://sccross.readthedocs.io/en/latest/tutorials.html) · [GraphMAE 运行说明](https://github.com/THUDM/GraphMAE#quick-start)

