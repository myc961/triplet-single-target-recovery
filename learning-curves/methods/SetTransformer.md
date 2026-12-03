# Set Transformer 的训练与验证曲线

[十种方法总览](../README.md) · [怎样判断收敛和选择检查点](../selection/README.md) · [与原方法相比改了什么](../../training/ADAPTATIONS.md)

**接入三靶任务时的改动。** 把集合元素换成靶点 ID，用作者的集合注意力模块预测 2,000 个基因的条件平均效应。训练标签来自同批对照校正后的组均值，单靶读数取单元素集合与对照标记的输出差。

- **GSE90063**　输入每种组合的完整靶点集合。构造训练标签时先在各捕获批次扣除同批训练对照均值，再按该条件在各批的细胞数合并。
- **GSE211862**　将实际过表达因子编码成无序集合，训练标签取该组合相对同批载体训练对照的 2,000 基因平均变化。

[查看本方法的两套数据适配与代码](../../training/ADAPTATIONS.md#set-transformer)

## 怎样读这条曲线

模型从无序靶点集合预测条件平均效应。按非目标验证条件的效应 RMSE 选点，检查预测变化量偏离实测值多少。

下面展示 **GSE211862 第一组三靶、Myod1、零测** 的一次实际训练。横轴为优化步。选中的检查点在第 **2,310 步**，当时的验证效应 RMSE为 **0.1006**；日志最后记录到第 **2,410 步**。这次共记录了 242 个训练位置，其中 242 个位置有验证值。

![Set Transformer 在 GSE211862 第一组三靶 Myod1 零测下的训练目标、验证指标和选中检查点](../plots/SetTransformer/GSE211862/panel1/Myod1-zero.png)

**这一次训练的末段表现。** 从选中点到末次记录，训练目标为 0.00642 → 0.00590，验证指标为 0.100647 → 0.100648。最后五次实测验证值的范围为 [0.100648, 0.100671]。训练绝对误差继续下降，末次验证 RMSE 与选点只差约 0.00000074，验证已接近平台。

## GSE90063 的 24 张图

每行对应一次还原的靶点。点选数字打开对应训练曲线，数字表示选中检查点的位置。

| 三靶组合 | 本次还原靶点 | 零测 | 少测 10% |
|---|---|---:|---:|
| 第 1 组 · Nfkb1、Stat1、Stat3 | Nfkb1 | [第 320 步](../plots/SetTransformer/GSE90063/panel1/Nfkb1-zero.png) | [第 340 步](../plots/SetTransformer/GSE90063/panel1/Nfkb1-few10.png) |
| 第 1 组 | Stat1 | [第 320 步](../plots/SetTransformer/GSE90063/panel1/Stat1-zero.png) | [第 380 步](../plots/SetTransformer/GSE90063/panel1/Stat1-few10.png) |
| 第 1 组 | Stat3 | [第 340 步](../plots/SetTransformer/GSE90063/panel1/Stat3-zero.png) | [第 430 步](../plots/SetTransformer/GSE90063/panel1/Stat3-few10.png) |
| 第 2 组 · Nfkb1、Rel、Stat1 | Nfkb1 | [第 300 步](../plots/SetTransformer/GSE90063/panel2/Nfkb1-zero.png) | [第 310 步](../plots/SetTransformer/GSE90063/panel2/Nfkb1-few10.png) |
| 第 2 组 | Rel | [第 340 步](../plots/SetTransformer/GSE90063/panel2/Rel-zero.png) | [第 360 步](../plots/SetTransformer/GSE90063/panel2/Rel-few10.png) |
| 第 2 组 | Stat1 | [第 340 步](../plots/SetTransformer/GSE90063/panel2/Stat1-zero.png) | [第 330 步](../plots/SetTransformer/GSE90063/panel2/Stat1-few10.png) |
| 第 3 组 · Nfkb1、Spi1、Stat1 | Nfkb1 | [第 280 步](../plots/SetTransformer/GSE90063/panel3/Nfkb1-zero.png) | [第 300 步](../plots/SetTransformer/GSE90063/panel3/Nfkb1-few10.png) |
| 第 3 组 | Spi1 | [第 240 步](../plots/SetTransformer/GSE90063/panel3/Spi1-zero.png) | [第 310 步](../plots/SetTransformer/GSE90063/panel3/Spi1-few10.png) |
| 第 3 组 | Stat1 | [第 260 步](../plots/SetTransformer/GSE90063/panel3/Stat1-zero.png) | [第 290 步](../plots/SetTransformer/GSE90063/panel3/Stat1-few10.png) |
| 第 4 组 · Maff、Nfkb1、Stat1 | Maff | [第 300 步](../plots/SetTransformer/GSE90063/panel4/Maff-zero.png) | [第 330 步](../plots/SetTransformer/GSE90063/panel4/Maff-few10.png) |
| 第 4 组 | Nfkb1 | [第 310 步](../plots/SetTransformer/GSE90063/panel4/Nfkb1-zero.png) | [第 370 步](../plots/SetTransformer/GSE90063/panel4/Nfkb1-few10.png) |
| 第 4 组 | Stat1 | [第 320 步](../plots/SetTransformer/GSE90063/panel4/Stat1-zero.png) | [第 350 步](../plots/SetTransformer/GSE90063/panel4/Stat1-few10.png) |

## GSE211862 的 24 张图

每行对应一次还原的靶点。点选数字打开对应训练曲线，数字表示选中检查点的位置。

| 三靶组合 | 本次还原靶点 | 零测 | 少测 10% |
|---|---|---:|---:|
| 第 1 组 · Ascl1、Myod1、Pou5f1 | Ascl1 | [第 3,100 步](../plots/SetTransformer/GSE211862/panel1/Ascl1-zero.png) | [第 2,500 步](../plots/SetTransformer/GSE211862/panel1/Ascl1-few10.png) |
| 第 1 组 | Myod1 | [第 2,310 步](../plots/SetTransformer/GSE211862/panel1/Myod1-zero.png) | [第 3,250 步](../plots/SetTransformer/GSE211862/panel1/Myod1-few10.png) |
| 第 1 组 | Pou5f1 | [第 3,590 步](../plots/SetTransformer/GSE211862/panel1/Pou5f1-zero.png) | [第 3,860 步](../plots/SetTransformer/GSE211862/panel1/Pou5f1-few10.png) |
| 第 2 组 · Ascl1、Hnf1a、Pou5f1 | Ascl1 | [第 2,610 步](../plots/SetTransformer/GSE211862/panel2/Ascl1-zero.png) | [第 4,700 步](../plots/SetTransformer/GSE211862/panel2/Ascl1-few10.png) |
| 第 2 组 | Hnf1a | [第 2,290 步](../plots/SetTransformer/GSE211862/panel2/Hnf1a-zero.png) | [第 2,940 步](../plots/SetTransformer/GSE211862/panel2/Hnf1a-few10.png) |
| 第 2 组 | Pou5f1 | [第 2,830 步](../plots/SetTransformer/GSE211862/panel2/Pou5f1-zero.png) | [第 3,270 步](../plots/SetTransformer/GSE211862/panel2/Pou5f1-few10.png) |
| 第 3 组 · Hnf1a、Myod1、Pou5f1 | Hnf1a | [第 2,430 步](../plots/SetTransformer/GSE211862/panel3/Hnf1a-zero.png) | [第 2,990 步](../plots/SetTransformer/GSE211862/panel3/Hnf1a-few10.png) |
| 第 3 组 | Myod1 | [第 2,930 步](../plots/SetTransformer/GSE211862/panel3/Myod1-zero.png) | [第 3,520 步](../plots/SetTransformer/GSE211862/panel3/Myod1-few10.png) |
| 第 3 组 | Pou5f1 | [第 2,130 步](../plots/SetTransformer/GSE211862/panel3/Pou5f1-zero.png) | [第 2,720 步](../plots/SetTransformer/GSE211862/panel3/Pou5f1-few10.png) |
| 第 4 组 · Ascl1、Hnf1a、Myod1 | Ascl1 | [第 3,660 步](../plots/SetTransformer/GSE211862/panel4/Ascl1-zero.png) | [第 4,350 步](../plots/SetTransformer/GSE211862/panel4/Ascl1-few10.png) |
| 第 4 组 | Hnf1a | [第 5,210 步](../plots/SetTransformer/GSE211862/panel4/Hnf1a-zero.png) | [第 4,790 步](../plots/SetTransformer/GSE211862/panel4/Hnf1a-few10.png) |
| 第 4 组 | Myod1 | [第 4,090 步](../plots/SetTransformer/GSE211862/panel4/Myod1-zero.png) | [第 4,890 步](../plots/SetTransformer/GSE211862/panel4/Myod1-few10.png) |

[逐步记录（压缩 CSV）](../history.csv.gz) · [选点与记录位置清单](../runs.csv) · [对应靶点的四项测试指标](../../results/per_target.csv)
