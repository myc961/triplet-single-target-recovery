# 用 Myod1 看懂一次单靶还原

这次实验问的是，训练时隐藏所有只施加 Myod1 的细胞，模型能否从带有 Myod1 的组合中学到它单独施加时的作用？在 GSE211862 的第一组三个靶点 Ascl1、Myod1、Pou5f1 中，这里只读恢复 Myod1 的这一轮。真值来自留出的 Myod1 单靶细胞相对对照的平均表达变化。[任务图](../figures/01_task.png)

### 第一步　找出这一轮的分数

从图包根目录运行这一条命令，只需 Python 3 标准库。它会读取已有结果，打印四项测试分数，再列出每个模型实际选中的检查点。

```shell
python scripts/read_example.py
```

在逐靶分数表里也能手工找到这四行，同时筛选 `dataset=GSE211862`、`panel=1`、`budget=zero`、`target=Myod1`。其中“双靶减搭档”用训练中实测的组合效应扣除搭档效应，作为该设置的比较基线。[逐靶分数表](../data/tidy_scores.csv)

| Myod1 零测 | ATE-Pearson ↑ | ATE-R² ↑ | Top20 Pearson ↑ | Top20 R² ↑ |
|---|---:|---:|---:|---:|
| LatentAdditive | 0.9399 | 0.8670 | 0.9381 | 0.6796 |
| scLAMBDA | 0.9536 | 0.8474 | 0.9665 | 0.5152 |
| Set Transformer | 0.9411 | 0.7401 | 0.9617 | 0.5803 |
| 双靶减搭档 | 0.9351 | 0.8311 | 0.9700 | 0.6925 |

例如，scLAMBDA 对全部 2,000 个评估基因的效应预测与实测变化更相关，ATE-Pearson 为 0.9536，双靶减搭档为 0.9351。但在实测变化幅度最大的 20 个基因上，scLAMBDA 的 Top20 R² 为 0.5152，低于基线的 0.6925。这说明在这一次还原中，全基因变化趋势更接近真值，与最强变化的数值误差更小，是两个不同的问题。

### 第二步　从测试分数追到训练曲线

打开 scLAMBDA 的结果图，训练曲线对应的正是上述 Myod1 实验。模型按其他可见条件的验证效应 Pearson 选择了第 340 轮，此时验证值为 0.8610。上表的 0.9536 来自留出的 Myod1 单靶测试细胞。前者用于选检查点，后者回答隐藏单靶能恢复到什么程度。[scLAMBDA 结果图](../figures/04_sclambda.png) · [逐轮训练日志](../data/example_history.csv)

另外两种模型也用各自的验证标准选点。LatentAdditive 选中第 168 轮，验证重建损失为 1377.4450。Set Transformer 选中第 2,310 个优化步，验证 RMSE 为 0.1006。它们的损失单位不同。此图包支持从 CSV 查分数、核对选点和重画三张结果图。从原始细胞重新拟合还需各方法的训练代码、数据及划分文件。[LatentAdditive 结果图](../figures/03_latentadditive.png) · [Set Transformer 结果图](../figures/05_settransformer.png) · [返回首页](../README.md)
