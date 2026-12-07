"""Recalculate all published triplet-recovery metrics from held-out effect vectors.

Usage: python results/verify_scores.py [--write-to OUTPUT_DIRECTORY]
Requires Python 3.9+ and NumPy. Reads only the files beside this script.
"""
import argparse
import csv
from collections import Counter, defaultdict
from pathlib import Path
from statistics import fmean

import numpy as np


ROOT = Path(__file__).resolve().parent
METRICS = ("ate_pearson", "ate_r2", "top20_pearson", "top20_r2")
SETS = ("GSE90063", "GSE211862")
KEYS = ("panel", "dataset", "budget", "target", "method")


def read(name):
    with (ROOT / name).open(encoding="utf-8", newline="") as file:
        return list(csv.DictReader(file))


def write(path, rows):
    with path.open("w", encoding="utf-8", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=rows[0].keys(), lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)


def score(prediction, truth):
    def metrics(x, y):
        variance = ((y - y.mean()) ** 2).sum()
        pred_variance = ((x - x.mean()) ** 2).sum()
        pearson = float(np.corrcoef(x, y)[0, 1]) if min(pred_variance, variance) > 1e-20 else None
        r2 = float(1 - ((x - y) ** 2).sum() / variance) if variance > 1e-20 else None
        return pearson, r2

    if not np.all(np.isfinite(prediction)) or not np.all(np.isfinite(truth)):
        raise ValueError("Nonfinite effect vector")
    # This order and tie handling match the benchmark reporter exactly.
    strongest = np.argsort(np.abs(truth), kind="stable")[-20:]
    return dict(zip(METRICS, metrics(prediction, truth) + metrics(prediction[strongest], truth[strongest])))


def compare(observed, reference, label):
    for metric in METRICS:
        actual = observed[metric]
        expected = reference[metric]
        if actual is None and expected == "":
            continue
        if expected == "" or actual is None or not np.isclose(actual, float(expected), atol=1e-10, rtol=1e-10):
            raise ValueError(f"{label}: {metric}: recalculated {actual}, published {expected}")


def recalculate():
    rows = read("per_target.csv")
    if len(rows) != 792 or len({tuple(r[k] for k in KEYS) for r in rows}) != len(rows):
        raise ValueError("Incomplete or duplicated row keys")
    groups = defaultdict(lambda: defaultdict(list))
    for dataset in SETS:
        records = [r for r in rows if r["dataset"] == dataset]
        with np.load(ROOT / f"{dataset}_effects.npz", allow_pickle=False) as archive:
            predictions = archive["prediction"]
            truths = archive["truth"]
            if predictions.shape != (len(records), 2000) or truths.ndim != 2 or truths.shape[1] != 2000:
                raise ValueError(f"Unexpected vector dimensions in {dataset}")
            if sorted(int(r["prediction_row"]) for r in records) != list(range(len(records))):
                raise ValueError(f"Incomplete prediction index in {dataset}")
            for row in records:
                base = int(row["truth_row"])
                if not 0 <= base < len(truths):
                    raise ValueError(f"Invalid truth index in {dataset}")
                actual = score(predictions[int(row["prediction_row"])], truths[base])
                compare(actual, row, tuple(row[k] for k in KEYS))
                row.update(actual)
                group = (dataset, row["budget"], row["method"])
                groups[group][row["panel"]].append(actual)
    reference = read("summary.csv")
    if len(groups) != 66 or len(reference) != 66:
        raise ValueError("Unexpected number of aggregate rows")
    for row in reference:
        key = tuple(row[k] for k in ("dataset", "budget", "method"))
        panels = groups.pop(key)
        if set(panels) != {"1", "2", "3", "4"} or any(len(items) != 3 for items in panels.values()):
            raise ValueError(f"Incomplete panel or target coverage: {key}")
        actual = {}
        for metric in METRICS:
            pooled = [[r[metric] for r in panel] for panel in panels.values()]
            actual[metric] = (fmean(fmean(values) for values in pooled)
                              if all(x is not None for values in pooled for x in values) else None)
        compare(actual, row, key)
        row.update(actual)
    if groups:
        raise ValueError("Unmatched aggregate groups")
    return rows, reference


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--write-to", type=Path, help="Create two recalculated CSVs here")
    args = parser.parse_args()
    rows, summaries = recalculate()
    if args.write_to:
        args.write_to.mkdir(parents=True, exist_ok=True)
        write(args.write_to / "recalculated_per_target.csv", rows)
        write(args.write_to / "recalculated_summary.csv", summaries)
    origins = Counter(r["origin"] for r in rows)
    print(f"Verified {len(rows)} target-level rows ({len(rows) - origins['baseline']} model, {origins['baseline']} baseline) and {len(summaries)} macro rows.")


if __name__ == "__main__":
    main()
