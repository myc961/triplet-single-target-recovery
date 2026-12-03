# PerturBench LatentAdditive 的训练与验证曲线

[十种方法总览](../README.md) · [怎样判断收敛和选择检查点](../selection/README.md) · [与原方法相比改了什么](../../training/ADAPTATIONS.md)

**接入三靶任务时的改动。** 完整的三位靶点开关和真实批次进入原有潜空间加性模型。实验缺少同一个细胞处理前后的配对，因此训练时匹配同批对照，验证时固定对照配对。预测时只开启 A。

- **GSE90063**　把完整靶点开关与 7 类捕获批次送入模型。训练扰动细胞从同批训练对照中采样配对，验证时固定配对，减少比较不同轮次时的随机变化。
- **GSE211862**　读取作者标注的过表达因子和唯一批次。用同批载体细胞作起点，在潜在空间加入目标因子的表示，解码后与实测训练对照均值比较。

[查看本方法的两套数据适配与代码](../../training/ADAPTATIONS.md#perturbench-latentadditive)

## 怎样读这条曲线

将扰动与对照细胞编码后解码表达。按非目标验证细胞的高斯重建损失选点，以检验模型在留出细胞上的重建表现。

下面展示 **GSE211862 第一组三靶、Myod1、零测** 的一次实际训练。横轴为训练轮次（epoch）。选中的检查点在第 **168 轮**，当时的验证重建损失为 **1377.4450**；日志最后记录到第 **218 轮**。这次共记录了 218 个训练位置，其中 218 个位置有验证值。

![PerturBench LatentAdditive 在 GSE211862 第一组三靶 Myod1 零测下的训练目标、验证指标和选中检查点](../plots/LatentAdditive/GSE211862/panel1/Myod1-zero.png)

**这一次训练的末段表现。** 从选中点到末次记录，训练目标为 1,393.51611 → 1,391.17626，验证指标为 1,377.445 → 1,377.917。最后五次实测验证值的范围为 [1,377.846, 1,377.990]。最后五次验证重建损失在很窄范围内波动，均高于第 168 轮。较低的训练目标没有带来更好的验证重建。

## GSE90063 的 24 张图

每行对应一次还原的靶点。点选数字打开对应训练曲线，数字表示选中检查点的位置。

| 三靶组合 | 本次还原靶点 | 零测 | 少测 10% |
|---|---|---:|---:|
| 第 1 组 · Nfkb1、Stat1、Stat3 | Nfkb1 | [第 87 轮](../plots/LatentAdditive/GSE90063/panel1/Nfkb1-zero.png) | [第 78 轮](../plots/LatentAdditive/GSE90063/panel1/Nfkb1-few10.png) |
| 第 1 组 | Stat1 | [第 65 轮](../plots/LatentAdditive/GSE90063/panel1/Stat1-zero.png) | [第 69 轮](../plots/LatentAdditive/GSE90063/panel1/Stat1-few10.png) |
| 第 1 组 | Stat3 | [第 74 轮](../plots/LatentAdditive/GSE90063/panel1/Stat3-zero.png) | [第 66 轮](../plots/LatentAdditive/GSE90063/panel1/Stat3-few10.png) |
| 第 2 组 · Nfkb1、Rel、Stat1 | Nfkb1 | [第 71 轮](../plots/LatentAdditive/GSE90063/panel2/Nfkb1-zero.png) | [第 81 轮](../plots/LatentAdditive/GSE90063/panel2/Nfkb1-few10.png) |
| 第 2 组 | Rel | [第 67 轮](../plots/LatentAdditive/GSE90063/panel2/Rel-zero.png) | [第 60 轮](../plots/LatentAdditive/GSE90063/panel2/Rel-few10.png) |
| 第 2 组 | Stat1 | [第 71 轮](../plots/LatentAdditive/GSE90063/panel2/Stat1-zero.png) | [第 67 轮](../plots/LatentAdditive/GSE90063/panel2/Stat1-few10.png) |
| 第 3 组 · Nfkb1、Spi1、Stat1 | Nfkb1 | [第 73 轮](../plots/LatentAdditive/GSE90063/panel3/Nfkb1-zero.png) | [第 70 轮](../plots/LatentAdditive/GSE90063/panel3/Nfkb1-few10.png) |
| 第 3 组 | Spi1 | [第 77 轮](../plots/LatentAdditive/GSE90063/panel3/Spi1-zero.png) | [第 66 轮](../plots/LatentAdditive/GSE90063/panel3/Spi1-few10.png) |
| 第 3 组 | Stat1 | [第 80 轮](../plots/LatentAdditive/GSE90063/panel3/Stat1-zero.png) | [第 74 轮](../plots/LatentAdditive/GSE90063/panel3/Stat1-few10.png) |
| 第 4 组 · Maff、Nfkb1、Stat1 | Maff | [第 83 轮](../plots/LatentAdditive/GSE90063/panel4/Maff-zero.png) | [第 69 轮](../plots/LatentAdditive/GSE90063/panel4/Maff-few10.png) |
| 第 4 组 | Nfkb1 | [第 84 轮](../plots/LatentAdditive/GSE90063/panel4/Nfkb1-zero.png) | [第 87 轮](../plots/LatentAdditive/GSE90063/panel4/Nfkb1-few10.png) |
| 第 4 组 | Stat1 | [第 77 轮](../plots/LatentAdditive/GSE90063/panel4/Stat1-zero.png) | [第 74 轮](../plots/LatentAdditive/GSE90063/panel4/Stat1-few10.png) |

## GSE211862 的 24 张图

每行对应一次还原的靶点。点选数字打开对应训练曲线，数字表示选中检查点的位置。

| 三靶组合 | 本次还原靶点 | 零测 | 少测 10% |
|---|---|---:|---:|
| 第 1 组 · Ascl1、Myod1、Pou5f1 | Ascl1 | [第 134 轮](../plots/LatentAdditive/GSE211862/panel1/Ascl1-zero.png) | [第 106 轮](../plots/LatentAdditive/GSE211862/panel1/Ascl1-few10.png) |
| 第 1 组 | Myod1 | [第 168 轮](../plots/LatentAdditive/GSE211862/panel1/Myod1-zero.png) | [第 153 轮](../plots/LatentAdditive/GSE211862/panel1/Myod1-few10.png) |
| 第 1 组 | Pou5f1 | [第 96 轮](../plots/LatentAdditive/GSE211862/panel1/Pou5f1-zero.png) | [第 116 轮](../plots/LatentAdditive/GSE211862/panel1/Pou5f1-few10.png) |
| 第 2 组 · Ascl1、Hnf1a、Pou5f1 | Ascl1 | [第 94 轮](../plots/LatentAdditive/GSE211862/panel2/Ascl1-zero.png) | [第 87 轮](../plots/LatentAdditive/GSE211862/panel2/Ascl1-few10.png) |
| 第 2 组 | Hnf1a | [第 120 轮](../plots/LatentAdditive/GSE211862/panel2/Hnf1a-zero.png) | [第 123 轮](../plots/LatentAdditive/GSE211862/panel2/Hnf1a-few10.png) |
| 第 2 组 | Pou5f1 | [第 114 轮](../plots/LatentAdditive/GSE211862/panel2/Pou5f1-zero.png) | [第 112 轮](../plots/LatentAdditive/GSE211862/panel2/Pou5f1-few10.png) |
| 第 3 组 · Hnf1a、Myod1、Pou5f1 | Hnf1a | [第 101 轮](../plots/LatentAdditive/GSE211862/panel3/Hnf1a-zero.png) | [第 76 轮](../plots/LatentAdditive/GSE211862/panel3/Hnf1a-few10.png) |
| 第 3 组 | Myod1 | [第 116 轮](../plots/LatentAdditive/GSE211862/panel3/Myod1-zero.png) | [第 92 轮](../plots/LatentAdditive/GSE211862/panel3/Myod1-few10.png) |
| 第 3 组 | Pou5f1 | [第 96 轮](../plots/LatentAdditive/GSE211862/panel3/Pou5f1-zero.png) | [第 108 轮](../plots/LatentAdditive/GSE211862/panel3/Pou5f1-few10.png) |
| 第 4 组 · Ascl1、Hnf1a、Myod1 | Ascl1 | [第 119 轮](../plots/LatentAdditive/GSE211862/panel4/Ascl1-zero.png) | [第 110 轮](../plots/LatentAdditive/GSE211862/panel4/Ascl1-few10.png) |
| 第 4 组 | Hnf1a | [第 124 轮](../plots/LatentAdditive/GSE211862/panel4/Hnf1a-zero.png) | [第 199 轮](../plots/LatentAdditive/GSE211862/panel4/Hnf1a-few10.png) |
| 第 4 组 | Myod1 | [第 166 轮](../plots/LatentAdditive/GSE211862/panel4/Myod1-zero.png) | [第 96 轮](../plots/LatentAdditive/GSE211862/panel4/Myod1-few10.png) |

[逐步记录（压缩 CSV）](../history.csv.gz) · [选点与记录位置清单](../runs.csv) · [对应靶点的四项测试指标](../../results/per_target.csv)
