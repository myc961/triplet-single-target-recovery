# 十一种方法的训练损失曲线

从下表点开一个方法，就能查看它的全部 **48 张训练与验证图**。想横向比较，可以打开 [Myod1 零测十方法图册（PDF）](myod1-zero-ten-methods.pdf)。图册用 GSE211862 第一组三靶的同一个目标和同一划分，每种方法占一页。选这一折是为了让十张图共用同一数据集、靶点、预算和划分，并能对照仓库已有的 [Myod1 查分示例](../gallery/docs/myod1-example.md)。其他靶点或预算的判断请打开相应实验图。

| 方法及全套曲线 | 用什么指标选检查点 | 横轴 | Myod1 零测选中位置 | 最后记录位置 |
|---|---|---|---:|---:|
| [SAMS-VAE](methods/SAMS-VAE.md) | 验证损失 ↓ | 优化步 | 第 4,600 步 | 第 10,000 步 |
| [CRADLE-VAE](methods/CRADLE-VAE.md) | 验证损失 ↓ | 优化步 | 第 4,576 步 | 第 5,676 步 |
| [CellCap](methods/CellCap.md) | 验证重建损失 ↓ | 优化步 | 第 9,262 步 | 第 9,702 步 |
| [scDisInFact](methods/scDisInFact.md) | 验证负二项重建损失 ↓ | 优化步 | 第 15,402 步 | 第 16,490 步 |
| [scLAMBDA](methods/scLAMBDA.md) | 验证效应 Pearson ↑ | 训练轮次（epoch） | 第 340 轮 | 第 390 轮 |
| [Scouter](methods/Scouter.md) | 验证损失 ↓ | 训练轮次（epoch） | 第 7 轮 | 第 12 轮 |
| [PerturBench LatentAdditive](methods/LatentAdditive.md) | 验证重建损失 ↓ | 训练轮次（epoch） | 第 168 轮 | 第 218 轮 |
| [Set Transformer](methods/SetTransformer.md) | 验证效应 RMSE ↓ | 优化步 | 第 2,310 步 | 第 2,410 步 |
| [Janossy Pooling](methods/JanossyPooling.md) | 验证效应 RMSE ↓ | 优化步 | 第 2,270 步 | 第 2,370 步 |
| [NAM](methods/NAM.md) | 验证效应 RMSE ↓ | 优化步 | 第 1,140 步 | 第 1,290 步 |
| [PerturbedVAE](methods/PerturbedVAE.md) | 第 46 轮起验证损失 ↓ | 训练轮次（epoch） | 第 147 轮 | 第 150 轮 |

箭头标明验证指标的优化方向。每幅图分别展示训练目标与对应的验证指标，并标出实际用于最终预测的检查点。训练损失可能波动，横轴经过的优化步数与完整遍历训练集的轮数含义不同。不同方法采用的损失函数和数值单位也不同；评价还原效果时可比较相同测试集上的效应指标。[选点依据与收敛分析](selection/README.md) · [与原方法相比改了什么](../training/ADAPTATIONS.md) · [最终测试结果](../results/README.md)

## 核对原始记录与复画

两套数据各有 4 个三靶组合，每组的 3 个靶点轮流还原，各跑零测与少测两个预算。十一种方法合计 528 次，保存了 114,370 条带训练目标的记录。验证仅在实际检查的位置显示；数值缺失表示该位置没有验证记录。[每次训练的选点清单及原日志 SHA-256](runs.csv) · [训练和验证逐步记录](history.csv.gz)

在仓库根目录运行以下命令。第一条安装绘图依赖，第二条生成单张图，第三条重画全套。

```bash
python -m pip install -r gallery/requirements.txt
python learning-curves/plot.py --method SAMS-VAE --dataset GSE211862 --panel 1 --target Myod1 --budget zero --output learning-curve.png
python learning-curves/plot.py --all
```

将示例的五个字段换成清单中的另一行，即可定位其他任意实验。还原同一组三个单靶时，每个靶点都单独训练；零测和少测使用同一个目标单靶测试集。

本图集的排版和可读性核验参考 scientific-visualization 技能。Kassis、Agarwal、He、Patel 与 Brueckner，2026。[Scientific Agent Skills](https://doi.org/10.48550/arXiv.2609.00065)
