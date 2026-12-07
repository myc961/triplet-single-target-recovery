"""Render one training/validation trace, or publish the full gallery with --all."""
import argparse
import csv
import gzip
import math
import os
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.backends.backend_pdf import PdfPages
from matplotlib.lines import Line2D
from matplotlib.ticker import MaxNLocator, StrMethodFormatter

HERE = Path(__file__).resolve().parent
KEY = ("dataset", "panel", "target", "budget", "method")
EXAMPLE = ("GSE211862", "1", "Myod1", "zero")
METHOD_NAMES = {
    "SetTransformer": "Set Transformer",
    "JanossyPooling": "Janossy Pooling",
    "LatentAdditive": "PerturBench LatentAdditive",
}
INK = "#173447"
MUTED = "#526773"
TRAIN = "#08766D"
VALID = "#A04B24"
GRID = "#DCE5E7"


def load_traces(wanted=None):
    """Read the compressed history once. Rows from different folds never mix."""
    with (HERE / "runs.csv").open(encoding="utf-8", newline="") as stream:
        runs = {}
        for row in csv.DictReader(stream):
            key = tuple(row[field] for field in KEY)
            if wanted is None or key == wanted:
                if key in runs:
                    raise ValueError(f"Duplicate run: {key}")
                runs[key] = (row, [])
    if not runs:
        raise ValueError("No matching run. Check the dataset, triplet, target, budget and method in runs.csv.")
    with gzip.open(HERE / "history.csv.gz", "rt", encoding="utf-8", newline="") as stream:
        for row in csv.DictReader(stream):
            key = tuple(row[field] for field in KEY)
            if key not in runs:
                if wanted is None:
                    raise ValueError(f"Unregistered run: {key}")
                continue
            validation = float(row["validation_value"]) if row["validation_value"] else None
            runs[key][1].append((int(row["iteration"]), float(row["training_value"]), validation))

    for key, (run, rows) in runs.items():
        positions = [row[0] for row in rows]
        if len(rows) != int(run["records"]) or not positions:
            raise ValueError(f"Missing training records for {key}")
        if positions != sorted(set(positions)) or positions[-1] != int(run["last_recorded"]):
            raise ValueError(f"Inconsistent iteration numbers for {key}")
        selected = int(run["selected"])
        if selected not in positions or rows[positions.index(selected)][2] is None:
            raise ValueError(f"Selected checkpoint lacks a validation measurement: {key}")
        if any(not math.isfinite(t) or (v is not None and not math.isfinite(v)) for _, t, v in rows):
            raise ValueError(f"Non-finite measurement for {key}")
    return runs


def make_figure(run, rows):
    dataset, panel, target, budget, method = (run[field] for field in KEY)
    unit = run["unit"]
    selected = int(run["selected"])
    steps, training, _ = zip(*rows)
    measured = [(x, v) for x, _, v in rows if v is not None]
    vx, vy = zip(*measured)
    selected_value = vy[vx.index(selected)]
    percentage = {"zero": "0%", "few10": "10%"}[budget]
    fig, axes = plt.subplots(2, 1, figsize=(8.7, 5.8), sharex=True)
    fig.subplots_adjust(left=.106, right=.956, bottom=.117, top=.716, hspace=.60)
    fig.text(.075, .917, METHOD_NAMES.get(method, method), color=INK, size=22, weight="bold")
    fig.text(.075, .859, f"{dataset}   ·   Triplet {panel}   ·   {target}   ·   {percentage} single-target budget",
             size=11.5, color=MUTED)
    fig.add_artist(Line2D([.075,.956], [.818,.818], transform=fig.transFigure, color=GRID, lw=.9))

    axes[0].set_title("Training loss", loc="left", fontsize=12, fontweight="bold", pad=8, color=INK)
    validation_label = run["validation_label"]
    axes[1].set_title(validation_label, loc="left", fontsize=12, fontweight="bold", pad=8, color=INK)
    axes[0].plot(steps, training, color=TRAIN, linewidth=1.45, zorder=3)
    if len(vx) == len(steps):
        axes[1].plot(vx, vy, color=VALID, linewidth=1.45, zorder=3)
    else:
        axes[1].scatter(vx, vy, color=VALID, s=11, zorder=3)
    axes[1].plot(selected, selected_value, marker="D", linestyle="none", markersize=5.7,
                 markerfacecolor="white", markeredgewidth=1.35, markeredgecolor=INK, zorder=5)
    axes[0].set_title(f"{len(steps):,} recorded points", loc="right", fontsize=9.5, color=MUTED, pad=8)
    axes[1].set_title(f"Selected {unit} {selected:,}   ·   value {selected_value:.5g}",
                      loc="right", fontsize=9.5, color=INK, pad=8)
    for ax in axes:
        ax.axvline(selected, color=INK, alpha=.7, lw=.9, linestyle=(0, (2,3)), zorder=1)
        ax.grid(axis="y", color=GRID, lw=.7)
        ax.tick_params(axis="both", length=0, colors=MUTED, labelsize=9.5, pad=5)
        ax.yaxis.set_major_locator(MaxNLocator(nbins=4, min_n_ticks=3))
        ax.ticklabel_format(axis="y", style="plain", useOffset=False)
        ax.spines[["right", "top", "left"]].set_visible(False)
        ax.spines["bottom"].set_color(GRID)
        ax.margins(x=.012, y=.12)
    axes[1].xaxis.set_major_locator(MaxNLocator(nbins=7, integer=True, min_n_ticks=3))
    axes[1].xaxis.set_major_formatter(StrMethodFormatter("{x:,.0f}"))
    axes[1].set_xlabel("Optimizer step" if unit == "step" else "Epoch", size=10.5, color=INK, labelpad=6)
    return fig


