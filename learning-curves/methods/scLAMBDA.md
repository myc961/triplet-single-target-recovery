# scLAMBDA 的训练与验证曲线

[十种方法总览](../README.md) · [怎样判断收敛和选择检查点](../selection/README.md) · [与原方法相比改了什么](../../training/ADAPTATIONS.md)

**接入三靶任务时的改动。** 取小鼠靶点的人类同源基因语义向量。训练组合用全部成员向量之和，查询 A 时只用 A 的向量。保留作者的重建和互信息损失，并在可见条件上用效应 Pearson 选点。

- **GSE90063**　把 guide 对应的小鼠靶点映射至人类同源基因的 GenePT 向量。先用训练对照均值中心化表达，在验证和推理时按捕获批次匹配对照。
- **GSE211862**　按每个细胞实测的过表达因子相加语义向量，Oct4 统一为基因名 Pou5f1。预测单因子时，用它自己的向量和同批载体训练对照。

[查看本方法的两套数据适配与代码](../../training/ADAPTATIONS.md#sclambda)

## 怎样读这条曲线

选点直接看非目标验证条件下的扰动效应 Pearson，检查预测与实测的基因变化趋势是否一致。每 10 轮安排一次验证。

下面展示 **GSE211862 第一组三靶、Myod1、零测** 的一次实际训练。横轴为训练轮次（epoch）。选中的检查点在第 **340 轮**，当时的验证效应 Pearson为 **0.8610**；日志最后记录到第 **390 轮**。这次共记录了 390 个训练位置，其中 39 个位置有验证值。

![scLAMBDA 在 GSE211862 第一组三靶 Myod1 零测下的训练目标、验证指标和选中检查点](../plots/scLAMBDA/GSE211862/panel1/Myod1-zero.png)

**这一次训练的末段表现。** 从选中点到末次记录，训练目标为 642.55494 → 643.15784，验证指标为 0.860997386 → 0.860997386。最后五次实测验证值的范围为 [0.860997386, 0.860997386]。后五次验证 Pearson 落在极窄范围，选中值与末值之差约 5.2×10⁻¹⁰。这一折验证曲线呈平台，两轮权重的测试分数仍需分别评分才能比较。

## GSE90063 的 24 张图

每行对应一次还原的靶点。点选数字打开对应训练曲线，数字表示选中检查点的位置。

| 三靶组合 | 本次还原靶点 | 零测 | 少测 10% |
|---|---|---:|---:|
| 第 1 组 · Nfkb1、Stat1、Stat3 | Nfkb1 | [第 210 轮](../plots/scLAMBDA/GSE90063/panel1/Nfkb1-zero.png) | [第 170 轮](../plots/scLAMBDA/GSE90063/panel1/Nfkb1-few10.png) |
| 第 1 组 | Stat1 | [第 70 轮](../plots/scLAMBDA/GSE90063/panel1/Stat1-zero.png) | [第 70 轮](../plots/scLAMBDA/GSE90063/panel1/Stat1-few10.png) |
| 第 1 组 | Stat3 | [第 140 轮](../plots/scLAMBDA/GSE90063/panel1/Stat3-zero.png) | [第 90 轮](../plots/scLAMBDA/GSE90063/panel1/Stat3-few10.png) |
| 第 2 组 · Nfkb1、Rel、Stat1 | Nfkb1 | [第 70 轮](../plots/scLAMBDA/GSE90063/panel2/Nfkb1-zero.png) | [第 50 轮](../plots/scLAMBDA/GSE90063/panel2/Nfkb1-few10.png) |
| 第 2 组 | Rel | [第 30 轮](../plots/scLAMBDA/GSE90063/panel2/Rel-zero.png) | [第 60 轮](../plots/scLAMBDA/GSE90063/panel2/Rel-few10.png) |
| 第 2 组 | Stat1 | [第 50 轮](../plots/scLAMBDA/GSE90063/panel2/Stat1-zero.png) | [第 40 轮](../plots/scLAMBDA/GSE90063/panel2/Stat1-few10.png) |
| 第 3 组 · Nfkb1、Spi1、Stat1 | Nfkb1 | [第 50 轮](../plots/scLAMBDA/GSE90063/panel3/Nfkb1-zero.png) | [第 40 轮](../plots/scLAMBDA/GSE90063/panel3/Nfkb1-few10.png) |
| 第 3 组 | Spi1 | [第 60 轮](../plots/scLAMBDA/GSE90063/panel3/Spi1-zero.png) | [第 40 轮](../plots/scLAMBDA/GSE90063/panel3/Spi1-few10.png) |
| 第 3 组 | Stat1 | [第 40 轮](../plots/scLAMBDA/GSE90063/panel3/Stat1-zero.png) | [第 120 轮](../plots/scLAMBDA/GSE90063/panel3/Stat1-few10.png) |
| 第 4 组 · Maff、Nfkb1、Stat1 | Maff | [第 70 轮](../plots/scLAMBDA/GSE90063/panel4/Maff-zero.png) | [第 120 轮](../plots/scLAMBDA/GSE90063/panel4/Maff-few10.png) |
| 第 4 组 | Nfkb1 | [第 90 轮](../plots/scLAMBDA/GSE90063/panel4/Nfkb1-zero.png) | [第 50 轮](../plots/scLAMBDA/GSE90063/panel4/Nfkb1-few10.png) |
| 第 4 组 | Stat1 | [第 50 轮](../plots/scLAMBDA/GSE90063/panel4/Stat1-zero.png) | [第 70 轮](../plots/scLAMBDA/GSE90063/panel4/Stat1-few10.png) |

## GSE211862 的 24 张图

每行对应一次还原的靶点。点选数字打开对应训练曲线，数字表示选中检查点的位置。

| 三靶组合 | 本次还原靶点 | 零测 | 少测 10% |
|---|---|---:|---:|
| 第 1 组 · Ascl1、Myod1、Pou5f1 | Ascl1 | [第 90 轮](../plots/scLAMBDA/GSE211862/panel1/Ascl1-zero.png) | [第 220 轮](../plots/scLAMBDA/GSE211862/panel1/Ascl1-few10.png) |
| 第 1 组 | Myod1 | [第 340 轮](../plots/scLAMBDA/GSE211862/panel1/Myod1-zero.png) | [第 60 轮](../plots/scLAMBDA/GSE211862/panel1/Myod1-few10.png) |
| 第 1 组 | Pou5f1 | [第 50 轮](../plots/scLAMBDA/GSE211862/panel1/Pou5f1-zero.png) | [第 160 轮](../plots/scLAMBDA/GSE211862/panel1/Pou5f1-few10.png) |
| 第 2 组 · Ascl1、Hnf1a、Pou5f1 | Ascl1 | [第 110 轮](../plots/scLAMBDA/GSE211862/panel2/Ascl1-zero.png) | [第 120 轮](../plots/scLAMBDA/GSE211862/panel2/Ascl1-few10.png) |
| 第 2 组 | Hnf1a | [第 60 轮](../plots/scLAMBDA/GSE211862/panel2/Hnf1a-zero.png) | [第 40 轮](../plots/scLAMBDA/GSE211862/panel2/Hnf1a-few10.png) |
| 第 2 组 | Pou5f1 | [第 160 轮](../plots/scLAMBDA/GSE211862/panel2/Pou5f1-zero.png) | [第 250 轮](../plots/scLAMBDA/GSE211862/panel2/Pou5f1-few10.png) |
| 第 3 组 · Hnf1a、Myod1、Pou5f1 | Hnf1a | [第 180 轮](../plots/scLAMBDA/GSE211862/panel3/Hnf1a-zero.png) | [第 350 轮](../plots/scLAMBDA/GSE211862/panel3/Hnf1a-few10.png) |
| 第 3 组 | Myod1 | [第 110 轮](../plots/scLAMBDA/GSE211862/panel3/Myod1-zero.png) | [第 240 轮](../plots/scLAMBDA/GSE211862/panel3/Myod1-few10.png) |
| 第 3 组 | Pou5f1 | [第 40 轮](../plots/scLAMBDA/GSE211862/panel3/Pou5f1-zero.png) | [第 310 轮](../plots/scLAMBDA/GSE211862/panel3/Pou5f1-few10.png) |
| 第 4 组 · Ascl1、Hnf1a、Myod1 | Ascl1 | [第 320 轮](../plots/scLAMBDA/GSE211862/panel4/Ascl1-zero.png) | [第 390 轮](../plots/scLAMBDA/GSE211862/panel4/Ascl1-few10.png) |
| 第 4 组 | Hnf1a | [第 310 轮](../plots/scLAMBDA/GSE211862/panel4/Hnf1a-zero.png) | [第 310 轮](../plots/scLAMBDA/GSE211862/panel4/Hnf1a-few10.png) |
| 第 4 组 | Myod1 | [第 360 轮](../plots/scLAMBDA/GSE211862/panel4/Myod1-zero.png) | [第 70 轮](../plots/scLAMBDA/GSE211862/panel4/Myod1-few10.png) |

[逐步记录（压缩 CSV）](../history.csv.gz) · [选点与记录位置清单](../runs.csv) · [对应靶点的四项测试指标](../../results/per_target.csv)
