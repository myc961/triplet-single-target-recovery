# CRADLE-VAE 的训练与验证曲线

[十种方法总览](../README.md) · [怎样判断收敛和选择检查点](../selection/README.md) · [与原方法相比改了什么](../../training/ADAPTATIONS.md)

**接入三靶任务时的改动。** 接入三靶编码和 QC 标签。反事实参照取自同扰动、同批次且 QC 状态相反的训练细胞；改用更稳定的方差计算和损失累加。评估 A 与对照时固定为同一良好 QC 状态。

- **GSE90063**　在 7 个捕获批次内分别为每个扰动条件寻找质量状态相反的训练细胞，用其表达中位数构造反事实参照。
- **GSE211862**　在 48 小时、重复 1 内按过表达组合寻找相反质量状态的训练参照；推理时在同一良好质量状态下比较单因子和报告载体对照。

[查看本方法的两套数据适配与代码](../../training/ADAPTATIONS.md#cradle-vae)

## 怎样读这条曲线

模型同时学习扰动效应和细胞质量相关变化。以非目标验证集上的模型损失选点，检查整套目标在留出数据上的表现。

下面展示 **GSE211862 第一组三靶、Myod1、零测** 的一次实际训练。横轴为优化步。选中的检查点在第 **4,576 步**，当时的验证损失为 **1412.0481**；日志最后记录到第 **5,676 步**。这次共记录了 258 个训练位置，其中 258 个位置有验证值。

![CRADLE-VAE 在 GSE211862 第一组三靶 Myod1 零测下的训练目标、验证指标和选中检查点](../plots/CRADLE-VAE/GSE211862/panel1/Myod1-zero.png)

**这一次训练的末段表现。** 从选中点到末次记录，训练目标为 1,378.93061 → 1,368.06600，验证指标为 1,412.048 → 1,416.029。最后五次实测验证值的范围为 [1,416.029, 1,421.829]。选点后训练损失仍下降，末次验证损失高于最低点；这一折应取验证低点的权重。

## GSE90063 的 24 张图

每行对应一次还原的靶点。点选数字打开对应训练曲线，数字表示选中检查点的位置。

| 三靶组合 | 本次还原靶点 | 零测 | 少测 10% |
|---|---|---:|---:|
| 第 1 组 · Nfkb1、Stat1、Stat3 | Nfkb1 | [第 4,004 步](../plots/CRADLE-VAE/GSE90063/panel1/Nfkb1-zero.png) | [第 4,410 步](../plots/CRADLE-VAE/GSE90063/panel1/Nfkb1-few10.png) |
| 第 1 组 | Stat1 | [第 3,750 步](../plots/CRADLE-VAE/GSE90063/panel1/Stat1-zero.png) | [第 5,301 步](../plots/CRADLE-VAE/GSE90063/panel1/Stat1-few10.png) |
| 第 1 组 | Stat3 | [第 3,885 步](../plots/CRADLE-VAE/GSE90063/panel1/Stat3-zero.png) | [第 3,744 步](../plots/CRADLE-VAE/GSE90063/panel1/Stat3-few10.png) |
| 第 2 组 · Nfkb1、Rel、Stat1 | Nfkb1 | [第 5,068 步](../plots/CRADLE-VAE/GSE90063/panel2/Nfkb1-zero.png) | [第 5,130 步](../plots/CRADLE-VAE/GSE90063/panel2/Nfkb1-few10.png) |
| 第 2 组 | Rel | [第 4,884 步](../plots/CRADLE-VAE/GSE90063/panel2/Rel-zero.png) | [第 3,740 步](../plots/CRADLE-VAE/GSE90063/panel2/Rel-few10.png) |
| 第 2 组 | Stat1 | [第 4,230 步](../plots/CRADLE-VAE/GSE90063/panel2/Stat1-zero.png) | [第 4,216 步](../plots/CRADLE-VAE/GSE90063/panel2/Stat1-few10.png) |
| 第 3 组 · Nfkb1、Spi1、Stat1 | Nfkb1 | [第 4,628 步](../plots/CRADLE-VAE/GSE90063/panel3/Nfkb1-zero.png) | [第 4,320 步](../plots/CRADLE-VAE/GSE90063/panel3/Nfkb1-few10.png) |
| 第 3 组 | Spi1 | [第 4,818 步](../plots/CRADLE-VAE/GSE90063/panel3/Spi1-zero.png) | [第 4,587 步](../plots/CRADLE-VAE/GSE90063/panel3/Spi1-few10.png) |
| 第 3 组 | Stat1 | [第 5,049 步](../plots/CRADLE-VAE/GSE90063/panel3/Stat1-zero.png) | [第 5,068 步](../plots/CRADLE-VAE/GSE90063/panel3/Stat1-few10.png) |
| 第 4 组 · Maff、Nfkb1、Stat1 | Maff | [第 3,960 步](../plots/CRADLE-VAE/GSE90063/panel4/Maff-zero.png) | [第 4,059 步](../plots/CRADLE-VAE/GSE90063/panel4/Maff-few10.png) |
| 第 4 组 | Nfkb1 | [第 3,864 步](../plots/CRADLE-VAE/GSE90063/panel4/Nfkb1-zero.png) | [第 4,225 步](../plots/CRADLE-VAE/GSE90063/panel4/Nfkb1-few10.png) |
| 第 4 组 | Stat1 | [第 3,975 步](../plots/CRADLE-VAE/GSE90063/panel4/Stat1-zero.png) | [第 3,042 步](../plots/CRADLE-VAE/GSE90063/panel4/Stat1-few10.png) |

## GSE211862 的 24 张图

每行对应一次还原的靶点。点选数字打开对应训练曲线，数字表示选中检查点的位置。

| 三靶组合 | 本次还原靶点 | 零测 | 少测 10% |
|---|---|---:|---:|
| 第 1 组 · Ascl1、Myod1、Pou5f1 | Ascl1 | [第 4,466 步](../plots/CRADLE-VAE/GSE211862/panel1/Ascl1-zero.png) | [第 3,806 步](../plots/CRADLE-VAE/GSE211862/panel1/Ascl1-few10.png) |
| 第 1 组 | Myod1 | [第 4,576 步](../plots/CRADLE-VAE/GSE211862/panel1/Myod1-zero.png) | [第 4,347 步](../plots/CRADLE-VAE/GSE211862/panel1/Myod1-few10.png) |
| 第 1 组 | Pou5f1 | [第 4,809 步](../plots/CRADLE-VAE/GSE211862/panel1/Pou5f1-zero.png) | [第 4,950 步](../plots/CRADLE-VAE/GSE211862/panel1/Pou5f1-few10.png) |
| 第 2 组 · Ascl1、Hnf1a、Pou5f1 | Ascl1 | [第 4,704 步](../plots/CRADLE-VAE/GSE211862/panel2/Ascl1-zero.png) | [第 5,292 步](../plots/CRADLE-VAE/GSE211862/panel2/Ascl1-few10.png) |
| 第 2 组 | Hnf1a | [第 4,683 步](../plots/CRADLE-VAE/GSE211862/panel2/Hnf1a-zero.png) | [第 5,852 步](../plots/CRADLE-VAE/GSE211862/panel2/Hnf1a-few10.png) |
| 第 2 组 | Pou5f1 | [第 6,825 步](../plots/CRADLE-VAE/GSE211862/panel2/Pou5f1-zero.png) | [第 5,649 步](../plots/CRADLE-VAE/GSE211862/panel2/Pou5f1-few10.png) |
| 第 3 组 · Hnf1a、Myod1、Pou5f1 | Hnf1a | [第 3,843 步](../plots/CRADLE-VAE/GSE211862/panel3/Hnf1a-zero.png) | [第 3,528 步](../plots/CRADLE-VAE/GSE211862/panel3/Hnf1a-few10.png) |
| 第 3 组 | Myod1 | [第 3,969 步](../plots/CRADLE-VAE/GSE211862/panel3/Myod1-zero.png) | [第 4,410 步](../plots/CRADLE-VAE/GSE211862/panel3/Myod1-few10.png) |
| 第 3 组 | Pou5f1 | [第 3,560 步](../plots/CRADLE-VAE/GSE211862/panel3/Pou5f1-zero.png) | [第 3,100 步](../plots/CRADLE-VAE/GSE211862/panel3/Pou5f1-few10.png) |
| 第 4 组 · Ascl1、Hnf1a、Myod1 | Ascl1 | [第 4,199 步](../plots/CRADLE-VAE/GSE211862/panel4/Ascl1-zero.png) | [第 4,484 步](../plots/CRADLE-VAE/GSE211862/panel4/Ascl1-few10.png) |
| 第 4 组 | Hnf1a | [第 3,268 步](../plots/CRADLE-VAE/GSE211862/panel4/Hnf1a-zero.png) | [第 2,565 步](../plots/CRADLE-VAE/GSE211862/panel4/Hnf1a-few10.png) |
| 第 4 组 | Myod1 | [第 3,591 步](../plots/CRADLE-VAE/GSE211862/panel4/Myod1-zero.png) | [第 5,940 步](../plots/CRADLE-VAE/GSE211862/panel4/Myod1-few10.png) |

[逐步记录（压缩 CSV）](../history.csv.gz) · [选点与记录位置清单](../runs.csv) · [对应靶点的四项测试指标](../../results/per_target.csv)
