# 十一种方法的三靶轮换训练

运行前可按方法查阅两套数据各自的输入、对照处理、训练适配及其理由；每项说明都附有实现代码。[十一种方法与两套数据集的具体改动](ADAPTATIONS.md)

以 GSE211862 第一组的 Myod1 为例。训练使用对照、搭档单靶以及双靶、三靶细胞。零测隐藏 Myod1 的全部单靶训练和验证细胞，少测开放候选训练池中的约 10%。两个预算使用相同的最终测试细胞。每次命令训练一个模型、一个目标、一个预算。将目标换成同组另外两个成员即可完成轮换。

## 跑通一个真实目标

从仓库根目录运行。先按数据说明下载 GEO 文件并运行准备命令。下方的 `work/panel1` 应包含 `protocol/cases.json`、`protocol/frozen.json`、逐目标行索引和表达矩阵。[数据准备与冻结划分](../protocol/README.md)

```shell
python -m pip install -r protocol/requirements.txt
python protocol/fetch.py --dataset GSE211862 --out work/geo
python protocol/prepare.py --raw work/geo --out work --panel 1 --case GSE211862_Myod1
python -m pip install -r training/requirements.txt
python training/fetch_sources.py --methods SetTransformer --to upstream
python training/run.py --panel work/panel1 --case GSE211862_Myod1 --budget zero --method SetTransformer --upstream upstream --out runs --check
python training/run.py --panel work/panel1 --case GSE211862_Myod1 --budget zero --method SetTransformer --upstream upstream --out runs
```

`--check` 读取真实划分、核对目标可见性并加载适配器。三个集合模型还会在初始化时计算非目标验证 RMSE。最后一条命令执行参数更新、验证选点和测试，结果写入 `runs/panel1/SetTransformer/GSE211862_Myod1/zero/`。改用 `--budget few10` 可跑同一目标的少测。以 NAM 为方法时直接运行 `run.py` 即可，NAM 使用本项目按论文 ExU 编写的多输出实现。

每个数据集有 4 个三靶组合。每组按 3 个目标轮换，每个目标各跑 2 个预算。准备命令覆盖所需目标后可逐个调用同一入口。正式结果中的部分历史检查点通过划分和效应校验后复用。从本仓库开始的新训练按该折配置拟合，以验证选取的权重进行预测。

逐折查看用哪个验证指标选取模型的权重，以及训练何时停止。[逐折验证曲线与选点理由](../learning-curves/selection/README.md)

## 各方法的训练与选点

| `--method` | 计算设备 | 本实验训练方式 | 选取检查点 |
|---|---|---|---|
| JanossyPooling | CPU | 作者 LSTM 分支，训练打乱靶点顺序，推理枚举排列。用绝对误差学习效应 | 非目标验证 RMSE 最低，停滞 100 步 |
| SetTransformer | CPU | 作者两层 SAB 和单种子 PMA，预测条件平均效应，用绝对误差训练 | 非目标验证 RMSE 最低，停滞 100 步 |
| NAM | CPU | 每个靶点一个 ExU 分支，多输出表达变化。均方误差加分支输出惩罚 | 非目标验证 RMSE 最低，停滞 150 步 |
| LatentAdditive | CPU | PerturBench 原生潜空间组合模型与高斯重建，batch 128，Adam 学习率 0.0003 | 非目标验证重建损失最低，耐心 50 轮 |
| scLAMBDA | CPU | 原 Net、互信息估计与重建损失。组合使用各靶点的人类同源基因语义向量之和 | 每 10 轮检查非目标验证效应 Pearson，至少训练 200 轮；连续 50 轮无改善则结束 |
| Scouter | CUDA | 作者 ScouterModel 与方向敏感损失，使用同一套 GenePT 同源向量 | 非目标验证损失，改善阈值 0.001，耐心 5 轮 |
| SAMS-VAE | CUDA | library-NB、correlated guide、5 个粒子，原负 ELBO | 每 100 更新检查验证损失。至少 100 次检查、耐心 30 次 |
| CRADLE-VAE | CUDA | 稀疏效应、质量标签及训练内反事实参照；保留数值修复和 float64 损失累加 | 每轮验证损失。至少 50 次检查、耐心 50 次 |
| PerturbedVAE | 正式拟合使用 CUDA，也可在 CPU 运行 | 三维扰动条件，原生重建、两个 KL 项、状态对齐和稀疏约束，batch 64，Adam 初始学习率 0.0001 | 第 46 轮起取完整系数下非目标验证损失的首次最低值，连续 20 轮无严格改善即停，上限 150 轮 |
| CellCap | CPU | 作者 50 个反应程序、负二项重建和对抗目标，以真实多靶设计和捕获批次为输入 | 每轮验证重建。至少 50 次检查、耐心 50 次 |
| scDisInFact | CUDA | 每个靶点独立二值标签，原模型的两段优化；`predict_counts` 查询目标组合 | 每轮验证 NB 重建。至少 101 次检查、耐心 50 次 |

三个集合方法在第 1 步和此后每 10 步检查验证集。SAMS-VAE、CRADLE-VAE、CellCap 和 scDisInFact 的早停以相对改善 `1e-4` 判断是否继续，但检查点按原始验证值的最小值选择。已知单靶 A 的隐藏表达只在最终评分时进入读取路径。各方法的验证量与测试用的 ATE-Pearson 可以不同。[简单基线的定义和复算入口](../baselines/README.md)

## 复现 PerturbedVAE

在同一个冻结三靶组合中，依次把 A、B、C 分别作为待恢复的目标。下例使用已准备的第一组 Myod1 零测数据。把预算换成 `few10` 即可复现同一目标的少测实验。

