"""Build the triplet-level result tables with Python's standard library."""
import argparse
import csv
import json
import math
from collections import defaultdict
from pathlib import Path
from statistics import fmean

HERE = Path(__file__).resolve().parent
METRICS = ("ate_pearson", "ate_r2", "top20_pearson", "top20_r2")
DATASETS = ("GSE90063", "GSE211862")
BUDGETS = {"zero": "零测", "few10": "少测 10%"}
NAMES = {
    "LatentAdditive": "PerturBench LatentAdditive",
    "SetTransformer": "Set Transformer",
    "JanossyPooling": "Janossy Pooling",
    "TrainMean": "训练条件平均效应",
    "PartnerSubtraction": "双靶减搭档",
    "TripleMinusPair": "三靶减搭档双靶",
    "TripleCorrection": "三靶校正",
    "Zero": "零效应",
    "ObservedFewMean": "可见单靶均值",
}


def read_csv(name):
    with (HERE / name).open(encoding="utf-8", newline="") as stream:
        return list(csv.DictReader(stream))


def compute():
    groups = defaultdict(dict)
    for row in read_csv("per_target.csv"):
        key = (row["dataset"], row["budget"], row["method"], int(row["panel"]))
        if row["target"] in groups[key]:
            raise ValueError(f"Duplicated target in {key}: {row['target']}")
        groups[key][row["target"]] = row

    manifest = json.loads((HERE.parent / "protocol" / "manifest.json").read_text(encoding="utf-8"))
    result = []
    for summary in read_csv("summary.csv"):
        dataset, budget, method = (summary[k] for k in ("dataset", "budget", "method"))
        panel_rows = []
        for panel in range(1, 5):
            key = (dataset, budget, method, panel)
            targets = groups.pop(key)
            frozen = manifest[f"panel{panel}"]
            first = next(iter(targets))
            atoms = frozen[f"{dataset}_{first}"]["atoms"]
            if len(atoms) != 3 or set(atoms) != set(targets):
                raise ValueError(f"Targets disagree with the frozen triplet: {key}")
            record = dict(dataset=dataset, budget=budget, panel=panel,
                          target_1=atoms[0], target_2=atoms[1], target_3=atoms[2],
                          method=method, category=summary["category"])
            for metric in METRICS:
                values = [float(targets[t][metric]) for t in atoms if targets[t][metric] != ""]
                if not all(map(math.isfinite, values)):
                    raise ValueError(f"Non-finite value: {key}, {metric}")
                record[f"{metric}_n"] = len(values)
                record[metric] = fmean(values) if len(values) == 3 else None
            panel_rows.append(record)

        for metric in METRICS:
            means = [r[metric] for r in panel_rows]
            expected = summary[metric]
            if any(v is None for v in means):
                matches = expected == ""
            else:
                matches = expected != "" and math.isclose(fmean(means), float(expected), abs_tol=1e-10, rel_tol=1e-10)
            if not matches:
                raise ValueError(f"Published macro-average differs: {dataset}, {budget}, {method}, {metric}")
        result.extend(panel_rows)
    if groups:
        raise ValueError(f"Unexpected method or setting in per_target.csv: {list(groups)[:3]}")
    return result


def sort_key(row):
    pearson = row["ate_pearson"]
    return (DATASETS.index(row["dataset"]), tuple(BUDGETS).index(row["budget"]), row["panel"],
            row["category"] != "model", -(pearson if pearson is not None else -math.inf), row["method"])


def report(rows):
    lines = ["# 每组三靶分别还原后的平均结果", "",
             "每张小表对应一个数据集、一种预算和一组三个靶点。以 Nfkb1、Stat1、Stat3 为例，三个基因分别作为预测目标，各自训练和测试。表内的 ATE-Pearson 是这三次 Pearson 的算术平均，每个靶点占三分之一。其他三项指标用同样的办法计算。部分靶点会跨组出现，组间观测可有重叠。", "",
             "四项指标均越高越好。模型与基线分开按组内 ATE-Pearson 排序。末列按表头顺序列出四项指标各自的有效靶点数；一项指标少于三个有效值时，该格留空。零效应基线预测恒定，Pearson 无定义，但仍可计算 R²。少测预算开放候选训练池约 10% 的目标单靶细胞，零测与少测共用固定测试细胞。", "",
             "[逐靶分数](per_target.csv) · [逐组平均 CSV](panel_means.csv) · [跨四组总表和基线定义](README.md) · [复算代码](build_panel_means.py)", ""]
    for dataset in DATASETS:
        for budget in BUDGETS:
            lines.append(f"- [{dataset} · {BUDGETS[budget]}](#{dataset.lower()}-{budget})")
    for dataset in DATASETS:
        for budget, label in BUDGETS.items():
            lines += ["", f'<a name="{dataset.lower()}-{budget}"></a>', "", f"## {dataset} · {label}", ""]
            for panel in range(1, 5):
                data = [r for r in rows if (r["dataset"], r["budget"], r["panel"]) == (dataset, budget, panel)]
                targets = "、".join(data[0][f"target_{n}"] for n in (1, 2, 3))
                lines.extend([f"### 第 {panel} 组　{targets}", "",
                              "| 类型 | 方法或基线 | ATE-Pearson ↑ | ATE-R² ↑ | Top20 Pearson ↑ | Top20 R² ↑ | 有效靶点数 |",
                              "|---|---|---:|---:|---:|---:|---:|"])
                for row in data:
                    kind = "模型" if row["category"] == "model" else "基线"
                    scores = [f"{row[m]:.4f}" if row[m] is not None else "" for m in METRICS]
                    valid = " / ".join(str(row[f"{m}_n"]) for m in METRICS)
                    lines.append("| " + " | ".join([kind, NAMES.get(row["method"], row["method"]), *scores, valid]) + " |")
                lines.append("")
    return "\n".join(lines).rstrip() + "\n"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, default=HERE, help="Output directory (default: results)")
    args = parser.parse_args()
    rows = sorted(compute(), key=sort_key)
    args.out.mkdir(parents=True, exist_ok=True)
    fields = ["dataset", "budget", "panel", "target_1", "target_2", "target_3", "method", "category",
              *METRICS, *(f"{m}_n" for m in METRICS)]
    with (args.out / "panel_means.csv").open("w", encoding="utf-8", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=fields, lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)
    with (args.out / "panel_means.md").open("w", encoding="utf-8", newline="\n") as stream:
        stream.write(report(rows))
    print(f"Verified and wrote {len(rows)} triplet-level results across 16 tables.")


if __name__ == "__main__":
    main()
