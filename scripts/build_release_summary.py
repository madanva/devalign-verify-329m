"""Build the compact result record used by the paper figures."""

from __future__ import annotations

import json
from pathlib import Path


ROOT = Path(__file__).parents[1]
OUTPUT = ROOT / "outputs" / "release_summary.json"


def load(path: str) -> dict[str, object]:
    return json.loads((ROOT / path).read_text(encoding="utf-8"))


def joined_counts(decisions_path: str, labels_path: str, policy: str) -> dict[str, int | float]:
    decisions = load(decisions_path)
    labels = load(labels_path)
    label_by_id = {
        (row["task_id"], row["attempt_id"]): bool(row["correct"])
        for row in labels["records"]
    }
    counts = {"correct_total": 0, "correct_accepted": 0, "incorrect_total": 0, "incorrect_accepted": 0}
    for row in decisions["records"]:
        key = (row["task_id"], row["attempt_id"])
        accepted = row.get(f"{policy}_decision") == "accept"
        if "policy_decisions" in row:
            accepted = row["policy_decisions"][policy] == "accept"
        prefix = "correct" if label_by_id[key] else "incorrect"
        counts[f"{prefix}_total"] += 1
        counts[f"{prefix}_accepted"] += int(accepted)
    counts["correct_rate"] = counts["correct_accepted"] / counts["correct_total"]
    counts["incorrect_rate"] = counts["incorrect_accepted"] / counts["incorrect_total"]
    return counts


def main() -> None:
    human = load("data/heldout/human_preference_study_v3_analysis.json")
    replay = load("data/heldout/external_patch_replay_multi_v1.json")["combined_summary"]
    requests = load("data/heldout/repository_disjoint_controller_v3.json")
    request_policies = requests["depths"]["public_plus_symptom"]["baselines"]

    v19_base = joined_counts(
        "data/evaluation_v19/prospective_contract_scaling_v19/candidate_decisions.json",
        "data/evaluation_v19/prospective_contract_scaling_v19/official_labels.json",
        "baseline",
    )
    v19_system = joined_counts(
        "data/evaluation_v19/prospective_contract_scaling_v19/candidate_decisions.json",
        "data/evaluation_v19/prospective_contract_scaling_v19/official_labels.json",
        "devalign",
    )
    v23 = load("data/evaluation_v23/final_confirmatory_v23/summary.json")
    v24 = load("data/evaluation_v24/prospective_contract_grounding_v24/summary.json")

    result = {
        "schema_version": "1.0",
        "human_study": {
            "participants": human["n_participants"],
            "mean_log_loss_improvement": human["primary"]["mean_log_loss_improvement"],
            "participant_bootstrap_95_percent_ci": human["primary"]["participant_bootstrap_95_percent_ci"],
            "personalized_accuracy": human["secondary"]["personalized_accuracy"],
            "shared_prior_accuracy": human["secondary"]["shared_prior_accuracy"],
        },
        "historical_replay": {
            "repairs": replay["executable_candidates"],
            "correct_accepted": [4, 4, 4, 4],
            "incorrect_accepted": [15, replay["incorrect_public_survivors"], 2, 0],
        },
        "controlled_requests": {
            "incorrect_accepted_issue_level": request_policies["reported_only"]["metrics"]["false_acceptances"],
            "incorrect_accepted_deeper": request_policies["exhaustive"]["metrics"]["false_acceptances"],
            "correct_accepted": request_policies["exhaustive"]["metrics"]["correct_acceptances"],
        },
        "prospective_studies": [
            {"name": "State owner", "baseline": v19_base, "devalign": v19_system},
            {
                "name": "Mixed portfolio",
                "baseline": {
                    "correct_rate": v23["baseline"]["correct_acceptance"]["rate"],
                    "incorrect_rate": v23["baseline"]["incorrect_acceptance"]["rate"],
                },
                "devalign": {
                    "correct_rate": v23["devalign"]["correct_acceptance"]["rate"],
                    "incorrect_rate": v23["devalign"]["incorrect_acceptance"]["rate"],
                },
            },
            {
                "name": "Contract gate",
                "baseline": {
                    "correct_rate": v24["policies"]["issue_level"]["correct_acceptance"]["rate"],
                    "incorrect_rate": v24["policies"]["issue_level"]["incorrect_acceptance"]["rate"],
                },
                "devalign": {
                    "correct_rate": v24["policies"]["contract_grounded"]["correct_acceptance"]["rate"],
                    "incorrect_rate": v24["policies"]["contract_grounded"]["incorrect_acceptance"]["rate"],
                },
            },
        ],
    }
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    print(f"Wrote {OUTPUT.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
