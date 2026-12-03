# CellCap 的训练与验证曲线

[十种方法总览](../README.md) · [怎样判断收敛和选择检查点](../selection/README.md) · [与原方法相比改了什么](../../training/ADAPTATIONS.md)

**接入三靶任务时的改动。** 把真实三靶开关、原始计数和捕获批次送入作者的 50 个响应程序。为了比较 A 和对照，使用同批训练对照及配套抽样，比较生成后的两组平均表达。

- **GSE90063**　三个靶点用三个开关，7 个捕获批次另用独热编码。用相同批次的训练对照，在只开目标和全关两种条件下生成表达。
- **GSE211862**　按作者过表达标签设置三个开关，报告载体对照全关。单批数据只需要一列恒定的批次输入。

[查看本方法的两套数据适配与代码](../../training/ADAPTATIONS.md#cellcap)

## 怎样读这条曲线

训练目标含表达重建及其他约束。按留出细胞的重建项选点，考察模型能否还原这些细胞的表达计数。

下面展示 **GSE211862 第一组三靶、Myod1、零测** 的一次实际训练。横轴为优化步。选中的检查点在第 **9,262 步**，当时的验证重建损失为 **2727.8946**；日志最后记录到第 **9,702 步**。这次共记录了 441 个训练位置，其中 441 个位置有验证值。

![CellCap 在 GSE211862 第一组三靶 Myod1 零测下的训练目标、验证指标和选中检查点](../plots/CellCap/GSE211862/panel1/Myod1-zero.png)

**这一次训练的末段表现。** 从选中点到末次记录，训练目标为 5,657.68898 → 5,654.39849，验证指标为 2,727.895 → 2,733.484。最后五次实测验证值的范围为 [2,728.677, 2,734.496]。选择时看验证重建项。末次训练目标略降，验证重建略有回升。两个量包含的损失项不同。

## GSE90063 的 24 张图

每行对应一次还原的靶点。点选数字打开对应训练曲线，数字表示选中检查点的位置。

| 三靶组合 | 本次还原靶点 | 零测 | 少测 10% |
|---|---|---:|---:|
| 第 1 组 · Nfkb1、Stat1、Stat3 | Nfkb1 | [第 14,700 步](../plots/CellCap/GSE90063/panel1/Nfkb1-zero.png) | [第 13,440 步](../plots/CellCap/GSE90063/panel1/Nfkb1-few10.png) |
| 第 1 组 | Stat1 | [第 16,530 步](../plots/CellCap/GSE90063/panel1/Stat1-zero.png) | [第 15,562 步](../plots/CellCap/GSE90063/panel1/Stat1-few10.png) |
| 第 1 组 | Stat3 | [第 16,870 步](../plots/CellCap/GSE90063/panel1/Stat3-zero.png) | [第 17,856 步](../plots/CellCap/GSE90063/panel1/Stat3-few10.png) |
| 第 2 组 · Nfkb1、Rel、Stat1 | Nfkb1 | [第 10,612 步](../plots/CellCap/GSE90063/panel2/Nfkb1-zero.png) | [第 15,090 步](../plots/CellCap/GSE90063/panel2/Nfkb1-few10.png) |
| 第 2 组 | Rel | [第 11,319 步](../plots/CellCap/GSE90063/panel2/Rel-zero.png) | [第 15,742 步](../plots/CellCap/GSE90063/panel2/Rel-few10.png) |
| 第 2 组 | Stat1 | [第 12,600 步](../plots/CellCap/GSE90063/panel2/Stat1-zero.png) | [第 12,214 步](../plots/CellCap/GSE90063/panel2/Stat1-few10.png) |
| 第 3 组 · Nfkb1、Spi1、Stat1 | Nfkb1 | [第 13,520 步](../plots/CellCap/GSE90063/panel3/Nfkb1-zero.png) | [第 11,961 步](../plots/CellCap/GSE90063/panel3/Nfkb1-few10.png) |
| 第 3 组 | Spi1 | [第 14,619 步](../plots/CellCap/GSE90063/panel3/Spi1-zero.png) | [第 16,203 步](../plots/CellCap/GSE90063/panel3/Spi1-few10.png) |
| 第 3 组 | Stat1 | [第 13,230 步](../plots/CellCap/GSE90063/panel3/Stat1-zero.png) | [第 13,552 步](../plots/CellCap/GSE90063/panel3/Stat1-few10.png) |
| 第 4 组 · Maff、Nfkb1、Stat1 | Maff | [第 15,180 步](../plots/CellCap/GSE90063/panel4/Maff-zero.png) | [第 16,698 步](../plots/CellCap/GSE90063/panel4/Maff-few10.png) |
| 第 4 组 | Nfkb1 | [第 11,856 步](../plots/CellCap/GSE90063/panel4/Nfkb1-zero.png) | [第 13,400 步](../plots/CellCap/GSE90063/panel4/Nfkb1-few10.png) |
| 第 4 组 | Stat1 | [第 10,450 步](../plots/CellCap/GSE90063/panel4/Stat1-zero.png) | [第 12,454 步](../plots/CellCap/GSE90063/panel4/Stat1-few10.png) |

## GSE211862 的 24 张图

每行对应一次还原的靶点。点选数字打开对应训练曲线，数字表示选中检查点的位置。

| 三靶组合 | 本次还原靶点 | 零测 | 少测 10% |
|---|---|---:|---:|
| 第 1 组 · Ascl1、Myod1、Pou5f1 | Ascl1 | [第 7,392 步](../plots/CellCap/GSE211862/panel1/Ascl1-zero.png) | [第 9,790 步](../plots/CellCap/GSE211862/panel1/Ascl1-few10.png) |
| 第 1 组 | Myod1 | [第 9,262 步](../plots/CellCap/GSE211862/panel1/Myod1-zero.png) | [第 9,568 步](../plots/CellCap/GSE211862/panel1/Myod1-few10.png) |
| 第 1 组 | Pou5f1 | [第 8,379 步](../plots/CellCap/GSE211862/panel1/Pou5f1-zero.png) | [第 8,624 步](../plots/CellCap/GSE211862/panel1/Pou5f1-few10.png) |
| 第 2 组 · Ascl1、Hnf1a、Pou5f1 | Ascl1 | [第 8,904 步](../plots/CellCap/GSE211862/panel2/Ascl1-zero.png) | [第 8,820 步](../plots/CellCap/GSE211862/panel2/Ascl1-few10.png) |
| 第 2 组 | Hnf1a | [第 8,085 步](../plots/CellCap/GSE211862/panel2/Hnf1a-zero.png) | [第 10,670 步](../plots/CellCap/GSE211862/panel2/Hnf1a-few10.png) |
| 第 2 组 | Pou5f1 | [第 11,592 步](../plots/CellCap/GSE211862/panel2/Pou5f1-zero.png) | [第 10,416 步](../plots/CellCap/GSE211862/panel2/Pou5f1-few10.png) |
| 第 3 组 · Hnf1a、Myod1、Pou5f1 | Hnf1a | [第 6,867 步](../plots/CellCap/GSE211862/panel3/Hnf1a-zero.png) | [第 8,358 步](../plots/CellCap/GSE211862/panel3/Hnf1a-few10.png) |
| 第 3 组 | Myod1 | [第 6,552 步](../plots/CellCap/GSE211862/panel3/Myod1-zero.png) | [第 8,505 步](../plots/CellCap/GSE211862/panel3/Myod1-few10.png) |
| 第 3 组 | Pou5f1 | [第 6,700 步](../plots/CellCap/GSE211862/panel3/Pou5f1-zero.png) | [第 7,820 步](../plots/CellCap/GSE211862/panel3/Pou5f1-few10.png) |
| 第 4 组 · Ascl1、Hnf1a、Myod1 | Ascl1 | [第 8,208 步](../plots/CellCap/GSE211862/panel4/Ascl1-zero.png) | [第 7,106 步](../plots/CellCap/GSE211862/panel4/Ascl1-few10.png) |
| 第 4 组 | Hnf1a | [第 9,006 步](../plots/CellCap/GSE211862/panel4/Hnf1a-zero.png) | [第 7,277 步](../plots/CellCap/GSE211862/panel4/Hnf1a-few10.png) |
| 第 4 组 | Myod1 | [第 9,139 步](../plots/CellCap/GSE211862/panel4/Myod1-zero.png) | [第 10,720 步](../plots/CellCap/GSE211862/panel4/Myod1-few10.png) |

[逐步记录（压缩 CSV）](../history.csv.gz) · [选点与记录位置清单](../runs.csv) · [对应靶点的四项测试指标](../../results/per_target.csv)
