"""Fetch only the requested pinned source trees. Model-specific dependencies are installed separately."""
import argparse
import json
import os
from pathlib import Path
import subprocess

SOURCES = json.loads(Path(__file__).with_name("upstreams.json").read_text())
METHODS = sorted([*SOURCES, "NAM"])


def verify(method, root):
    if method == "NAM":
        return
    path = root / method
    if not (path / ".git").exists():
        raise SystemExit(f"Missing {method} checkout at {path}. Run training/fetch_sources.py for this method.")
    head = subprocess.check_output(["git", "-C", str(path), "rev-parse", "HEAD"], text=True).strip()
    if head != SOURCES[method][1]:
        raise SystemExit(f"{method}: expected {SOURCES[method][1]}, found {head}")
    subprocess.run(["git", "-C", str(path), "diff", "--quiet", "HEAD", "--"], check=True)


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--to", type=Path, required=True)
    p.add_argument("--methods", nargs="+", choices=METHODS, default=METHODS)
    args = p.parse_args()
    args.to.mkdir(parents=True, exist_ok=True)
    for method in args.methods:
        if method == "NAM":
            continue
        repo, rev = SOURCES[method]
        path = args.to / method
        if not path.exists():
            # The adapters read source code only. Upstream LFS training datasets are unnecessary.
            env = dict(os.environ, GIT_LFS_SKIP_SMUDGE="1")
            subprocess.run(["git", "clone", "--filter=blob:none", "--no-checkout",
                            f"https://github.com/{repo}.git", str(path)], env=env, check=True)
            subprocess.run(["git", "-C", str(path), "checkout", "--detach", rev], env=env, check=True)
        verify(method, args.to)
        print(method, rev)


if __name__ == "__main__":
    main()