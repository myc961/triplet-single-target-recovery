# 从组合扰动中恢复单靶效应 · Single-target recovery

如果已经测过 A+B、A+C、B+C 和 A+B+C，把 A 单独施加时会发生什么，还能预测出来吗？我们在两套小鼠单细胞数据中，让 A、B、C 轮流作为待预测的靶点，再用留出的真实单靶细胞核对。这里展示 **LatentAdditive、scLAMBDA 和 Set Transformer** 三种已有方法的比较。

![三靶轮流还原单靶的任务和零测、少测划分](figures/01_task.png)

**图 1｜怎样出题。** 以 GSE90063 的 Stat3 为例。零测时，模型看到含 Stat3 的组合，却看不到任何 Stat3 单靶训练或验证细胞。少测时开放 78 个 Stat3 单靶训练细胞。两次都在同一批 355 个留出的 Stat3 单靶细胞上评分。因此，两次分数的差异反映在固定考题下开放部分单靶数据后的表现。[三种方法的原理图](figures/02_mechanisms.png) · [两套数据及划分说明](RESULTS.md)

## 三种方法与简单基线相差多少？

下表是全 2,000 个评估基因的 **ATE-Pearson**。它衡量预测与实测单靶效应的线性相关程度。例如，在实测上升更多的基因上，模型是否也往往预测出更大的变化。每列先在一个三靶组合内平均三个靶点，再平均四个组合。四组之间可以有相同靶点，因此每列的 12 次还原属于有重叠的测试。

| 方法（点击看结果图） | GSE90063 零测 | GSE90063 少测 | GSE211862 零测 | GSE211862 少测 |
|---|---:|---:|---:|---:|
| [LatentAdditive](figures/03_latentadditive.png) | 0.6797 | 0.7049 | 0.6381 | 0.7389 |
| [scLAMBDA](figures/04_sclambda.png) | 0.6677 | 0.6977 | 0.6345 | 0.6679 |
| [Set Transformer](figures/05_settransformer.png) | 0.5077 | 0.5607 | 0.6185 | 0.7123 |
| 简单基线（每列按平均 ATE-Pearson 取最高者） | 0.6321 | 0.6514 | 0.5584 | 0.7124 |

**怎样读这些数字。** 在 GSE211862 少测这一列，可见单靶均值基线先平均已开放的单靶细胞，再减去对照。Set Transformer 与它的相关性几乎持平。LatentAdditive 的全基因相关性更高，但在实测变化最大的 20 个基因上，模型的 Top20 R² 为 0.6342，基线为 0.8617。换一个指标，结论也会变化。[四项指标与六条基线公式](../results/formulas.md) · [逐图解读](RESULTS.md) · [逐靶原始分数](data/tidy_scores.csv)

## 跟一个例子走一遍

打开 **[Myod1 零测示例](docs/myod1-example.md)**，从逐靶表找出一条结果，再对照训练日志和验证选点。训练曲线对应 GSE211862 第一组三靶中的 Myod1 零测实验。用同一个例子可以直接比较三种方法各自如何选点。

随附两张 CSV 能复查分数、查看这个示例的训练记录并重画三张结果图。在本目录安装依赖后运行：

```shell
python -m pip install -r requirements.txt
python scripts/plot_results.py
```

[逐靶评分表](data/tidy_scores.csv) · [示例训练与验证日志](data/example_history.csv) · [五图合集 PDF](figures/five_figures.pdf) · [任务图可编辑 SVG](figures/01_task.svg) · [原理图可编辑 SVG](figures/02_mechanisms.svg)
