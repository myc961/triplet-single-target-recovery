"""Create per-triplet result pages from the released target-level scores.

Run from any directory with Python 3.9+. Requires only the standard library.
"""
import csv
import math
from collections import defaultdict
from pathlib import Path
from statistics import fmean

OUT = Path(__file__).resolve().parent
RESULTS = OUT.parent
DATASETS = ("GSE90063", "GSE211862")
BUDGETS = {"zero": "零测", "few10": "少测 10%"}
METRICS = ("ate_pearson", "ate_r2", "top20_pearson", "top20_r2")
MODELS = {
    "PerturbedVAE": "PerturbedVAE",
    "SAMS-VAE": "SAMS-VAE", "CRADLE-VAE": "CRADLE-VAE", "CellCap": "CellCap",
    "scDisInFact": "scDisInFact", "scLAMBDA": "scLAMBDA", "Scouter": "Scouter",
    "LatentAdditive": "PerturBench LatentAdditive", "SetTransformer": "Set Transformer",
    "JanossyPooling": "Janossy Pooling", "NAM": "NAM",
}
BASELINES = {
    "TrainMean": "训练条件平均效应", "PartnerSubtraction": "双靶减搭档",
    "TripleMinusPair": "三靶减搭档双靶", "TripleCorrection": "三靶校正",
    "Zero": "零效应", "ObservedFewMean": "可见单靶均值",
}


def read_rows(filename):
    with (RESULTS / filename).open(encoding="utf-8-sig", newline="") as stream:
        return list(csv.DictReader(stream))


def mean_of_three(values):
    # Keeping an undefined component undefined preserves the full, equal-weight estimand.
    return fmean(map(float, values)) if all(v != "" for v in values) else None


def display(value):
    return "—" if value is None or value == "" else f"{float(value):.4f}"


def filename(dataset, panel, budget):
    return f"{dataset}-panel{panel}-{budget}.md"


def write_text(name, content):
    (OUT / name).write_bytes((content.rstrip() + "\n").encode("utf-8"))


