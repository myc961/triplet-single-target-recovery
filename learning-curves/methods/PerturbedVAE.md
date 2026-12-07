# PerturbedVAE 的训练与验证曲线

逐轮记录训练目标与非目标验证细胞的损失。从第 46 轮开始，验证损失严格创新低时保存检查点。连续 20 轮没有新低或完成 150 轮时停止。图中菱形标出最终用于预测的检查点。

训练损失按每批实际扰动细胞数加权。验证使用固定随机种子和退火结束时的损失系数。比较同一面板中的走势时应注意这两个计算条件。

[全部方法](../README.md) · [逐次选点证据](../selection/checkpoint_evidence.csv) · [逐轮损失和验证值](../history.csv.gz)

## GSE90063 的 24 张图

链接文字为选中轮数 / 停止轮数。

| 三靶组合 | 还原的单靶 | 零测 | 少测 10% |
| --- | --- | ---: | ---: |
| 第 1 组 · Nfkb1、Stat1、Stat3 | Nfkb1 | [145 / 150](../plots/PerturbedVAE/GSE90063/panel1/Nfkb1-zero.png) | [148 / 150](../plots/PerturbedVAE/GSE90063/panel1/Nfkb1-few10.png) |
| 第 1 组 | Stat1 | [146 / 150](../plots/PerturbedVAE/GSE90063/panel1/Stat1-zero.png) | [149 / 150](../plots/PerturbedVAE/GSE90063/panel1/Stat1-few10.png) |
| 第 1 组 | Stat3 | [149 / 150](../plots/PerturbedVAE/GSE90063/panel1/Stat3-zero.png) | [148 / 150](../plots/PerturbedVAE/GSE90063/panel1/Stat3-few10.png) |
| 第 2 组 · Nfkb1、Rel、Stat1 | Nfkb1 | [149 / 150](../plots/PerturbedVAE/GSE90063/panel2/Nfkb1-zero.png) | [146 / 150](../plots/PerturbedVAE/GSE90063/panel2/Nfkb1-few10.png) |
| 第 2 组 | Rel | [147 / 150](../plots/PerturbedVAE/GSE90063/panel2/Rel-zero.png) | [148 / 150](../plots/PerturbedVAE/GSE90063/panel2/Rel-few10.png) |
| 第 2 组 | Stat1 | [149 / 150](../plots/PerturbedVAE/GSE90063/panel2/Stat1-zero.png) | [147 / 150](../plots/PerturbedVAE/GSE90063/panel2/Stat1-few10.png) |
| 第 3 组 · Nfkb1、Spi1、Stat1 | Nfkb1 | [149 / 150](../plots/PerturbedVAE/GSE90063/panel3/Nfkb1-zero.png) | [149 / 150](../plots/PerturbedVAE/GSE90063/panel3/Nfkb1-few10.png) |
| 第 3 组 | Spi1 | [148 / 150](../plots/PerturbedVAE/GSE90063/panel3/Spi1-zero.png) | [150 / 150](../plots/PerturbedVAE/GSE90063/panel3/Spi1-few10.png) |
| 第 3 组 | Stat1 | [147 / 150](../plots/PerturbedVAE/GSE90063/panel3/Stat1-zero.png) | [148 / 150](../plots/PerturbedVAE/GSE90063/panel3/Stat1-few10.png) |
| 第 4 组 · Maff、Nfkb1、Stat1 | Maff | [150 / 150](../plots/PerturbedVAE/GSE90063/panel4/Maff-zero.png) | [150 / 150](../plots/PerturbedVAE/GSE90063/panel4/Maff-few10.png) |
| 第 4 组 | Nfkb1 | [150 / 150](../plots/PerturbedVAE/GSE90063/panel4/Nfkb1-zero.png) | [150 / 150](../plots/PerturbedVAE/GSE90063/panel4/Nfkb1-few10.png) |
| 第 4 组 | Stat1 | [148 / 150](../plots/PerturbedVAE/GSE90063/panel4/Stat1-zero.png) | [150 / 150](../plots/PerturbedVAE/GSE90063/panel4/Stat1-few10.png) |

## GSE211862 的 24 张图

链接文字为选中轮数 / 停止轮数。

| 三靶组合 | 还原的单靶 | 零测 | 少测 10% |
| --- | --- | ---: | ---: |
| 第 1 组 · Ascl1、Myod1、Pou5f1 | Ascl1 | [149 / 150](../plots/PerturbedVAE/GSE211862/panel1/Ascl1-zero.png) | [149 / 150](../plots/PerturbedVAE/GSE211862/panel1/Ascl1-few10.png) |
| 第 1 组 | Myod1 | [147 / 150](../plots/PerturbedVAE/GSE211862/panel1/Myod1-zero.png) | [146 / 150](../plots/PerturbedVAE/GSE211862/panel1/Myod1-few10.png) |
| 第 1 组 | Pou5f1 | [145 / 150](../plots/PerturbedVAE/GSE211862/panel1/Pou5f1-zero.png) | [149 / 150](../plots/PerturbedVAE/GSE211862/panel1/Pou5f1-few10.png) |
| 第 2 组 · Ascl1、Hnf1a、Pou5f1 | Ascl1 | [144 / 150](../plots/PerturbedVAE/GSE211862/panel2/Ascl1-zero.png) | [150 / 150](../plots/PerturbedVAE/GSE211862/panel2/Ascl1-few10.png) |
| 第 2 组 | Hnf1a | [143 / 150](../plots/PerturbedVAE/GSE211862/panel2/Hnf1a-zero.png) | [148 / 150](../plots/PerturbedVAE/GSE211862/panel2/Hnf1a-few10.png) |
| 第 2 组 | Pou5f1 | [144 / 150](../plots/PerturbedVAE/GSE211862/panel2/Pou5f1-zero.png) | [147 / 150](../plots/PerturbedVAE/GSE211862/panel2/Pou5f1-few10.png) |
| 第 3 组 · Hnf1a、Myod1、Pou5f1 | Hnf1a | [150 / 150](../plots/PerturbedVAE/GSE211862/panel3/Hnf1a-zero.png) | [148 / 150](../plots/PerturbedVAE/GSE211862/panel3/Hnf1a-few10.png) |
| 第 3 组 | Myod1 | [150 / 150](../plots/PerturbedVAE/GSE211862/panel3/Myod1-zero.png) | [148 / 150](../plots/PerturbedVAE/GSE211862/panel3/Myod1-few10.png) |
| 第 3 组 | Pou5f1 | [146 / 150](../plots/PerturbedVAE/GSE211862/panel3/Pou5f1-zero.png) | [139 / 150](../plots/PerturbedVAE/GSE211862/panel3/Pou5f1-few10.png) |
| 第 4 组 · Ascl1、Hnf1a、Myod1 | Ascl1 | [147 / 150](../plots/PerturbedVAE/GSE211862/panel4/Ascl1-zero.png) | [148 / 150](../plots/PerturbedVAE/GSE211862/panel4/Ascl1-few10.png) |
| 第 4 组 | Hnf1a | [145 / 150](../plots/PerturbedVAE/GSE211862/panel4/Hnf1a-zero.png) | [148 / 150](../plots/PerturbedVAE/GSE211862/panel4/Hnf1a-few10.png) |
| 第 4 组 | Myod1 | [142 / 150](../plots/PerturbedVAE/GSE211862/panel4/Myod1-zero.png) | [146 / 150](../plots/PerturbedVAE/GSE211862/panel4/Myod1-few10.png) |
