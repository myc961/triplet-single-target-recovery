"""Read the Myod1 zero-budget example from the two figure-source CSVs."""

import csv
from pathlib import Path


data = Path(__file__).resolve().parents[1] / "data"
metrics = ("ate_pearson", "ate_r2", "top20_pearson", "top20_r2")
example = {"dataset": "GSE211862", "panel": "1", "budget": "zero", "target": "Myod1"}
methods = {"LatentAdditive", "scLAMBDA", "SetTransformer", "PartnerSubtraction"}

print("GSE211862 | panel 1 | Myod1 | zero")
print("method", "ATE-Pearson", "ATE-R²", "Top20 Pearson", "Top20 R²", sep="\t")
with (data / "tidy_scores.csv").open(encoding="utf-8-sig", newline="") as file:
    for row in csv.DictReader(file):
        if row["method"] in methods and all(row[k] == v for k, v in example.items()):
            method = "双靶减搭档 (PartnerSubtraction)" if row["method"] == "PartnerSubtraction" else row["method"]
            print(method, *(f"{float(row[k]):.4f}" for k in metrics), sep="\t")

print("\nmethod", "checkpoint", "validation metric", "value", sep="\t")
with (data / "example_history.csv").open(encoding="utf-8-sig", newline="") as file:
    for row in csv.DictReader(file):
        if int(row["epoch"]) == int(row["best_epoch"]):
            checkpoint = f'{row["epoch"]} {row["x_unit"]}'
            print(row["method"], checkpoint, row["val_metric_name"],
                  f'{float(row["val_metric"]):.4f}', sep="\t")
