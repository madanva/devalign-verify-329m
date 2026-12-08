"""Reproduce the reported analyses and figures from released data."""

from __future__ import annotations

import subprocess
import sys
from pathlib import Path


ROOT = Path(__file__).parents[1]


def run(script: str) -> None:
    subprocess.run([sys.executable, str(ROOT / "scripts" / script)], cwd=ROOT, check=True)


def main() -> None:
    run("analyze_human_preference_study_v3.py")
    run("build_release_summary.py")
    run("verify_release.py")
    run("plot_release_figures.py")
    run("plot_paper_figures.py")
    print("Reproduced the released analyses and figures")


if __name__ == "__main__":
    main()