def save_png(task):
    run, rows, path = task
    path.parent.mkdir(parents=True, exist_ok=True)
    fig = make_figure(run, rows)
    try:
        fig.savefig(path, dpi=150, facecolor="white")
    finally:
        plt.close(fig)


def gallery(runs, jobs, output_dir):
    tasks = []
    examples = []
    for key, (run, rows) in sorted(runs.items()):
        dataset, panel, target, budget, method = key
        dest = output_dir / "plots" / method / dataset / f"panel{panel}" / f"{target}-{budget}.png"
        tasks.append((run, rows, dest))
        if key[:4] == EXAMPLE and method != 'PerturbedVAE':
            examples.append((run, rows))
    if jobs == 1:
        for task in tasks:
            save_png(task)
    else:
        with ProcessPoolExecutor(max_workers=jobs) as pool:
            for _ in pool.map(save_png, tasks, chunksize=8):
                pass
    filename = output_dir / "myod1-zero-ten-methods.pdf"
    metadata = {"Title": "Training and validation for ten models | Myod1, GSE211862, zero budget",
                "CreationDate": None, "ModDate": None}
    with plt.rc_context({"pdf.fonttype": 42}), PdfPages(filename, metadata=metadata) as pdf:
        for run, rows in examples:
            fig = make_figure(run, rows)
            pdf.savefig(fig)
            plt.close(fig)
    print(f"Saved {len(tasks)} individual run images and {len(examples)} PDF pages in {output_dir}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--dataset", default="GSE211862")
    parser.add_argument("--panel", type=int, choices=range(1, 5), default=1)
    parser.add_argument("--target", default="Myod1")
    parser.add_argument("--method", default="SAMS-VAE")
    parser.add_argument("--budget", choices=["zero", "few10"], default="zero")
    parser.add_argument("--output", type=Path, default=Path("learning-curve.png"), help="Single figure path")
    parser.add_argument("--all", action="store_true", help="Render every run plus the ten-page Myod1 PDF")
    parser.add_argument("--output-dir", type=Path, default=HERE, help="Gallery directory when using --all")
    parser.add_argument("--jobs", type=int, default=min(4, os.cpu_count() or 1), help="Parallel gallery workers")
    args = parser.parse_args()
    if args.jobs < 1:
        parser.error("--jobs must be positive")
    if args.all:
        gallery(load_traces(), args.jobs, args.output_dir)
    else:
        key = (args.dataset, str(args.panel), args.target, args.budget, args.method)
        try:
            run, rows = load_traces(key)[key]
        except ValueError as error:
            parser.error(str(error))
        save_png((run, rows, args.output))
        print(args.output)


if __name__ == "__main__":
    main()
