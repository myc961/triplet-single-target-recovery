# SAMS-VAE 的训练与验证曲线

[十种方法总览](../README.md) · [怎样判断收敛和选择检查点](../selection/README.md) · [与原方法相比改了什么](../../training/ADAPTATIONS.md)

**接入三靶任务时的改动。** 把三靶组合编码成三个可同时开启的位置，接入真实计数和训练集归一化统计；沿用稀疏加性表示、相关推断网络和负 ELBO，查询单靶 A 与对照的平均差。

- **GSE90063**　将三个小鼠靶点的实测 guide 标签转为三个开关；评分时用各捕获批次训练对照的面板读数占比，把生成表达换回全库归一化尺度。
- **GSE211862**　将作者的过表达因子类别转为三个开关，报告载体对照取全零。单批数据按 2,000 基因面板归一化，再比较只开一个因子与全零的生成均值。

[查看本方法的两套数据适配与代码](../../training/ADAPTATIONS.md#sams-vae)

## 怎样读这条曲线

模型从已知组合学习单细胞计数分布。按非目标验证细胞上的负 ELBO 选点，用它检查模型对留出数据的拟合情况；每 100 个优化步检查一次。

下面展示 **GSE211862 第一组三靶、Myod1、零测** 的一次实际训练。横轴为优化步。选中的检查点在第 **4,600 步**，当时的验证损失为 **2793.5457**；日志最后记录到第 **10,000 步**。这次共记录了 100 个训练位置，其中 100 个位置有验证值。

![SAMS-VAE 在 GSE211862 第一组三靶 Myod1 零测下的训练目标、验证指标和选中检查点](../plots/SAMS-VAE/GSE211862/panel1/Myod1-zero.png)

**这一次训练的末段表现。** 从选中点到末次记录，训练目标为 2,697.01062 → 2,566.09289，验证指标为 2,793.546 → 2,844.017。最后五次实测验证值的范围为 [2,839.317, 2,844.017]。训练目标继续下降，验证损失却回升。继续拟合训练细胞没有改善这一折的验证表现，因此用较早的权重评价单靶预测。

## GSE90063 的 24 张图

每行对应一次还原的靶点。点选数字打开对应训练曲线，数字表示选中检查点的位置。

| 三靶组合 | 本次还原靶点 | 零测 | 少测 10% |
|---|---|---:|---:|
| 第 1 组 · Nfkb1、Stat1、Stat3 | Nfkb1 | [第 4,200 步](../plots/SAMS-VAE/GSE90063/panel1/Nfkb1-zero.png) | [第 4,400 步](../plots/SAMS-VAE/GSE90063/panel1/Nfkb1-few10.png) |
| 第 1 组 | Stat1 | [第 4,500 步](../plots/SAMS-VAE/GSE90063/panel1/Stat1-zero.png) | [第 4,900 步](../plots/SAMS-VAE/GSE90063/panel1/Stat1-few10.png) |
| 第 1 组 | Stat3 | [第 5,100 步](../plots/SAMS-VAE/GSE90063/panel1/Stat3-zero.png) | [第 5,100 步](../plots/SAMS-VAE/GSE90063/panel1/Stat3-few10.png) |
| 第 2 组 · Nfkb1、Rel、Stat1 | Nfkb1 | [第 4,400 步](../plots/SAMS-VAE/GSE90063/panel2/Nfkb1-zero.png) | [第 4,700 步](../plots/SAMS-VAE/GSE90063/panel2/Nfkb1-few10.png) |
| 第 2 组 | Rel | [第 5,300 步](../plots/SAMS-VAE/GSE90063/panel2/Rel-zero.png) | [第 5,300 步](../plots/SAMS-VAE/GSE90063/panel2/Rel-few10.png) |
| 第 2 组 | Stat1 | [第 5,100 步](../plots/SAMS-VAE/GSE90063/panel2/Stat1-zero.png) | [第 5,100 步](../plots/SAMS-VAE/GSE90063/panel2/Stat1-few10.png) |
| 第 3 组 · Nfkb1、Spi1、Stat1 | Nfkb1 | [第 4,100 步](../plots/SAMS-VAE/GSE90063/panel3/Nfkb1-zero.png) | [第 4,400 步](../plots/SAMS-VAE/GSE90063/panel3/Nfkb1-few10.png) |
| 第 3 组 | Spi1 | [第 5,200 步](../plots/SAMS-VAE/GSE90063/panel3/Spi1-zero.png) | [第 5,000 步](../plots/SAMS-VAE/GSE90063/panel3/Spi1-few10.png) |
| 第 3 组 | Stat1 | [第 4,400 步](../plots/SAMS-VAE/GSE90063/panel3/Stat1-zero.png) | [第 4,500 步](../plots/SAMS-VAE/GSE90063/panel3/Stat1-few10.png) |
| 第 4 组 · Maff、Nfkb1、Stat1 | Maff | [第 5,200 步](../plots/SAMS-VAE/GSE90063/panel4/Maff-zero.png) | [第 5,200 步](../plots/SAMS-VAE/GSE90063/panel4/Maff-few10.png) |
| 第 4 组 | Nfkb1 | [第 3,600 步](../plots/SAMS-VAE/GSE90063/panel4/Nfkb1-zero.png) | [第 4,100 步](../plots/SAMS-VAE/GSE90063/panel4/Nfkb1-few10.png) |
| 第 4 组 | Stat1 | [第 4,100 步](../plots/SAMS-VAE/GSE90063/panel4/Stat1-zero.png) | [第 4,200 步](../plots/SAMS-VAE/GSE90063/panel4/Stat1-few10.png) |

## GSE211862 的 24 张图

每行对应一次还原的靶点。点选数字打开对应训练曲线，数字表示选中检查点的位置。

| 三靶组合 | 本次还原靶点 | 零测 | 少测 10% |
|---|---|---:|---:|
| 第 1 组 · Ascl1、Myod1、Pou5f1 | Ascl1 | [第 4,400 步](../plots/SAMS-VAE/GSE211862/panel1/Ascl1-zero.png) | [第 4,400 步](../plots/SAMS-VAE/GSE211862/panel1/Ascl1-few10.png) |
| 第 1 组 | Myod1 | [第 4,600 步](../plots/SAMS-VAE/GSE211862/panel1/Myod1-zero.png) | [第 4,900 步](../plots/SAMS-VAE/GSE211862/panel1/Myod1-few10.png) |
| 第 1 组 | Pou5f1 | [第 4,200 步](../plots/SAMS-VAE/GSE211862/panel1/Pou5f1-zero.png) | [第 4,700 步](../plots/SAMS-VAE/GSE211862/panel1/Pou5f1-few10.png) |
| 第 2 组 · Ascl1、Hnf1a、Pou5f1 | Ascl1 | [第 4,600 步](../plots/SAMS-VAE/GSE211862/panel2/Ascl1-zero.png) | [第 4,700 步](../plots/SAMS-VAE/GSE211862/panel2/Ascl1-few10.png) |
| 第 2 组 | Hnf1a | [第 4,600 步](../plots/SAMS-VAE/GSE211862/panel2/Hnf1a-zero.png) | [第 4,700 步](../plots/SAMS-VAE/GSE211862/panel2/Hnf1a-few10.png) |
| 第 2 组 | Pou5f1 | [第 4,800 步](../plots/SAMS-VAE/GSE211862/panel2/Pou5f1-zero.png) | [第 4,700 步](../plots/SAMS-VAE/GSE211862/panel2/Pou5f1-few10.png) |
| 第 3 组 · Hnf1a、Myod1、Pou5f1 | Hnf1a | [第 4,700 步](../plots/SAMS-VAE/GSE211862/panel3/Hnf1a-zero.png) | [第 4,800 步](../plots/SAMS-VAE/GSE211862/panel3/Hnf1a-few10.png) |
| 第 3 组 | Myod1 | [第 4,700 步](../plots/SAMS-VAE/GSE211862/panel3/Myod1-zero.png) | [第 4,900 步](../plots/SAMS-VAE/GSE211862/panel3/Myod1-few10.png) |
| 第 3 组 | Pou5f1 | [第 4,800 步](../plots/SAMS-VAE/GSE211862/panel3/Pou5f1-zero.png) | [第 4,800 步](../plots/SAMS-VAE/GSE211862/panel3/Pou5f1-few10.png) |
| 第 4 组 · Ascl1、Hnf1a、Myod1 | Ascl1 | [第 4,100 步](../plots/SAMS-VAE/GSE211862/panel4/Ascl1-zero.png) | [第 3,900 步](../plots/SAMS-VAE/GSE211862/panel4/Ascl1-few10.png) |
| 第 4 组 | Hnf1a | [第 3,700 步](../plots/SAMS-VAE/GSE211862/panel4/Hnf1a-zero.png) | [第 4,000 步](../plots/SAMS-VAE/GSE211862/panel4/Hnf1a-few10.png) |
| 第 4 组 | Myod1 | [第 4,200 步](../plots/SAMS-VAE/GSE211862/panel4/Myod1-zero.png) | [第 4,500 步](../plots/SAMS-VAE/GSE211862/panel4/Myod1-few10.png) |

[逐步记录（压缩 CSV）](../history.csv.gz) · [选点与记录位置清单](../runs.csv) · [对应靶点的四项测试指标](../../results/per_target.csv)