```shell
python training/fetch_sources.py --methods PerturbedVAE --to upstream
python training/run.py --panel work/panel1 --case GSE211862_Myod1 --budget zero --method PerturbedVAE --upstream upstream --out runs --check
python training/run.py --panel work/panel1 --case GSE211862_Myod1 --budget zero --method PerturbedVAE --upstream upstream --out runs
```

`--check` 在 CPU 上使用一个真实扰动小批次计算损失和梯度，再运行非目标验证和对照预测，共执行 0 次优化器更新。正式训练优先使用可用的 CUDA 设备。训练每轮记录带退火权重的损失与固定完整权重的验证损失，二者在退火期间采用不同权重。选点之后才读取公开折的目标测试表达。每批 2,500 对预测使用相同的训练对照和相同的随机潜变量，得到只开目标与全关两种状态的平均表达差。输出保存在 `runs/panel1/PerturbedVAE/GSE211862_Myod1/zero/`。[模型和训练参数](pvae_config.json) · [作者源码校验值](pvae_source_hashes.json)

### 同一检查点在 CPU 与 CUDA 上的预测

正式表报告 CUDA 生成的预测。下面两次复核使用同一轮已选权重、同一批训练对照和相同随机种子（19101），在 CPU 上重新生成每批 2,500 对样本。每一折在 CPU 上连续重放两次，全部 2,000 个基因的预测逐项相同。切换计算设备后，即使使用相同种子，抽到的潜变量也可能变化。

| 第 1 组三靶，零测 | 已选轮 | 两设备预测效应向量之间的 Pearson | 对实测的 ATE-Pearson（CUDA / CPU） | 对实测的 Top20 Pearson（CUDA / CPU） |
| --- | ---: | ---: | ---: | ---: |
| GSE211862，Ascl1 | 149 | 0.9920 | −0.0065 / 0.0840 | −0.1617 / 0.3367 |
| GSE90063，Stat3 | 149 | 0.9840 | −0.0023 / −0.0114 | 0.4296 / 0.3756 |

第三列比较 CPU 与 CUDA 生成的预测。后两列分别将预测与相同的实测效应比较。两个目标的全基因预测与实测相关性都较弱。在 Ascl1 上，换设备后 Top20 Pearson 跨过了零，因此这一折对强效基因方向的判断依赖具体的生成结果。

## 上游代码与运行环境

`fetch_sources.py` 按固定的上游 Git 提交检出所需模型。已有目录会检查提交号以及受版本控制的文件是否与该提交一致。仓库保存本项目的训练循环、数据接口、提前停止和生成预测的适配代码，上游源码保留在各作者的仓库及许可证下。[十个上游仓库及精确版本](upstreams.json)

实测环境为 Python 3.9.25、PyTorch 2.8.0、torchvision 0.23.0；GPU 使用 CUDA 12.8 对应构建。基础包见 `requirements.txt`。CellCap、CRADLE-VAE 和 SAMS-VAE 所用的单细胞与变分模型依赖见 `requirements-vae.txt`。建议分虚拟环境安装。GPU 环境先安装配套的 torch 和 torchvision，然后安装需求文件。此次发布在原实验环境验证代码和模型，尚未在全新虚拟环境逐种验证安装。[基础依赖](requirements.txt) · [VAE 依赖](requirements-vae.txt)

scLAMBDA 和 Scouter 还需要作者公开的 `GPT_3_5_gene_embeddings_3-large.pickle`。从作者文件夹下载后用下方命令校验 SHA-256、取出对应的人类向量。映射优先采用 MGI 一对一同源关系，有多个候选时用原研究中预先固定的同名同源选择。两种方法使用 3,072 维向量。函数在未校验文件内容前不会反序列化。[作者文件夹](https://drive.google.com/drive/folders/1koperOkF4SfGt9aJgJ1yiQnmDY6zKvLV) · [MGI 同源表](https://www.informatics.jax.org/downloads/reports/)

```shell
python training/prepare_genept.py raw/GPT_3_5_gene_embeddings_3-large.pickle work/genept_targets.npz
python training/fetch_sources.py --methods scLAMBDA --to upstream
python training/run.py --panel work/panel1 --case GSE211862_Myod1 --budget zero --method scLAMBDA --upstream upstream --genept work/genept_targets.npz --out runs
```

## 训练产物及核验

`history.csv` 记录训练目标与实际验证记录，`best.pt` 保存选中权重，`paired_vectors.npz` 中的 `prediction` 和 `truth` 为同一组 2,000 个基因的预测和实测效应。各方法的原始损失含义与单位不同。测试指标在 `metrics.json` 的 `main` 项中，包括全基因的 Pearson、标准 R² 以及按实测绝对效应选出的 Top20 Pearson 和 R²。训练创建的新检查点可以从本次输出目录继续使用，旧项目检查点使用旧版本的指纹。

发布时，用这里的数据准备代码重新生成第一组三靶的 Myod1 零测输入。该折有 2,801 个训练细胞、597 个验证细胞和 0 个可见目标单靶训练细胞。十条适配入口均通过真实数据读取及相应的模型加载检查。另在本机分别读取原实验按验证选出的十份检查点，用新输入重新计算该折的 2,000 维预测。十法相对原存档逐基因绝对差最大值小于 0.000000043。此核验覆盖一个目标、一个预算的推理和计分；本次发布没有重新执行 480 次长训练。公开图表来自已归档的训练和评估结果。权重文件由读者运行训练命令生成。[逐方法核验和参考向量哈希](checkpoint-replay.json)
