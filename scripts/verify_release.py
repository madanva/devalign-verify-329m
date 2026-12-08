"""Check the public release against the reported paper results."""

from __future__ import annotations

import json
from pathlib import Path


ROOT = Path(__file__).parents[1]


def load(path: str) -> dict[str, object]:
    return json.loads((ROOT / path).read_text(encoding="utf-8"))


def main() -> None:
    summary = load("outputs/release_summary.json")
    human = summary["human_study"]
    assert human["participants"] == 9
    assert abs(human["mean_log_loss_improvement"] - 0.39627537632231996) < 1e-12

    historical = summary["historical_replay"]
    assert historical["repairs"] == 19
    assert historical["correct_accepted"] == [4, 4, 4, 4]
    assert historical["incorrect_accepted"] == [15, 2, 2, 0]

    controlled = summary["controlled_requests"]
    assert controlled == {
        "incorrect_accepted_issue_level": 2,
        "incorrect_accepted_deeper": 0,
        "correct_accepted": 1,
    }

    expected = [
        (1.0, 1.0, 1.0, 1 / 3),
        (1.0, 0.5, 0.5, 0.0),
        (0.0, 0.0, 0.8, 0.8),
    ]
    for study, values in zip(summary["prospective_studies"], expected, strict=True):
        observed = (
            study["baseline"]["correct_rate"],
            study["devalign"]["correct_rate"],
            study["baseline"]["incorrect_rate"],
            study["devalign"]["incorrect_rate"],
        )
        assert all(abs(left - right) < 1e-12 for left, right in zip(observed, values, strict=True))

    assert load("data/evaluation_v19/prospective_contract_scaling_v19/candidate_decisions.json")["official_evidence_accessed"] is False
    assert load("data/evaluation_v23/final_confirmatory_v23/candidate_decisions.json")["official_evidence_accessed"] is False
    print("Release verification passed")


if __name__ == "__main__":
    main()
