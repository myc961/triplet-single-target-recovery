# Janossy Pooling 的训练与验证曲线

[十种方法总览](../README.md) · [怎样判断收敛和选择检查点](../selection/README.md) · [与原方法相比改了什么](../../training/ADAPTATIONS.md)

**接入三靶任务时的改动。** 将算术集合例子的输入替换为靶点列表，将末层换成 2,000 维输出。训练随机打乱成员，推理枚举短组合的排列并取平均，使 A+B 与 B+A 对应同一条件。

- **GSE90063**　把 guide 靶点转换成列表，训练时打乱成员顺序。表达标签先按捕获批次扣除训练对照，再按各批的该条件细胞数合并。
- **GSE211862**　将过表达标签拆成实际因子的列表，用相对同批载体训练对照的平均变化监督。三因子组合在推理时平均 6 种排列的输出。

[查看本方法的两套数据适配与代码](../../training/ADAPTATIONS.md#janossy-pooling)

## 怎样读这条曲线

模型在训练时打乱靶点顺序，学习条件平均效应。按非目标验证条件的效应 RMSE 选点，较小的值代表较小的变化量误差。

下面展示 **GSE211862 第一组三靶、Myod1、零测** 的一次实际训练。横轴为优化步。选中的检查点在第 **2,270 步**，当时的验证效应 RMSE为 **0.1005**；日志最后记录到第 **2,370 步**。这次共记录了 238 个训练位置，其中 238 个位置有验证值。

![Janossy Pooling 在 GSE211862 第一组三靶 Myod1 零测下的训练目标、验证指标和选中检查点](../plots/JanossyPooling/GSE211862/panel1/Myod1-zero.png)

**这一次训练的末段表现。** 从选中点到末次记录，训练目标为 0.00102 → 0.00077，验证指标为 0.100546 → 0.100569。最后五次实测验证值的范围为 [0.100553, 0.100581]。末次的训练绝对误差仍更低，最后五次验证 RMSE 的范围很窄，未改善已记录的最低验证误差。

## GSE90063 的 24 张图

每行对应一次还原的靶点。点选数字打开对应训练曲线，数字表示选中检查点的位置。

| 三靶组合 | 本次还原靶点 | 零测 | 少测 10% |
|---|---|---:|---:|
| 第 1 组 · Nfkb1、Stat1、Stat3 | Nfkb1 | [第 130 步](../plots/JanossyPooling/GSE90063/panel1/Nfkb1-zero.png) | [第 130 步](../plots/JanossyPooling/GSE90063/panel1/Nfkb1-few10.png) |
| 第 1 组 | Stat1 | [第 130 步](../plots/JanossyPooling/GSE90063/panel1/Stat1-zero.png) | [第 130 步](../plots/JanossyPooling/GSE90063/panel1/Stat1-few10.png) |
| 第 1 组 | Stat3 | [第 110 步](../plots/JanossyPooling/GSE90063/panel1/Stat3-zero.png) | [第 130 步](../plots/JanossyPooling/GSE90063/panel1/Stat3-few10.png) |
| 第 2 组 · Nfkb1、Rel、Stat1 | Nfkb1 | [第 160 步](../plots/JanossyPooling/GSE90063/panel2/Nfkb1-zero.png) | [第 140 步](../plots/JanossyPooling/GSE90063/panel2/Nfkb1-few10.png) |
| 第 2 组 | Rel | [第 110 步](../plots/JanossyPooling/GSE90063/panel2/Rel-zero.png) | [第 140 步](../plots/JanossyPooling/GSE90063/panel2/Rel-few10.png) |
| 第 2 组 | Stat1 | [第 150 步](../plots/JanossyPooling/GSE90063/panel2/Stat1-zero.png) | [第 150 步](../plots/JanossyPooling/GSE90063/panel2/Stat1-few10.png) |
| 第 3 组 · Nfkb1、Spi1、Stat1 | Nfkb1 | [第 110 步](../plots/JanossyPooling/GSE90063/panel3/Nfkb1-zero.png) | [第 130 步](../plots/JanossyPooling/GSE90063/panel3/Nfkb1-few10.png) |
| 第 3 组 | Spi1 | [第 110 步](../plots/JanossyPooling/GSE90063/panel3/Spi1-zero.png) | [第 110 步](../plots/JanossyPooling/GSE90063/panel3/Spi1-few10.png) |
| 第 3 组 | Stat1 | [第 110 步](../plots/JanossyPooling/GSE90063/panel3/Stat1-zero.png) | [第 130 步](../plots/JanossyPooling/GSE90063/panel3/Stat1-few10.png) |
| 第 4 组 · Maff、Nfkb1、Stat1 | Maff | [第 120 步](../plots/JanossyPooling/GSE90063/panel4/Maff-zero.png) | [第 120 步](../plots/JanossyPooling/GSE90063/panel4/Maff-few10.png) |
| 第 4 组 | Nfkb1 | [第 130 步](../plots/JanossyPooling/GSE90063/panel4/Nfkb1-zero.png) | [第 130 步](../plots/JanossyPooling/GSE90063/panel4/Nfkb1-few10.png) |
| 第 4 组 | Stat1 | [第 120 步](../plots/JanossyPooling/GSE90063/panel4/Stat1-zero.png) | [第 130 步](../plots/JanossyPooling/GSE90063/panel4/Stat1-few10.png) |

## GSE211862 的 24 张图

每行对应一次还原的靶点。点选数字打开对应训练曲线，数字表示选中检查点的位置。

| 三靶组合 | 本次还原靶点 | 零测 | 少测 10% |
|---|---|---:|---:|
| 第 1 组 · Ascl1、Myod1、Pou5f1 | Ascl1 | [第 2,360 步](../plots/JanossyPooling/GSE211862/panel1/Ascl1-zero.png) | [第 2,690 步](../plots/JanossyPooling/GSE211862/panel1/Ascl1-few10.png) |
| 第 1 组 | Myod1 | [第 2,270 步](../plots/JanossyPooling/GSE211862/panel1/Myod1-zero.png) | [第 2,200 步](../plots/JanossyPooling/GSE211862/panel1/Myod1-few10.png) |
| 第 1 组 | Pou5f1 | [第 2,710 步](../plots/JanossyPooling/GSE211862/panel1/Pou5f1-zero.png) | [第 1,160 步](../plots/JanossyPooling/GSE211862/panel1/Pou5f1-few10.png) |
| 第 2 组 · Ascl1、Hnf1a、Pou5f1 | Ascl1 | [第 1,120 步](../plots/JanossyPooling/GSE211862/panel2/Ascl1-zero.png) | [第 1,210 步](../plots/JanossyPooling/GSE211862/panel2/Ascl1-few10.png) |
| 第 2 组 | Hnf1a | [第 1,130 步](../plots/JanossyPooling/GSE211862/panel2/Hnf1a-zero.png) | [第 1,230 步](../plots/JanossyPooling/GSE211862/panel2/Hnf1a-few10.png) |
| 第 2 组 | Pou5f1 | [第 1,060 步](../plots/JanossyPooling/GSE211862/panel2/Pou5f1-zero.png) | [第 1,390 步](../plots/JanossyPooling/GSE211862/panel2/Pou5f1-few10.png) |
| 第 3 组 · Hnf1a、Myod1、Pou5f1 | Hnf1a | [第 1,230 步](../plots/JanossyPooling/GSE211862/panel3/Hnf1a-zero.png) | [第 1,370 步](../plots/JanossyPooling/GSE211862/panel3/Hnf1a-few10.png) |
| 第 3 组 | Myod1 | [第 1,370 步](../plots/JanossyPooling/GSE211862/panel3/Myod1-zero.png) | [第 1,290 步](../plots/JanossyPooling/GSE211862/panel3/Myod1-few10.png) |
| 第 3 组 | Pou5f1 | [第 1,160 步](../plots/JanossyPooling/GSE211862/panel3/Pou5f1-zero.png) | [第 1,210 步](../plots/JanossyPooling/GSE211862/panel3/Pou5f1-few10.png) |
| 第 4 组 · Ascl1、Hnf1a、Myod1 | Ascl1 | [第 3,060 步](../plots/JanossyPooling/GSE211862/panel4/Ascl1-zero.png) | [第 3,050 步](../plots/JanossyPooling/GSE211862/panel4/Ascl1-few10.png) |
| 第 4 组 | Hnf1a | [第 2,200 步](../plots/JanossyPooling/GSE211862/panel4/Hnf1a-zero.png) | [第 2,640 步](../plots/JanossyPooling/GSE211862/panel4/Hnf1a-few10.png) |
| 第 4 组 | Myod1 | [第 2,700 步](../plots/JanossyPooling/GSE211862/panel4/Myod1-zero.png) | [第 2,960 步](../plots/JanossyPooling/GSE211862/panel4/Myod1-few10.png) |

[逐步记录（压缩 CSV）](../history.csv.gz) · [选点与记录位置清单](../runs.csv) · [对应靶点的四项测试指标](../../results/per_target.csv)
