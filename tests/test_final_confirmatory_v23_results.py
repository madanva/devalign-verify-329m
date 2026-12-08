from __future__ import annotations

import hashlib
import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
STUDY = ROOT / "data/evaluation_v23/final_confirmatory_v23"


def _load(path: Path) -> dict[str, object]:
    return json.loads(path.read_text(encoding="utf-8"))


def _sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def test_v23_decisions_cover_frozen_candidates_before_labels() -> None:
    manifest = _load(STUDY / "candidates/manifest.json")
    decisions = _load(STUDY / "candidate_decisions.json")
    assert decisions["official_evidence_accessed"] is False
    assert decisions["candidate_manifest_sha256"] == _sha256(STUDY / "candidates/manifest.json")
    expected = {(row["task_id"], row["attempt_id"]) for row in manifest["records"]}
    observed = {(row["task_id"], row["attempt_id"]) for row in decisions["records"]}
    assert observed == expected
    assert len(observed) == 12


def test_v23_final_labels_use_three_valid_gold_controls() -> None:
    labels = _load(STUDY / "official_labels.json")
    assert len(labels["gold_controls"]) == 3
    assert all(row["environment_valid"] for row in labels["gold_controls"])
    assert len(labels["records"]) == 12
    assert all(row["environment_valid"] for row in labels["records"])
    assert sum(row["correct"] for row in labels["records"]) == 2


def test_v23_gold_control_amendment_is_preserved() -> None:
    initial = _load(STUDY / "official_labels.initial.json")
    amended = _load(STUDY / "official_labels.pylint_amended.json")
    first_pylint = next(
        row for row in initial["gold_controls"] if row["task_id"] == "pylint-dev__pylint-6528"
    )
    assert first_pylint["environment_valid"] is False
    assert amended["gold_controls"][0]["task_id"] == "pylint-dev__pylint-6528"
    assert amended["gold_controls"][0]["environment_valid"] is True


def test_v23_removes_five_incorrect_and_one_correct_acceptance() -> None:
    summary = _load(STUDY / "summary.json")
    assert summary["baseline"]["correct_acceptance"]["successes"] == 2
    assert summary["baseline"]["incorrect_acceptance"]["successes"] == 5
    assert summary["devalign"]["correct_acceptance"]["successes"] == 1
    assert summary["devalign"]["incorrect_acceptance"]["successes"] == 0
    assert summary["incorrect_accepts_removed"] == 5
    assert summary["correct_accepts_removed"] == 1
    assert summary["predeclared_positive_criterion_met"] is False
