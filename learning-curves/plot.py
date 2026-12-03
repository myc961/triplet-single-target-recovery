"""Draw a recorded checkpoint trace using only published scalar logs."""
import argparse
import csv
import gzip
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

HERE = Path(__file__).resolve().parent
KEY = ("dataset", "panel", "target", "budget", "method")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--dataset", default="GSE211862")
    parser.add_argument("--panel", type=int, choices=range(1, 5), default=1)
    parser.add_argument("--target", default="Myod1")
    parser.add_argument("--method", default="SAMS-VAE")
    parser.add_argument("--budget", choices=["zero", "few10"], default="zero")
    parser.add_argument("--output", type=Path, default=Path("learning-curve.png"))
    args = parser.parse_args()
    key = (args.dataset, str(args.panel), args.target, args.budget, args.method)
    def matches(row):
        return tuple(row[name] for name in KEY) == key

    with (HERE / "runs.csv").open(encoding="utf-8", newline="") as stream:
        run = next((r for r in csv.DictReader(stream) if matches(r)), None)
    if run is None:
        parser.error("No run matches these options. See learning-curves/runs.csv for valid combinations.")
    with gzip.open(HERE / "history.csv.gz", "rt", newline="", encoding="utf-8") as stream:
        rows = [r for r in csv.DictReader(stream) if matches(r)]

    if len(rows) != int(run["records"]):
        raise ValueError("History length differs from the run manifest")
    steps = [int(r["iteration"]) for r in rows]
    loss = [float(r["training_value"]) for r in rows]
    valid = [r for r in rows if r["validation_value"]]
    vx = [int(r["iteration"]) for r in valid]
    vy = [float(r["validation_value"]) for r in valid]
    selected = int(run["selected"])
    fig, axes = plt.subplots(2, 1, figsize=(8.4, 5.8), sharex=True, layout="constrained")
    fig.suptitle(f"{args.method}  ·  {args.dataset}  ·  {args.target}\n"
                 f"Triplet {args.panel}  |  {'0%' if args.budget == 'zero' else '10%'} single-target budget",
                 color="#173447", fontweight="bold")
    axes[0].plot(steps, loss, color="#16786e", linewidth=1.5)
    axes[0].set_ylabel("Training objective")
    if len(valid) == len(rows):
        axes[1].plot(vx, vy, color="#a34f28", linewidth=1.5)
    else:
        axes[1].scatter(vx, vy, color="#a34f28", s=15)
    axes[1].plot(selected, vy[vx.index(selected)], "D", markerfacecolor="white",
                 markeredgecolor="#173447", label=f"Selected {run['unit']} {selected:,}")
    axes[1].set_ylabel(run["validation_label"])
    axes[1].set_xlabel(run["unit"].capitalize())
    axes[1].legend(frameon=False)
    for ax in axes:
        ax.axvline(selected, linestyle=":", color="#74838a", linewidth=1)
        ax.grid(axis="y", alpha=.18)
        ax.spines[["right", "top"]].set_visible(False)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(args.output, dpi=180)
    plt.close(fig)
    print(args.output)


if __name__ == "__main__":
    main()
