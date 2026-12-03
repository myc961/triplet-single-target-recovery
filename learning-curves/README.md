# 训练与验证记录

[runs.csv](runs.csv) 给出 480 次已评分运行的靶点、检查点、记录间隔单位及原始历史文件 SHA-256。[history.csv.gz](history.csv.gz) 收录 107,170 条标量记录，保留原训练日志的记录频率。用 `dataset, panel, target, budget, method` 五列可以定位一轮实验。

在仓库根目录运行以下命令生成 GSE211862 第一组 Myod1 零测的两幅曲线。把参数换成清单中的另一行，可以核对其他任意一轮。

```bash
python -m pip install -r gallery/requirements.txt
python learning-curves/plot.py --method SAMS-VAE --dataset GSE211862 --panel 1 --target Myod1 --budget zero --output learning-curve.png
```

横轴按真实训练记录使用优化步或 epoch。点线标记按验证集选中的检查点。训练目标与验证量独立作图，纵轴按各方法原始指标显示。scLAMBDA 按验证扰动效应 Pearson 选点，CellCap 按验证重建项选点。间隔验证的轮次仅展示实测验证点。相同的损失数值在不同模型间可能具有不同的含义。

达到对应停止规则能够说明该次训练在本规则下结束。跨随机种子重复性、跨数据集可迁移性和生物学验证需要另外检验。