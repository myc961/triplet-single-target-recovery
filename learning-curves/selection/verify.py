"""Audit the recorded validation selection and stop rules using the public scalar histories.

Run with Python 3.9+ and its standard library. Default mode verifies checkpoint_evidence.csv.
Use --write to regenerate it. No model fitting or test outcomes enter the audit.
"""
import argparse
import csv
import gzip
import io
import math
from collections import defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
KEY = ("dataset", "panel", "target", "budget", "method")
VAE_RULES = {
    "SAMS-VAE": (100, 30),
    "CRADLE-VAE": (50, 50),
    "CellCap": (50, 50),
    "scDisInFact": (101, 50),
}
PATIENCE = {
    "JanossyPooling": 100, "SetTransformer": 100, "NAM": 150,
    "LatentAdditive": 50, "scLAMBDA": 50, "Scouter": 5,
}


def key(row):
    return tuple(row[field] for field in KEY)


def index(path):
    with path.open(encoding="utf-8", newline="") as stream:
        rows = list(csv.DictReader(stream))
    by_key = {key(row): row for row in rows}
    if len(by_key) != len(rows):
        raise ValueError(f"Duplicate keys in {path.name}")
    return by_key


def audit_perturbed_vae(run, receipt, history):
    """Recompute the native eligible minimum and verify the original early-stop/cap policy."""
    points = [(int(r["iteration"]), float(r["training_value"]), float(r["validation_value"])) for r in history]
    if len(points) != int(run["records"]) or [r[0] for r in points] != list(range(1, len(points) + 1)):
        raise ValueError(f"Incomplete epochs for {run}")
    if not all(math.isfinite(v) for _, tr, val in points for v in (tr, val)):
        raise ValueError(f"Nonfinite loss for {run}")
    if len(points) < 46 or len(points) > 150:
        raise ValueError(f"Unexpected recorded training length for {run}")
    best = None
    for e, train, val in points[45:]:
        if best is None or val < best[2]:
            best = (e, train, val)
        if e - best[0] >= 20:
            if e != points[-1][0]:
                raise ValueError(f"Epochs continue after the registered early stop: {run}")
            break
    selected, train_selected, val_selected = best
    end, train_end, val_end = points[-1]
    waiting = end - selected
    if selected != int(run["selected"]) or end != int(run["last_recorded"]):
        raise ValueError(f"Recorded loss does not recover the selected checkpoint: {run}")
    if (selected, end) != (int(receipt["selected"]), int(receipt["stopped"])):
        raise ValueError(f"Checkpoint receipt disagrees with scalar history: {run}")
    expected = "patience" if waiting >= 20 else "max_epochs" if end == 150 else None
    original = receipt["original_stop"]
    normalized = {"patience":"patience", "max_epochs":"max_epochs", "maximum_epochs":"max_epochs"}.get(original)
    if expected is None or normalized != expected:
        raise ValueError(f"Actual stop is inconsistent with the protocol: {original}, {end}, {waiting}")
    if int(receipt["validation_checks_recorded"]) != len(points) or int(receipt["checks_since_material_improvement_recorded"]) != waiting:
        raise ValueError(f"Wrong validation check count: {run}")
    tail = [x[2] for x in points[-5:]]
    raw = min(points, key=lambda x:x[2])
    return {**{field:run[field] for field in ("dataset","panel","target","budget","method")},
            "origin":receipt["origin"], "unit":"epoch", "validation_field":"validation_loss", "direction":"min",
            "selected":selected, "last_recorded":end, "selected_validation":val_selected, "final_validation":val_end,
            "first_validation":points[0][2], "raw_optimum_position":raw[0], "raw_optimum_value":raw[2],
            "final_minus_selected_validation":val_end-val_selected, "tail_checks":len(tail),
            "tail_min_validation":min(tail), "tail_max_validation":max(tail), "training_at_selected":train_selected,
            "training_at_end":train_end, "validation_check_count":len(points), "last_counted_improvement":selected,
            "waiting_to_stop":waiting, "required_wait":20, "wait_unit":"eligible_epochs",
            "final_rule_satisfied":True, "original_stop":original, "archive_stop":receipt["archived_stop"]}


