from __future__ import annotations

import subprocess
import sys
from pathlib import Path


ROOT = Path(__file__).parents[1]


def test_reported_release_summary() -> None:
    subprocess.run(
        [sys.executable, str(ROOT / "scripts" / "build_release_summary.py")],
        cwd=ROOT,
        check=True,
    )
    subprocess.run(
        [sys.executable, str(ROOT / "scripts" / "verify_release.py")],
        cwd=ROOT,
        check=True,
    )
