# NAM 的训练与验证曲线

[十种方法总览](../README.md) · [怎样判断收敛和选择检查点](../selection/README.md) · [与原方法相比改了什么](../../training/ADAPTATIONS.md)

**接入三靶任务时的改动。** 按论文的 ExU 形式给每个靶点开关建立独立分支，输出改为 2,000 维并相加。用各批次条件相对同批对照的平均变化监督，比较只开启 A 与关闭全部开关的输出。

- **GSE90063**　按“捕获批次 × 扰动条件”构造训练样本，用本条件减同批训练对照的平均表达作为标签；网络输入是三个靶点开关。
- **GSE211862**　单批内按过表达组合取均值并扣除载体训练对照，三个因子各自对应一个加性分支；预测时比较只开目标与全关。

[查看本方法的两套数据适配与代码](../../training/ADAPTATIONS.md#nam)

## 怎样读这条曲线

训练目标含均方误差与分支输出惩罚。按非目标验证条件的效应 RMSE 选点，直接比较预测变化量与实测变化量。

下面展示 **GSE211862 第一组三靶、Myod1、零测** 的一次实际训练。横轴为优化步。选中的检查点在第 **1,140 步**，当时的验证效应 RMSE为 **0.1122**；日志最后记录到第 **1,290 步**。这次共记录了 130 个训练位置，其中 130 个位置有验证值。

![NAM 在 GSE211862 第一组三靶 Myod1 零测下的训练目标、验证指标和选中检查点](../plots/NAM/GSE211862/panel1/Myod1-zero.png)

**这一次训练的末段表现。** 从选中点到末次记录，训练目标为 0.00472 → 0.00472，验证指标为 0.112248 → 0.112258。最后五次实测验证值的范围为 [0.112249, 0.112258]。最后五次验证 RMSE 接近，训练目标相对选点也只小幅变化。这一折的两条记录都显示末段变化很小。

## GSE90063 的 24 张图

每行对应一次还原的靶点。点选数字打开对应训练曲线，数字表示选中检查点的位置。

| 三靶组合 | 本次还原靶点 | 零测 | 少测 10% |
|---|---|---:|---:|
| 第 1 组 · Nfkb1、Stat1、Stat3 | Nfkb1 | [第 60 步](../plots/NAM/GSE90063/panel1/Nfkb1-zero.png) | [第 110 步](../plots/NAM/GSE90063/panel1/Nfkb1-few10.png) |
| 第 1 组 | Stat1 | [第 50 步](../plots/NAM/GSE90063/panel1/Stat1-zero.png) | [第 100 步](../plots/NAM/GSE90063/panel1/Stat1-few10.png) |
| 第 1 组 | Stat3 | [第 80 步](../plots/NAM/GSE90063/panel1/Stat3-zero.png) | [第 100 步](../plots/NAM/GSE90063/panel1/Stat3-few10.png) |
| 第 2 组 · Nfkb1、Rel、Stat1 | Nfkb1 | [第 50 步](../plots/NAM/GSE90063/panel2/Nfkb1-zero.png) | [第 50 步](../plots/NAM/GSE90063/panel2/Nfkb1-few10.png) |
| 第 2 组 | Rel | [第 40 步](../plots/NAM/GSE90063/panel2/Rel-zero.png) | [第 80 步](../plots/NAM/GSE90063/panel2/Rel-few10.png) |
| 第 2 组 | Stat1 | [第 60 步](../plots/NAM/GSE90063/panel2/Stat1-zero.png) | [第 70 步](../plots/NAM/GSE90063/panel2/Stat1-few10.png) |
| 第 3 组 · Nfkb1、Spi1、Stat1 | Nfkb1 | [第 40 步](../plots/NAM/GSE90063/panel3/Nfkb1-zero.png) | [第 40 步](../plots/NAM/GSE90063/panel3/Nfkb1-few10.png) |
| 第 3 组 | Spi1 | [第 20 步](../plots/NAM/GSE90063/panel3/Spi1-zero.png) | [第 40 步](../plots/NAM/GSE90063/panel3/Spi1-few10.png) |
| 第 3 组 | Stat1 | [第 40 步](../plots/NAM/GSE90063/panel3/Stat1-zero.png) | [第 40 步](../plots/NAM/GSE90063/panel3/Stat1-few10.png) |
| 第 4 组 · Maff、Nfkb1、Stat1 | Maff | [第 40 步](../plots/NAM/GSE90063/panel4/Maff-zero.png) | [第 30 步](../plots/NAM/GSE90063/panel4/Maff-few10.png) |
| 第 4 组 | Nfkb1 | [第 20 步](../plots/NAM/GSE90063/panel4/Nfkb1-zero.png) | [第 40 步](../plots/NAM/GSE90063/panel4/Nfkb1-few10.png) |
| 第 4 组 | Stat1 | [第 40 步](../plots/NAM/GSE90063/panel4/Stat1-zero.png) | [第 60 步](../plots/NAM/GSE90063/panel4/Stat1-few10.png) |

## GSE211862 的 24 张图

每行对应一次还原的靶点。点选数字打开对应训练曲线，数字表示选中检查点的位置。

| 三靶组合 | 本次还原靶点 | 零测 | 少测 10% |
|---|---|---:|---:|
| 第 1 组 · Ascl1、Myod1、Pou5f1 | Ascl1 | [第 1,250 步](../plots/NAM/GSE211862/panel1/Ascl1-zero.png) | [第 1,020 步](../plots/NAM/GSE211862/panel1/Ascl1-few10.png) |
| 第 1 组 | Myod1 | [第 1,140 步](../plots/NAM/GSE211862/panel1/Myod1-zero.png) | [第 730 步](../plots/NAM/GSE211862/panel1/Myod1-few10.png) |
| 第 1 组 | Pou5f1 | [第 1,160 步](../plots/NAM/GSE211862/panel1/Pou5f1-zero.png) | [第 1,010 步](../plots/NAM/GSE211862/panel1/Pou5f1-few10.png) |
| 第 2 组 · Ascl1、Hnf1a、Pou5f1 | Ascl1 | [第 230 步](../plots/NAM/GSE211862/panel2/Ascl1-zero.png) | [第 250 步](../plots/NAM/GSE211862/panel2/Ascl1-few10.png) |
| 第 2 组 | Hnf1a | [第 190 步](../plots/NAM/GSE211862/panel2/Hnf1a-zero.png) | [第 200 步](../plots/NAM/GSE211862/panel2/Hnf1a-few10.png) |
| 第 2 组 | Pou5f1 | [第 330 步](../plots/NAM/GSE211862/panel2/Pou5f1-zero.png) | [第 220 步](../plots/NAM/GSE211862/panel2/Pou5f1-few10.png) |
| 第 3 组 · Hnf1a、Myod1、Pou5f1 | Hnf1a | [第 1,070 步](../plots/NAM/GSE211862/panel3/Hnf1a-zero.png) | [第 1,080 步](../plots/NAM/GSE211862/panel3/Hnf1a-few10.png) |
| 第 3 组 | Myod1 | [第 970 步](../plots/NAM/GSE211862/panel3/Myod1-zero.png) | [第 740 步](../plots/NAM/GSE211862/panel3/Myod1-few10.png) |
| 第 3 组 | Pou5f1 | [第 1,170 步](../plots/NAM/GSE211862/panel3/Pou5f1-zero.png) | [第 820 步](../plots/NAM/GSE211862/panel3/Pou5f1-few10.png) |
| 第 4 组 · Ascl1、Hnf1a、Myod1 | Ascl1 | [第 810 步](../plots/NAM/GSE211862/panel4/Ascl1-zero.png) | [第 970 步](../plots/NAM/GSE211862/panel4/Ascl1-few10.png) |
| 第 4 组 | Hnf1a | [第 790 步](../plots/NAM/GSE211862/panel4/Hnf1a-zero.png) | [第 780 步](../plots/NAM/GSE211862/panel4/Hnf1a-few10.png) |
| 第 4 组 | Myod1 | [第 820 步](../plots/NAM/GSE211862/panel4/Myod1-zero.png) | [第 490 步](../plots/NAM/GSE211862/panel4/Myod1-few10.png) |

[逐步记录（压缩 CSV）](../history.csv.gz) · [选点与记录位置清单](../runs.csv) · [对应靶点的四项测试指标](../../results/per_target.csv)