def audit(run, receipt, history):
    if run["method"] == "PerturbedVAE":
        return audit_perturbed_vae(run, receipt, history)
    method = run["method"]
    points = [(int(r["iteration"]), float(r["validation_value"])) for r in history if r["validation_value"]]
    train = {int(r["iteration"]): float(r["training_value"]) for r in history}
    if len(train) != int(run["records"]) or len(train) != len(history):
        raise ValueError(f"Wrong history length: {key(run)}")
    if not all(math.isfinite(value) for value in list(train.values()) + [y for _, y in points]):
        raise ValueError(f"Nonfinite logged value: {key(run)}")
    selected, end = int(run["selected"]), int(run["last_recorded"])
    if (selected, end) != (int(receipt["selected"]), int(receipt["stopped"])):
        raise ValueError(f"Receipt mismatch: {key(run)}")
    if points[-1][0] != end or max(train) != end:
        raise ValueError(f"Missing terminal validation: {key(run)}")
    # Match the original strict improvement rule. Tied values keep the earlier checkpoint.
    direction = "max" if method == "scLAMBDA" else "min"
    chosen_iter, chosen_value = points[0]
    for iteration, value in points[1:]:
        gain = (value - chosen_value) if direction == "max" else (chosen_value - value)
        threshold = 0.001 if method == "Scouter" else 0.0
        if gain > threshold:
            chosen_iter, chosen_value = iteration, value
    if chosen_iter != selected:
        raise ValueError(f"Selection differs from receipt: {key(run)}, {selected}, {chosen_iter}")
    raw_iter, raw_value = (max if direction == "max" else min)(points, key=lambda p: p[1])
    if method in VAE_RULES:
        minimum, patience = VAE_RULES[method]
        anchor_idx = 0
        for i in range(1, len(points)):
            ref = points[anchor_idx][1]
            if ref - points[i][1] > 1e-4 * max(abs(ref), 1e-8):
                anchor_idx = i
        waiting = len(points) - 1 - anchor_idx
        anchor_iter = points[anchor_idx][0]
        patience_unit = "validation_checks"
        qualified = len(points) >= minimum and waiting >= patience
        if (len(points), waiting) != (int(receipt["validation_checks_recorded"]), int(receipt["checks_since_material_improvement_recorded"])):
            raise ValueError(f"Plateau calculation differs from receipt: {key(run)}")
    else:
        anchor_iter = selected
        waiting = end - selected
        patience = PATIENCE[method]
        patience_unit = run["unit"]
        qualified = waiting >= patience and (method != "scLAMBDA" or end >= 200) and (method != "LatentAdditive" or end >= 5)
    if not qualified:
        raise ValueError(f"End of log did not satisfy the benchmark's validation rule: {key(run)}")
    tail = [v for _, v in points[-5:]]
    return {
        **{k: run[k] for k in KEY}, "origin": receipt["origin"], "unit": run["unit"],
        "validation_field": run["validation_field"], "direction": direction,
        "selected": selected, "last_recorded": end,
        "selected_validation": chosen_value, "final_validation": points[-1][1],
        "first_validation": points[0][1], "raw_optimum_position": raw_iter, "raw_optimum_value": raw_value,
        "final_minus_selected_validation": points[-1][1] - chosen_value,
        "tail_checks": len(tail), "tail_min_validation": min(tail), "tail_max_validation": max(tail),
        "training_at_selected": train[selected], "training_at_end": train[end],
        "validation_check_count": len(points), "last_counted_improvement": anchor_iter,
        "waiting_to_stop": waiting, "required_wait": patience, "wait_unit": patience_unit,
        "final_rule_satisfied": qualified,
        "original_stop": receipt["original_stop"], "archive_stop": receipt["archived_stop"],
    }


def render():
    runs = index(HERE.parent / "runs.csv")
    receipts = index(HERE / "stop_receipts.csv")
    histories = defaultdict(list)
    with gzip.open(HERE.parent / "history.csv.gz", "rt", encoding="utf-8", newline="") as stream:
        for row in csv.DictReader(stream):
            histories[key(row)].append(row)
    if set(runs) != set(receipts) or set(runs) != set(histories) or len(runs) != 528:
        raise ValueError("The manifest, stop receipts and training logs must cover the same 528 fits")
    rows = [audit(runs[k], receipts[k], histories[k]) for k in runs]
    stream = io.StringIO(newline="")
    writer = csv.DictWriter(stream, fieldnames=list(rows[0]), lineterminator="\n")
    writer.writeheader()
    writer.writerows(rows)
    return stream.getvalue()


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--write", action="store_true", help="Regenerate checkpoint_evidence.csv")
    args = parser.parse_args()
    result = render()
    dst = HERE / "checkpoint_evidence.csv"
    if args.write:
        dst.write_bytes(result.encode("utf-8"))
    elif dst.read_text(encoding="utf-8") != result:
        raise SystemExit("The reference CSV differs from the recomputed validation evidence")
    print("Verified 528 recorded checkpoints and terminal validation rules.")
