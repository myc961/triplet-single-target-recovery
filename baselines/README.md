# 从训练细胞重算简单基线

`run.py` 读取 [数据准备流程](../protocol/prepare.py) 生成的细胞表达矩阵和冻结划分。先在每个批次内用训练细胞估计 A 的效应，再根据固定测试集各批次的细胞数加权合并。单靶测试表达在最后一步提供实测效应。零测时估计五条基线；少测时还可以用已开放的单靶训练细胞估计第六条。

## 运行

以下命令从仓库根目录执行。`work` 是传给数据准备脚本 `--out` 的目录，`baseline-runs` 保存本次重算的输出。使用 Python 3.9 或以上版本、NumPy 和 pandas。无需 GPU，两个预算默认一起运行。

```shell
python baselines/run.py --prepared work --panel 1 --case GSE90063_Stat3 --out baseline-runs --check-published
python baselines/run.py --prepared work --panel 1 --case GSE211862_Myod1 --out baseline-runs --check-published
```

可用 `--budget zero` 或 `--budget few10` 指定其中一种预算。`--check-published` 检查每个基线的 2,000 维预测向量、实测向量和四项指标，参照文件位于 `results/`。这个参照只在生成预测后读取。上述两个从 GEO 源文件重建的样例均已运行，四种设置共 22 个模型外的基线结果，所有预测及实测向量与发布记录的最大绝对差为 0。

## 基线使用哪些细胞？

[六条基线的逐基因计算式与批次权重](../results/formulas.md)列出了各条差分怎样组合，以及实测单靶答案怎样计算。

| 名称 | 使用的训练信号 |
|---|---|
| Zero | 每个基因的预测效应为零。常数向量的 Pearson 无定义。 |
| TrainMean | 各可见扰动条件先减同批次训练对照，再对条件等权平均。 |
| PartnerSubtraction | 比较 A+B 与 B，再比较 A+C 与 C，两条路径等权平均。 |
| TripleMinusPair | 比较 A+B+C 与 B+C。 |
| TripleCorrection | 两条双靶差分之和，减去三靶相对 B+C 的差分。 |
| ObservedFewMean | 少测时开放的 A 单靶训练细胞均值，减去同批次训练对照均值。 |

公开的 24 个折在每个训练批次都有所需组合和对照。程序会检查实际数据是否满足此条件。每个基线输出到 `baseline-runs/panel1/baselines/<方法>/outputs/<数据集_靶点>/<预算>/`，其中 `paired_vectors.npz` 保存最终预测与真值，`training_support.json` 记录各批训练细胞数和证据路径数。每个靶点和预算另有汇总 CSV。关于四项指标的定义、组间重叠及所有结果，可查阅[完整结果表](../results/README.md)。只需从现成向量复算数字时，可运行[评分校验脚本](../results/verify_scores.py)。
