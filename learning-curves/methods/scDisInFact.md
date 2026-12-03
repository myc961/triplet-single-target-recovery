# scDisInFact 的训练与验证曲线

[十种方法总览](../README.md) · [怎样判断收敛和选择检查点](../selection/README.md) · [与原方法相比改了什么](../../training/ADAPTATIONS.md)

**接入三靶任务时的改动。** 为 A、B、C 各设一个开关，把批次单独编码。保留作者的两阶段训练，预测时给同一批训练对照细胞切换 A 的开关，用两次预测的平均差表示 A 的效应。

- **GSE90063**　将每个靶点是否受扰动作为独立条件，另设 7 个捕获批次。推理时保留训练对照原来的批次，只切换目标开关。
- **GSE211862**　将三个过表达因子分别编码为开或关，批次只有一个水平。在同批载体训练对照上比较只开目标与全部关闭的输出。

[查看本方法的两套数据适配与代码](../../training/ADAPTATIONS.md#scdisinfact)

## 怎样读这条曲线

训练损失汇总公共状态和扰动状态两段优化中的目标。选点看非目标验证细胞的负二项重建损失，检查留出计数的拟合情况。

下面展示 **GSE211862 第一组三靶、Myod1、零测** 的一次实际训练。横轴为优化步。选中的检查点在第 **15,402 步**，当时的验证负二项重建损失为 **1.3539**；日志最后记录到第 **16,490 步**。这次共记录了 485 个训练位置，其中 485 个位置有验证值。

![scDisInFact 在 GSE211862 第一组三靶 Myod1 零测下的训练目标、验证指标和选中检查点](../plots/scDisInFact/GSE211862/panel1/Myod1-zero.png)

**这一次训练的末段表现。** 从选中点到末次记录，训练目标为 1.54133 → 1.55688，验证指标为 1.353907 → 1.354299。最后五次实测验证值的范围为 [1.354074, 1.354389]。验证重建在选点和末次之间差异很小，末段至少五次验证也都接近这一量级。

## GSE90063 的 24 张图

每行对应一次还原的靶点。点选数字打开对应训练曲线，数字表示选中检查点的位置。

| 三靶组合 | 本次还原靶点 | 零测 | 少测 10% |
|---|---|---:|---:|
| 第 1 组 · Nfkb1、Stat1、Stat3 | Nfkb1 | [第 5,856 步](../plots/scDisInFact/GSE90063/panel1/Nfkb1-zero.png) | [第 6,976 步](../plots/scDisInFact/GSE90063/panel1/Nfkb1-few10.png) |
| 第 1 组 | Stat1 | [第 5,488 步](../plots/scDisInFact/GSE90063/panel1/Stat1-zero.png) | [第 5,248 步](../plots/scDisInFact/GSE90063/panel1/Stat1-few10.png) |
| 第 1 组 | Stat3 | [第 8,864 步](../plots/scDisInFact/GSE90063/panel1/Stat3-zero.png) | [第 7,240 步](../plots/scDisInFact/GSE90063/panel1/Stat3-few10.png) |
| 第 2 组 · Nfkb1、Rel、Stat1 | Nfkb1 | [第 1,318 步](../plots/scDisInFact/GSE90063/panel2/Nfkb1-zero.png) | [第 1,600 步](../plots/scDisInFact/GSE90063/panel2/Nfkb1-few10.png) |
| 第 2 组 | Rel | [第 1,044 步](../plots/scDisInFact/GSE90063/panel2/Rel-zero.png) | [第 1,070 步](../plots/scDisInFact/GSE90063/panel2/Rel-few10.png) |
| 第 2 组 | Stat1 | [第 1,244 步](../plots/scDisInFact/GSE90063/panel2/Stat1-zero.png) | [第 1,068 步](../plots/scDisInFact/GSE90063/panel2/Stat1-few10.png) |
| 第 3 组 · Nfkb1、Spi1、Stat1 | Nfkb1 | [第 1,018 步](../plots/scDisInFact/GSE90063/panel3/Nfkb1-zero.png) | [第 1,664 步](../plots/scDisInFact/GSE90063/panel3/Nfkb1-few10.png) |
| 第 3 组 | Spi1 | [第 1,260 步](../plots/scDisInFact/GSE90063/panel3/Spi1-zero.png) | [第 1,068 步](../plots/scDisInFact/GSE90063/panel3/Spi1-few10.png) |
| 第 3 组 | Stat1 | [第 894 步](../plots/scDisInFact/GSE90063/panel3/Stat1-zero.png) | [第 1,806 步](../plots/scDisInFact/GSE90063/panel3/Stat1-few10.png) |
| 第 4 组 · Maff、Nfkb1、Stat1 | Maff | [第 1,574 步](../plots/scDisInFact/GSE90063/panel4/Maff-zero.png) | [第 1,446 步](../plots/scDisInFact/GSE90063/panel4/Maff-few10.png) |
| 第 4 组 | Nfkb1 | [第 1,434 步](../plots/scDisInFact/GSE90063/panel4/Nfkb1-zero.png) | [第 1,904 步](../plots/scDisInFact/GSE90063/panel4/Nfkb1-few10.png) |
| 第 4 组 | Stat1 | [第 1,568 步](../plots/scDisInFact/GSE90063/panel4/Stat1-zero.png) | [第 1,574 步](../plots/scDisInFact/GSE90063/panel4/Stat1-few10.png) |

## GSE211862 的 24 张图

每行对应一次还原的靶点。点选数字打开对应训练曲线，数字表示选中检查点的位置。

| 三靶组合 | 本次还原靶点 | 零测 | 少测 10% |
|---|---|---:|---:|
| 第 1 组 · Ascl1、Myod1、Pou5f1 | Ascl1 | [第 13,566 步](../plots/scDisInFact/GSE211862/panel1/Ascl1-zero.png) | [第 5,094 步](../plots/scDisInFact/GSE211862/panel1/Ascl1-few10.png) |
| 第 1 组 | Myod1 | [第 15,402 步](../plots/scDisInFact/GSE211862/panel1/Myod1-zero.png) | [第 4,632 步](../plots/scDisInFact/GSE211862/panel1/Myod1-few10.png) |
| 第 1 组 | Pou5f1 | [第 10,336 步](../plots/scDisInFact/GSE211862/panel1/Pou5f1-zero.png) | [第 4,140 步](../plots/scDisInFact/GSE211862/panel1/Pou5f1-few10.png) |
| 第 2 组 · Ascl1、Hnf1a、Pou5f1 | Ascl1 | [第 12,992 步](../plots/scDisInFact/GSE211862/panel2/Ascl1-zero.png) | [第 5,178 步](../plots/scDisInFact/GSE211862/panel2/Ascl1-few10.png) |
| 第 2 组 | Hnf1a | [第 12,000 步](../plots/scDisInFact/GSE211862/panel2/Hnf1a-zero.png) | [第 4,854 步](../plots/scDisInFact/GSE211862/panel2/Hnf1a-few10.png) |
| 第 2 组 | Pou5f1 | [第 12,320 步](../plots/scDisInFact/GSE211862/panel2/Pou5f1-zero.png) | [第 5,220 步](../plots/scDisInFact/GSE211862/panel2/Pou5f1-few10.png) |
| 第 3 组 · Hnf1a、Myod1、Pou5f1 | Hnf1a | [第 10,360 步](../plots/scDisInFact/GSE211862/panel3/Hnf1a-zero.png) | [第 5,010 步](../plots/scDisInFact/GSE211862/panel3/Hnf1a-few10.png) |
| 第 3 组 | Myod1 | [第 14,280 步](../plots/scDisInFact/GSE211862/panel3/Myod1-zero.png) | [第 4,836 步](../plots/scDisInFact/GSE211862/panel3/Myod1-few10.png) |
| 第 3 组 | Pou5f1 | [第 12,208 步](../plots/scDisInFact/GSE211862/panel3/Pou5f1-zero.png) | [第 4,920 步](../plots/scDisInFact/GSE211862/panel3/Pou5f1-few10.png) |
| 第 4 组 · Ascl1、Hnf1a、Myod1 | Ascl1 | [第 11,284 步](../plots/scDisInFact/GSE211862/panel4/Ascl1-zero.png) | [第 4,776 步](../plots/scDisInFact/GSE211862/panel4/Ascl1-few10.png) |
| 第 4 组 | Hnf1a | [第 9,968 步](../plots/scDisInFact/GSE211862/panel4/Hnf1a-zero.png) | [第 5,184 步](../plots/scDisInFact/GSE211862/panel4/Hnf1a-few10.png) |
| 第 4 组 | Myod1 | [第 10,360 步](../plots/scDisInFact/GSE211862/panel4/Myod1-zero.png) | [第 4,206 步](../plots/scDisInFact/GSE211862/panel4/Myod1-few10.png) |

[逐步记录（压缩 CSV）](../history.csv.gz) · [选点与记录位置清单](../runs.csv) · [对应靶点的四项测试指标](../../results/per_target.csv)
