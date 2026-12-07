"""Render the published target-level scores and one recorded training run per method.

The CSV inputs and script work offline. No retraining or re-estimation is performed.
"""
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
from matplotlib.patches import Rectangle
from matplotlib.ticker import FuncFormatter, MaxNLocator
import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
DATASETS = ("GSE90063", "GSE211862")
BUDGETS = ("zero", "few10")
METRICS = {
    "ate_pearson": "ATE-Pearson",
    "ate_r2": "ATE-R²",
    "top20_pearson": "Top20 Pearson",
    "top20_r2": "Top20 R²",
}
MODELS = {
    "LatentAdditive": ("PerturBench LatentAdditive", "03_latentadditive"),
    "scLAMBDA": ("scLAMBDA", "04_sclambda"),
    "SetTransformer": ("Set Transformer", "05_settransformer"),
}
BASELINES = {
    "TrainMean": "Training mean",
    "PartnerSubtraction": "Pair subtraction",
    "TripleMinusPair": "Triple minus pair",
    "TripleCorrection": "Triple correction",
    "ObservedFewMean": "Observed single mean",
    "Zero": "Zero effect",
}
INK = "#173447"
MUTED = "#4F636D"
TEAL = "#14746B"
AMBER = "#A04D27"
GRID = "#D0DBDD"
POS, NEG = "#134C71", "#713B52"
CONTEXT_KEY = ["panel", "target"]
BUDGET_STYLE = {"zero": ("o", TEAL), "few10": ("^", AMBER)}


def selected_baselines(scores):
    """Fix one descriptive comparator per setting by its mean test ATE-Pearson."""
    candidates = scores[scores.method.isin(BASELINES)]
    complete = []
    for key, frame in candidates.groupby(["dataset", "budget", "method"]):
        if len(frame) == 12 and frame.ate_pearson.notna().all():
            complete.append((*key, means(frame)["ate_pearson"]))
    ranks = pd.DataFrame(complete, columns=["dataset", "budget", "method", "pearson"])
    return {(ds, budget): group.loc[group.pearson.idxmax(), "method"]
            for (ds, budget), group in ranks.groupby(["dataset", "budget"])}


def means(frame):
    sizes = frame.groupby("panel").target.nunique()
    if len(frame) != 12 or len(sizes) != 4 or not sizes.eq(3).all():
        raise ValueError("Expected four triplets with three rotating targets each")
    if not np.isfinite(frame[list(METRICS)]).all().all():
        raise ValueError("A model or candidate comparator has missing scores")
    return frame.groupby("panel")[list(METRICS)].mean().mean()


def paired_scores(scores, model, baselines):
    pairs = {}
    for ds in DATASETS:
        for budget in BUDGETS:
            sub = scores[(scores.dataset == ds) & (scores.budget == budget)]
            m = sub[sub.method == model].set_index(CONTEXT_KEY).sort_index()
            b = sub[sub.method == baselines[ds, budget]].set_index(CONTEXT_KEY).sort_index()
            if len(m) != 12 or not m.index.is_unique or not m.index.equals(b.index):
                raise ValueError(f"Target or triplet mismatch in {ds} {budget}")
            pairs[ds, budget] = m.reset_index(), b.reset_index()
    return pairs


def txt(fig, x, y, value, size, color=INK, weight="normal", ha="left"):
    fig.text(x, y, value, size=size, weight=weight, color=color, va="center", ha=ha)


def rule(fig, x0, x1, y):
    fig.add_artist(Line2D([x0, x1], [y, y], transform=fig.transFigure, color=GRID, lw=.9))


def heading(fig, x, y, letter, text):
    txt(fig, x, y, letter, 14, TEAL, "bold")
    txt(fig, x + .030, y, text, 14, weight="bold")