def build():
    rows = read_rows("per_target.csv")
    reference = read_rows("summary.csv")
    groups = defaultdict(dict)
    panel_targets = defaultdict(set)
    for r in rows:
        key = (r["dataset"], int(r["panel"]), r["budget"], r["method"])
        if r["target"] in groups[key]:
            raise ValueError(f"Duplicate row for {key}, {r['target']}")
        groups[key][r["target"]] = r
        panel_targets[key[:2]].add(r["target"])
    full_rows = []
    means = {}
    pages = {}
    index = ["# 三靶组合的逐靶结果", "",
             "点选一个数据集、一个三靶组合和一种单靶测量预算。每个方法先列三次轮换的单靶分数，紧跟一行三靶等权平均；点一个模型的靶点名称，可查看该条分数对应的训练与验证曲线。简单基线直接从训练细胞估计效应，没有参数优化曲线。", "",
             "| 数据集 | 三靶组合 | 组内三个靶点 | 零测 | 少测 10% |", "|---|---:|---|---|---|"]
    for dataset in DATASETS:
        for panel in range(1, 5):
            targets = sorted(panel_targets[dataset, panel])
            if len(targets) != 3:
                raise ValueError(f"Expected 3 targets in {dataset} / {panel}")
            files = {b: filename(dataset, panel, b) for b in BUDGETS}
            index.append(f"| {dataset} | 第 {panel} 组 | {'、'.join(targets)} | "
                         f"[看零测]({files['zero']}) | [看少测]({files['few10']}) |")
            for budget, budget_label in BUDGETS.items():
                other = "zero" if budget == "few10" else "few10"
                lines = [f"# {dataset} · 第 {panel} 组三靶 · {budget_label}", "",
                         f"本组的三个靶点为 **{'、'.join(targets)}**，每个靶点轮流作为一次预测目标。点模型表里的靶点名可打开该次训练与验证曲线。粗体行是上面三行未取整分数的等权算术平均，四项指标均越高越好。", "",
                         f"[切换到同一组合的{BUDGETS[other]}]({files[other]}) · "
                         "[其他三靶组合](README.md) · [四组汇总](../README.md) · "
                         "[指标和基线公式（含负分实例）](../formulas.md) · [未取整数据](scores_by_triplet.csv)"]
                for category, names in (("模型", MODELS), ("简单基线", BASELINES)):
                    lines.extend(["", f"## {category}", "",
                                  "| 方法 | 本次还原的靶点 | ATE-Pearson ↑ | ATE-R² ↑ | Top20 Pearson ↑ | Top20 R² ↑ |",
                                  "|---|---|" + "---:|" * len(METRICS)])
                    for method, label in names.items():
                        if method == "ObservedFewMean" and budget == "zero":
                            continue
                        key = dataset, panel, budget, method
                        if sorted(groups[key]) != targets:
                            raise ValueError(f"Missing target(s) for {key}")
                        three = [groups[key][t] for t in targets]
                        prefix = [dataset, panel, budget, method]
                        for i, row in enumerate(three):
                            vals = [row[k] for k in METRICS]
                            full_rows.append(prefix + ["target", row["target"]] + vals)
                            target = row["target"]
                            if method in MODELS:
                                image = f"../../learning-curves/plots/{method}/{dataset}/panel{panel}/{target}-{budget}.png"
                                target = f"[{target}]({image})"
                            cells = [label if i == 0 else "", target] + [display(v) for v in vals]
                            lines.append("| " + " | ".join(cells) + " |")
                        avg = [mean_of_three([r[k] for r in three]) for k in METRICS]
                        means[key] = avg
                        full_rows.append(prefix + ["triplet_mean", ""] + avg)
                        cells = ["", "**三靶平均**"] + [f"**{display(v)}**" for v in avg]
                        lines.append("| " + " | ".join(cells) + " |")
                lines.extend(["", "零效应基线的预测在所有基因上恒为零，因此两项 Pearson 均无定义，表中记作「—」。"])
                if budget == "zero":
                    lines.append("零测没有开放目标单靶训练细胞，因此此页包含五条可计算的基线。")
                pages[files[budget]] = "\n".join(lines)
    if set(means) != set(groups) or len(rows) != 792 or len(means) != 264 or len(pages) != 16:
        raise ValueError("Coverage differs from the released design")
    if len(reference) != len({(d, b, m) for d, _, b, m in means}):
        raise ValueError("Summary coverage differs")
    for ref in reference:
        for i, metric in enumerate(METRICS):
            values = [means[ref["dataset"], p, ref["budget"], ref["method"]][i] for p in range(1, 5)]
            if any(v is None for v in values):
                assert ref[metric] == "", (ref, metric)
            else:
                assert math.isclose(fmean(values), float(ref[metric]), abs_tol=1e-12, rel_tol=1e-12), (ref, metric)
    index.extend(["", "## 怎样读这组表", "",
                  "[四项指标和六条基线的公式，以及 SAMS-VAE 的负分实例](../formulas.md)", "",
                  "每个靶点的四项分数都来自该折固定的真实单靶测试细胞。零测隐藏该靶全部单靶训练和验证细胞；少测在候选训练池开放约 10%，两种预算使用同一组测试细胞。Top20 指该次测试中实测绝对效应最大的 20 个基因。", "",
                  "每个三靶组合有三个单靶分数，各占三分之一。四组汇总时，每组再各占四分之一。同一基因可能出现在另一个三靶组合里，表格保留其数据集、组号、预算和搭档信息；跨组合会共享部分细胞，不能把所有靶次当成独立生物重复。", "",
                  "16 张分表共含 528 条模型评分、264 条基线评分和 264 行组均值。网页保留四位小数，CSV 保留逐靶原始数值精度及未取整组均值。缺失或未定义的分数在网页显示「—」、在 CSV 留空；只要组三靶中有一项指标无法计算，该项三靶平均也留空。", "",
                  "[全部 1056 行逐靶数据与组均值 CSV](scores_by_triplet.csv) · [原始 792 行逐靶评分](../per_target.csv) · [四组汇总结果](../README.md) · [从预测向量复算四项指标](../verify_scores.py)", "",
                  "用 Python 3 在仓库根目录运行以下命令，可重新生成这 16 张分表，并检查每列四组均值是否复原正式汇总表的分数。", "",
                  "```shell", "python results/triplets/build.py", "```"])
    for name, contents in pages.items():
        write_text(name, contents)
    write_text("README.md", "\n".join(index))
    with (OUT / "scores_by_triplet.csv").open("w", encoding="utf-8", newline="") as stream:
        writer = csv.writer(stream, lineterminator="\n")
        writer.writerow(["dataset", "panel", "budget", "method", "row_type", "target", *METRICS])
        writer.writerows(full_rows)
    print(f"{len(pages)} pages, {len(rows)} target rows, {len(means)} triplet means; "
          f"verified {len(reference)} four-triplet summary rows.")


if __name__ == "__main__":
    build()
