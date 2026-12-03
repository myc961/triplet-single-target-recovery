# 从 GEO 计数重建三靶轮换数据

一次实验只选一个三靶组合。保留该组的对照、三个单靶、三个双靶及三靶细胞。每次拟合把组内一个靶点设为单靶恢复目标，另外两靶可以提供搭档证据。两个数据集分别计算。组间有相同靶点和部分相同细胞。

| 组别 | GSE90063（该组细胞数） | GSE211862（该组细胞数） |
|---|---|---|
| 1 | Nfkb1、Stat1、Stat3（7,543） | Ascl1、Myod1、Pou5f1（4,478） |
| 2 | Nfkb1、Rel、Stat1（7,528） | Ascl1、Hnf1a、Pou5f1（4,314） |
| 3 | Nfkb1、Spi1、Stat1（7,031） | Hnf1a、Myod1、Pou5f1（4,224） |
| 4 | Maff、Nfkb1、Stat1（6,742） | Ascl1、Hnf1a、Myod1（3,911） |

GSE90063 使用 GSM2396857 未刺激的小鼠骨髓来源树突细胞。用作者的 guide–barcode 表匹配表达矩阵，只把确实检测到非靶向 guide 且没有靶向 guide 的细胞编码为对照。GSE211862 使用重复 1 的小鼠胚胎成纤维细胞，限 48 小时。按作者的 `inferred_category_real` 识别过表达的转录因子，保留报告载体但不含目标因子的细胞作对照，并排除未转染细胞；Oct4 使用基因名 Pou5f1。[GSE90063 原始样本](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSM2396857) · [GSE211862 原始研究](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE211862)

GSE90063 第一组沿用已有实验的三靶组合。GSE211862 第一组优先选七类非对照条件中最小细胞数最高的组合。后续三个组都排除第一组，再按同一覆盖标准排序；并列时依次取细胞数变异系数较低、总数较大和字母顺序靠前的组合。选择只使用实测条件标签和数量。每个组合的七类非对照和对照数量都列在 [manifest.json](manifest.json) 的 `condition_counts` 字段中。

## 两种预算怎样划分？

* **零测**将目标单靶的所有细胞排除在拟合和选点之外。训练仍可看到带有该靶的双靶与三靶细胞。
* **少测**只额外开放目标单靶候选训练池的约 10%。例如第一组 GSE90063 的 Stat3 有 1,174 个单靶细胞，按批次划出 819 个候选，少测实际使用其中 78 个。两个预算在同一批 355 个独立于训练的目标细胞上评价。
* **验证**从非目标单靶、双靶、三靶和对照条件中留出。GSE90063 按“条件 × 捕获批次”划分，GSE211862 在一个批次内按条件分。各层约 70% 训练、15% 验证，其余保留。逐条固定的测试 ID 与训练行均可离线检查。

`rows.npz` 中的 `zero`、`few10` 是两种训练行，`val` 是选点行，`test` 是两种预算共享的最终评分行。`pool` 是有资格进入少测训练的目标单靶，`added` 是其中实际加入的子集。`all_hidden` 覆盖所有目标单靶，在少测条件下包括已开放的细胞，最终预算比较一定使用 `test`。`panel` 定位 2,000 个评估基因。所有行号从 0 开始，对应同面板同数据集的 `*_cells.tsv.gz` 的数据行顺序，表中有原始 GEO 矩阵位置及细胞 ID。[实际划分与细胞索引](frozen/)

## 从仓库根目录运行

需要 Python 3.9 或更高版本与依赖包，并为输出目录预留空间。运行下面前两条即可离线重算分组及划分，检查 24 个目标折的候选池、训练/验证互斥、预算嵌套、固定测试、文件指纹和基因数。

```sh
python -m pip install -r protocol/requirements.txt
python protocol/prepare.py --verify
```

以下命令重建第一组 Myod1 的一次输入。运行时下载与输出目录由用户选择，在有写权限的磁盘执行。

```sh
python protocol/fetch.py --dataset GSE211862 --out work/geo
python protocol/prepare.py --raw work/geo --out work --panel 1 --case GSE211862_Myod1
```

重建 GSE90063 的 Stat3 可执行：

```sh
python protocol/fetch.py --dataset GSE90063 --out work/geo
python protocol/prepare.py --raw work/geo --out work --panel 1 --case GSE90063_Stat3
```

如需某一面板的六个目标折，先对两套数据运行 `python protocol/fetch.py --out work/geo`，再省略 `--case`。依次指定 `--panel 1`、`2`、`3`、`4` 即可重建四组；同一面板的准备命令请顺序执行，共用的索引文件会更新。GSE211862 也可提供已解压且保持相同文件主名的 H5AD，将核对其解压 SHA-256。[原始文件、下载地址与指纹](sources.json)

## 输出与核验

* `work/panel1/protocol` 下含训练程序读取的 `cases.json`、`frozen.json` 和原始冻结的 `rows.npz`。请在最终使用的工作目录生成这些文件，索引会记下重建后数据的位置。
* `work/panel1/data/GSE211862_Myod1` 下含原始计数、自然对数归一化表达、靶点编码、细胞与基因名、QC 及行索引。GSE90063 按全部 17,515 个基因总计数归一至 10,000 后取 log1p，再按冻结的 2,000 列评价。GSE211862 先取该折的 2,000 个基因，以该面板总计数归一至 10,000 后取 log1p。跨数据集直接比较效应数值时应保留这个尺度差异。
* 提供历史实验冻结的基因索引、训练零测池所得的归一化统计量与 QC 标记，确保不同预算使用共同的输入标准。GSE90063 把组内三靶优先纳入特征，再按训练细胞方差补齐；GSE211862 按训练方差选取。整个发布目录只包含轻量划分记录、基因和摘要，表达矩阵由 GEO 原文件重建。


发布核验已用本地缓存的 GEO 原始文件逐一重建 24 个折。重建的计数矩阵、归一化表达、细胞 ID、批次与条件、基因顺序、靶点编码、QC 标记以及训练和评价行号均与对应实验输入逐元素相同。