def scatter(ax, pairs, dataset, left):
    low, high = -.20, 1.03
    ax.fill_between([low, high], [low, high], high, color="#F1F7F6", lw=0, zorder=-3)
    ax.plot([low, high], [low, high], ls=(0, (3, 3)), lw=1, color="#748A8E", zorder=0)
    for budget, (marker, color) in BUDGET_STYLE.items():
        model, base = pairs[dataset, budget]
        scores = np.array([base.ate_pearson, model.ate_pearson])
        if not ((scores >= low).all() and (scores <= high).all()):
            raise ValueError("Expand shared axes before plotting")
        filled = budget == "zero"
        ax.scatter(*scores, s=44 if filled else 50, marker=marker,
                   facecolors=color if filled else "none", edgecolors="white" if filled else color,
                   linewidths=.5 if filled else 1.25, alpha=.93, zorder=2 if filled else 3)
    ax.set(xlim=(low, high), ylim=(low, high), xticks=[0, .5, 1], yticks=[0, .5, 1])
    ax.set_aspect("equal", adjustable="box")
    ax.set_axisbelow(True)
    ax.grid(color=GRID, lw=.65, alpha=.8)
    ax.tick_params(length=0, pad=4, labelsize=9)
    ax.set_title(dataset, loc="left", size=11.2, weight="bold", pad=5)
    ax.set_xlabel("Matched baseline", size=10, labelpad=3)
    if left:
        ax.set_ylabel("Model", size=10, labelpad=2)
    ax.spines[:].set_visible(False)


def tick_format(value, _position):
    if abs(value) >= 1000:
        return f"{value / 1000:g}k"
    return "0" if value == 0 else f"{value:.3g}"


def training_panels(fig, histories, model):
    hist = histories[histories.method == model].sort_values("epoch")
    if (hist.empty or hist.epoch.duplicated().any() or hist.best_epoch.nunique() != 1
            or hist.x_unit.nunique() != 1 or hist.val_metric_name.nunique() != 1):
        raise ValueError(f"Incomplete or inconsistent history for {model}")
    best = int(hist.best_epoch.iloc[0])
    unit = hist.x_unit.iloc[0]
    stop = int(hist.epoch.max())
    if unit not in ("step", "epoch"):
        raise ValueError(f"Unknown training unit: {unit}")
    for y0, field, title, color in [
        (.669, "train_loss", "Training loss", TEAL),
        (.523, "val_metric", hist.val_metric_name.iloc[0], AMBER),
    ]:
        ax = fig.add_axes([.718, y0, .229, .084])
        ax.set_title(title, size=10.1, loc="left", color=MUTED, pad=3)
        finite = hist[hist[field].notna()]
        if finite.empty or not np.isfinite(finite[field]).all():
            raise ValueError(f"Missing or nonfinite {field} history")
        if len(finite) < len(hist):
            ax.scatter(finite.epoch, finite[field], s=8, color=color)
        else:
            ax.plot(hist.epoch, hist[field], lw=1.4, color=color)
        ax.axvline(best, color=MUTED, ls=(0, (2, 2)), lw=.8)
        if field == "val_metric":
            chosen = finite[finite.epoch == best]
            if len(chosen) != 1:
                raise ValueError("Selected checkpoint is missing its validation score")
            ax.scatter(best, chosen[field].iloc[0], marker="D", s=28, facecolor="white",
                       edgecolor=AMBER, linewidth=1.1, zorder=3)
        ax.set_xlim(0, stop * 1.02)
        ax.yaxis.set_major_locator(MaxNLocator(nbins=2, min_n_ticks=2))
        ax.yaxis.set_major_formatter(FuncFormatter(tick_format))
        ax.tick_params(length=0, pad=2, labelsize=8.5)
        ax.set_axisbelow(True)
        ax.grid(axis="y", color=GRID, lw=.7)
        ax.spines[["top", "right", "left"]].set_visible(False)
        ax.spines["bottom"].set_color(GRID)
        ax.set_xticks([] if field == "train_loss" else [0, stop])
        if field == "val_metric":
            ax.set_xlabel(f"Selected {unit} {best:,} of {stop:,}", color=MUTED,
                          size=9.7, labelpad=1)


def delta_text(value):
    decimals = 5 if 0 < abs(value) < .00005 else 4
    return f"{value:+.{decimals}f}".replace("-", "−")


