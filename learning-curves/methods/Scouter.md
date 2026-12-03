# Scouter 的训练与验证曲线

[十种方法总览](../README.md) · [怎样判断收敛和选择检查点](../selection/README.md) · [与原方法相比改了什么](../../training/ADAPTATIONS.md)

**接入三靶任务时的改动。** 把每个真实靶点分别编码为 ID，短组合补齐，接入人类同源基因的 GenePT 向量。同批次匹配对照，按训练数据确定参加损失计算的基因；预测时只提交 A 的靶点列表。

- **GSE90063**　用靶点 ID 和对应同源基因向量表示组合，短组合补齐。每个扰动细胞在本捕获批次内配对对照，训练损失用的基因掩码从训练细胞确定。
- **GSE211862**　把作者记录的过表达因子分别作为 ID 输入，报告载体对照对应空靶点列表。预测时保留目标因子的 ID，与同一批载体训练对照一起送入模型。

[查看本方法的两套数据适配与代码](../../training/ADAPTATIONS.md#scouter)

## 怎样读这条曲线

用留出条件上的损失判断方向敏感的表达预测是否改善。与已选模型相比，验证损失需要降低超过 0.001 才更新检查点。

下面展示 **GSE211862 第一组三靶、Myod1、零测** 的一次实际训练。横轴为训练轮次（epoch）。选中的检查点在第 **7 轮**，当时的验证损失为 **2.0338**；日志最后记录到第 **12 轮**。这次共记录了 12 个训练位置，其中 12 个位置有验证值。

![Scouter 在 GSE211862 第一组三靶 Myod1 零测下的训练目标、验证指标和选中检查点](../plots/Scouter/GSE211862/panel1/Myod1-zero.png)

**这一次训练的末段表现。** 从选中点到末次记录，训练目标为 1.27803 → 1.15145，验证指标为 2.034 → 2.248。最后五次实测验证值的范围为 [2.159, 2.449]。训练目标继续下降，验证损失末段上下波动。第 7 轮之后没有达到规则要求的新改善；这一折的末段不能称为平稳。

## GSE90063 的 24 张图

每行对应一次还原的靶点。点选数字打开对应训练曲线，数字表示选中检查点的位置。

| 三靶组合 | 本次还原靶点 | 零测 | 少测 10% |
|---|---|---:|---:|
| 第 1 组 · Nfkb1、Stat1、Stat3 | Nfkb1 | [第 9 轮](../plots/Scouter/GSE90063/panel1/Nfkb1-zero.png) | [第 13 轮](../plots/Scouter/GSE90063/panel1/Nfkb1-few10.png) |
| 第 1 组 | Stat1 | [第 22 轮](../plots/Scouter/GSE90063/panel1/Stat1-zero.png) | [第 15 轮](../plots/Scouter/GSE90063/panel1/Stat1-few10.png) |
| 第 1 组 | Stat3 | [第 16 轮](../plots/Scouter/GSE90063/panel1/Stat3-zero.png) | [第 8 轮](../plots/Scouter/GSE90063/panel1/Stat3-few10.png) |
| 第 2 组 · Nfkb1、Rel、Stat1 | Nfkb1 | [第 12 轮](../plots/Scouter/GSE90063/panel2/Nfkb1-zero.png) | [第 21 轮](../plots/Scouter/GSE90063/panel2/Nfkb1-few10.png) |
| 第 2 组 | Rel | [第 15 轮](../plots/Scouter/GSE90063/panel2/Rel-zero.png) | [第 23 轮](../plots/Scouter/GSE90063/panel2/Rel-few10.png) |
| 第 2 组 | Stat1 | [第 18 轮](../plots/Scouter/GSE90063/panel2/Stat1-zero.png) | [第 23 轮](../plots/Scouter/GSE90063/panel2/Stat1-few10.png) |
| 第 3 组 · Nfkb1、Spi1、Stat1 | Nfkb1 | [第 18 轮](../plots/Scouter/GSE90063/panel3/Nfkb1-zero.png) | [第 11 轮](../plots/Scouter/GSE90063/panel3/Nfkb1-few10.png) |
| 第 3 组 | Spi1 | [第 16 轮](../plots/Scouter/GSE90063/panel3/Spi1-zero.png) | [第 18 轮](../plots/Scouter/GSE90063/panel3/Spi1-few10.png) |
| 第 3 组 | Stat1 | [第 20 轮](../plots/Scouter/GSE90063/panel3/Stat1-zero.png) | [第 13 轮](../plots/Scouter/GSE90063/panel3/Stat1-few10.png) |
| 第 4 组 · Maff、Nfkb1、Stat1 | Maff | [第 25 轮](../plots/Scouter/GSE90063/panel4/Maff-zero.png) | [第 17 轮](../plots/Scouter/GSE90063/panel4/Maff-few10.png) |
| 第 4 组 | Nfkb1 | [第 18 轮](../plots/Scouter/GSE90063/panel4/Nfkb1-zero.png) | [第 15 轮](../plots/Scouter/GSE90063/panel4/Nfkb1-few10.png) |
| 第 4 组 | Stat1 | [第 17 轮](../plots/Scouter/GSE90063/panel4/Stat1-zero.png) | [第 12 轮](../plots/Scouter/GSE90063/panel4/Stat1-few10.png) |

## GSE211862 的 24 张图

每行对应一次还原的靶点。点选数字打开对应训练曲线，数字表示选中检查点的位置。

| 三靶组合 | 本次还原靶点 | 零测 | 少测 10% |
|---|---|---:|---:|
| 第 1 组 · Ascl1、Myod1、Pou5f1 | Ascl1 | [第 13 轮](../plots/Scouter/GSE211862/panel1/Ascl1-zero.png) | [第 7 轮](../plots/Scouter/GSE211862/panel1/Ascl1-few10.png) |
| 第 1 组 | Myod1 | [第 7 轮](../plots/Scouter/GSE211862/panel1/Myod1-zero.png) | [第 6 轮](../plots/Scouter/GSE211862/panel1/Myod1-few10.png) |
| 第 1 组 | Pou5f1 | [第 3 轮](../plots/Scouter/GSE211862/panel1/Pou5f1-zero.png) | [第 6 轮](../plots/Scouter/GSE211862/panel1/Pou5f1-few10.png) |
| 第 2 组 · Ascl1、Hnf1a、Pou5f1 | Ascl1 | [第 11 轮](../plots/Scouter/GSE211862/panel2/Ascl1-zero.png) | [第 9 轮](../plots/Scouter/GSE211862/panel2/Ascl1-few10.png) |
| 第 2 组 | Hnf1a | [第 7 轮](../plots/Scouter/GSE211862/panel2/Hnf1a-zero.png) | [第 7 轮](../plots/Scouter/GSE211862/panel2/Hnf1a-few10.png) |
| 第 2 组 | Pou5f1 | [第 8 轮](../plots/Scouter/GSE211862/panel2/Pou5f1-zero.png) | [第 8 轮](../plots/Scouter/GSE211862/panel2/Pou5f1-few10.png) |
| 第 3 组 · Hnf1a、Myod1、Pou5f1 | Hnf1a | [第 11 轮](../plots/Scouter/GSE211862/panel3/Hnf1a-zero.png) | [第 9 轮](../plots/Scouter/GSE211862/panel3/Hnf1a-few10.png) |
| 第 3 组 | Myod1 | [第 6 轮](../plots/Scouter/GSE211862/panel3/Myod1-zero.png) | [第 6 轮](../plots/Scouter/GSE211862/panel3/Myod1-few10.png) |
| 第 3 组 | Pou5f1 | [第 3 轮](../plots/Scouter/GSE211862/panel3/Pou5f1-zero.png) | [第 6 轮](../plots/Scouter/GSE211862/panel3/Pou5f1-few10.png) |
| 第 4 组 · Ascl1、Hnf1a、Myod1 | Ascl1 | [第 5 轮](../plots/Scouter/GSE211862/panel4/Ascl1-zero.png) | [第 12 轮](../plots/Scouter/GSE211862/panel4/Ascl1-few10.png) |
| 第 4 组 | Hnf1a | [第 3 轮](../plots/Scouter/GSE211862/panel4/Hnf1a-zero.png) | [第 8 轮](../plots/Scouter/GSE211862/panel4/Hnf1a-few10.png) |
| 第 4 组 | Myod1 | [第 5 轮](../plots/Scouter/GSE211862/panel4/Myod1-zero.png) | [第 10 轮](../plots/Scouter/GSE211862/panel4/Myod1-few10.png) |

[逐步记录（压缩 CSV）](../history.csv.gz) · [选点与记录位置清单](../runs.csv) · [对应靶点的四项测试指标](../../results/per_target.csv)