def metric_summary(fig, pairs, baselines):
    heading(fig, .050, .398, "C", "Mean recovery scores")
    txt(fig, .050, .351, "Four triplets per dataset. Each of the three targets contributes equally within its triplet.", 10.3, MUTED)
    xs = [.529, .643, .761, .882]
    labels = [(.050, "Dataset"), (.156, "Singles"), (.229, "Matched baseline"), (.431, "Model\nATE-Pearson")]
    for x, title in labels:
        txt(fig, x, .295, title, 9.7, MUTED, "semibold", "center" if x == .431 else "left")
    for x, title in zip(xs, METRICS.values()):
        txt(fig, x, .295, "Δ " + title, 10.0, MUTED, "semibold", "center")
    rule(fig, .050, .949, .270)
    for i, ((ds, budget), (model, base)) in enumerate(pairs.items()):
        y = .242 - i * .047
        if i % 2 == 0:
            txt(fig, .050, y, ds, 10.4, weight="semibold")
        if i == 2:
            rule(fig, .050, .949, y + .025)
        txt(fig, .156, y, "0%" if budget == "zero" else "10%", 10.2)
        txt(fig, .229, y, BASELINES[baselines[ds, budget]], 9.8, MUTED)
        a, b = means(model), means(base)
        txt(fig, .431, y, f"{a['ate_pearson']:.4f}", 10.3, weight="semibold", ha="center")
        for x, metric in zip(xs, METRICS):
            delta = a[metric] - b[metric]
            hue, fill = (POS, "#E9F2F6") if delta > 0 else (NEG, "#F6EDF0")
            if delta == 0:
                hue, fill = MUTED, "#EFF2F2"
            fig.add_artist(Rectangle((x-.050, y-.018), .100, .036, transform=fig.transFigure,
                                     facecolor=fill, edgecolor="none", zorder=0))
            txt(fig, x, y, delta_text(delta), 10.2, hue, "semibold", "center")
    rule(fig, .050, .949, .074)
    txt(fig, .050, .043, "Δ = model − matched baseline. Each setting uses the simple baseline with the highest mean test ATE-Pearson.", 10.1, MUTED)


def draw(scores, histories, model, outdir):
    display_name, stem = MODELS[model]
    baselines = selected_baselines(scores)
    pairs = paired_scores(scores, model, baselines)
    higher = sum(means(m)["ate_pearson"] > means(b)["ate_pearson"] for m, b in pairs.values())
    with plt.rc_context({"font.family": "DejaVu Sans", "text.color": INK,
                         "axes.labelcolor": INK, "axes.titlecolor": INK, "xtick.color": MUTED,
                         "ytick.color": MUTED, "svg.fonttype": "none", "pdf.fonttype": 42,
                         "svg.hashsalt": "triplet-recovery"}):
        fig = plt.figure(figsize=(12, 7.65), facecolor="white")
        txt(fig, .050, .937, display_name, 24.6, weight="bold")
        txt(fig, .050, .883, f"Mean ATE-Pearson exceeds the matched baseline in {higher} of 4 settings.", 14.0, MUTED)
        rule(fig, .050, .949, .850)
        heading(fig, .050, .812, "A", "ATE-Pearson by target")
        fig.legend(handles=[
            Line2D([], [], ls="", marker="o", ms=6, color=TEAL, label="0% singles"),
            Line2D([], [], ls="", marker="^", ms=6, mfc="none", color=AMBER, label="10% singles"),
        ], bbox_to_anchor=(.649, .812), loc="center right", ncol=2, frameon=False,
            handlelength=.8, handletextpad=.4, columnspacing=1.15, fontsize=10.0)
        scatter(fig.add_axes([.080, .511, .220, .239]), pairs, DATASETS[0], True)
        scatter(fig.add_axes([.368, .511, .220, .239]), pairs, DATASETS[1], False)
        txt(fig, .050, .447, "One mark per target and triplet. Above the diagonal, the model scores higher.", 10.1, MUTED)
        heading(fig, .682, .812, "B", "Training and validation")
        txt(fig, .682, .782, "GSE211862 · Myod1 · triplet 1 · 0% singles", 9.6, MUTED)
        training_panels(fig, histories, model)
        metric_summary(fig, pairs, baselines)
        for fmt in ("png", "pdf", "svg"):
            fig.savefig(outdir / f"{stem}.{fmt}", dpi=300, facecolor="white")
        plt.close(fig)


def main():
    scores = pd.read_csv(ROOT / "data/tidy_scores.csv")
    histories = pd.read_csv(ROOT / "data/example_history.csv")
    out = ROOT / "figures"
    out.mkdir(exist_ok=True)
    for model in MODELS:
        draw(scores, histories, model, out)


if __name__ == "__main__":
    main()

