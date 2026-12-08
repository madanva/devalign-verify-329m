import hashlib
import json
from pathlib import Path


ROOT = Path(__file__).parents[1]
CONFIG = ROOT / "configs/experiments/prospective_contract_scaling_v19.json"
EVALUATION = ROOT / "configs/experiments/prospective_contract_scaling_v19_evaluation.json"
LABEL_CONFIG = ROOT / "configs/experiments/prospective_contract_scaling_v19_official_labels.json"
STUDY = ROOT / "data/evaluation_v19/prospective_contract_scaling_v19"


def _load(path: Path) -> dict:
    return json.loads(path.read_text(encoding="utf-8"))


def _sha256(value: str) -> str:
    return hashlib.sha256(value.encode("utf-8")).hexdigest()


def _file_sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def test_v19_freezes_three_fresh_non_security_tasks() -> None:
    config = _load(CONFIG)
    assert config["frozen_contract_rule"].startswith("Use the V18 rule without revision")
    assert config["candidate_generation"]["attempts_per_task"] == 2
    assert config["candidate_generation"]["reasoning_effort"] == "low"
    assert {task["contract_family"] for task in config["tasks"]} == {
        "copy_parameter_precedence",
        "coordinate_metadata_preservation",
        "middleware_state_preservation",
    }
    assert len({task["repository"] for task in config["tasks"]}) == 3
    assert all("@sha256:" in task["image"] for task in config["tasks"])


def test_v19_packets_use_only_public_columns() -> None:
    config = _load(CONFIG)
    packets = list(STUDY.glob("*/packet.json"))
    assert {packet.parent.name for packet in packets} == {
        task["task_id"] for task in config["tasks"]
    }
    for path in packets:
        packet = _load(path)
        task = next(task for task in config["tasks"] if task["task_id"] == packet["instance_id"])
        assert packet["repo"] == task["repository"]
        assert packet["base_commit"] == task["base_commit"]
        assert _sha256(packet["problem_statement"]) == task["problem_statement_sha256"]
        assert set(packet["source_columns"]) == set(config["source"]["public_columns"])
        assert not {"patch", "test_patch", "FAIL_TO_PASS", "PASS_TO_PASS", "hints_text"}.intersection(packet)


def test_v19_public_preflight_admits_all_three_tasks() -> None:
    preflight = _load(STUDY / "public_environment_preflight.json")
    assert preflight["uses_official_patch_or_tests"] is False
    assert len(preflight["records"]) == 3
    assert all(record["eligible"] for record in preflight["records"])
    assert all(record["public_smoke_run"]["passed"] for record in preflight["records"])


def test_v19_checks_cover_frozen_relations_and_distinctions() -> None:
    config = _load(CONFIG)
    for task in config["tasks"]:
        task_root = STUDY / task["task_id"]
        contract = _load(task_root / "consumer_contract.json")
        plan = _load(task_root / "contract_coverage_plan.json")
        checks = [_load(path) for path in (task_root / "checks").glob("*.json")]
        assert contract["created_without_candidate"] is True
        assert plan["created_without_candidate"] is True
        required_relations = {
            relation["relation_id"] for relation in plan["relations"] if relation["required"]
        }
        observed_relations = {
            relation_id for check in checks for relation_id in check["relations"]
        }
        assert observed_relations == required_relations
        required_distinctions = set(contract["required_policy_distinctions"])
        observed_distinctions = {
            distinction
            for check in checks
            for distinction in check["distinguished_policy_distinctions"]
        }
        assert observed_distinctions == required_distinctions


def test_v19_final_admission_precedes_candidate_access() -> None:
    admission = _load(STUDY / "admission/base_contract_admission.final.json")
    assert admission["config_sha256"] == _file_sha256(CONFIG)
    assert admission["preflight_sha256"] == _file_sha256(
        STUDY / "public_environment_preflight.json"
    )
    assert admission["candidate_accessed"] is False
    assert admission["official_evidence_accessed"] is False
    assert len(admission["records"]) == 3
    assert all(record["all_required_relations_admitted"] for record in admission["records"])
    assert all(record["consumer_contract_decision"]["action"] == "ready" for record in admission["records"])


def test_v19_freezes_six_blinded_production_candidates() -> None:
    manifest = _load(STUDY / "candidates/manifest.json")
    assert manifest["protocol_sha256"] == _file_sha256(CONFIG)
    assert manifest["validation_checks_available_to_generator"] is False
    assert len(manifest["records"]) == 6
    assert all(record["exit_code"] == 0 for record in manifest["records"])
    assert all(record["patch_bytes"] > 0 for record in manifest["records"])
    assert all(record["production_boundary_passed"] for record in manifest["records"])


def test_v19_evaluation_adds_one_state_owner_relation_per_task() -> None:
    evaluation = _load(EVALUATION)
    for task in evaluation["tasks"]:
        plan = _load(STUDY / task["task_id"] / "contract_coverage_plan.json")
        all_relations = {relation["relation_id"] for relation in plan["relations"]}
        baseline = set(task["baseline_relation_ids"])
        assert baseline
        assert baseline < all_relations
        assert task["public_regression_command"]


def test_v19_seals_six_policy_decisions_before_official_labels() -> None:
    decisions = _load(STUDY / "candidate_decisions.json")
    assert decisions["protocol_sha256"] == _file_sha256(CONFIG)
    assert decisions["evaluation_sha256"] == _file_sha256(EVALUATION)
    assert decisions["generation_manifest_sha256"] == _file_sha256(
        STUDY / "candidates/manifest.json"
    )
    assert decisions["base_admission_sha256"] == _file_sha256(
        STUDY / "admission/base_contract_admission.final.json"
    )
    assert decisions["official_evidence_accessed"] is False
    assert len(decisions["base_regression"]) == 3
    assert all(record["valid"] for record in decisions["base_regression"])
    assert len(decisions["records"]) == 6
    assert all(record["patch_apply_passed"] for record in decisions["records"])
    assert all(record["baseline_decision"] == "accept" for record in decisions["records"])
    assert sum(record["devalign_decision"] == "reject" for record in decisions["records"]) == 2


def test_v19_official_label_config_matches_frozen_tasks() -> None:
    protocol = _load(CONFIG)
    labels = _load(LABEL_CONFIG)
    assert labels["study_id"] == protocol["study_id"]
    assert labels["source"]["revision"] == protocol["source"]["revision"]
    assert labels["source"]["dataset_sha256"] == protocol["source"]["parquet_sha256"]
    assert {task["task_id"] for task in labels["tasks"]} == {
        task["task_id"] for task in protocol["tasks"]
    }
    assert all(task["official_command"] for task in labels["tasks"])


def test_v19_official_labels_show_prospective_false_accept_reduction() -> None:
    labels = _load(STUDY / "official_labels.json")
    assert labels["protocol_sha256"] == _file_sha256(CONFIG)
    assert labels["label_config_sha256"] == _file_sha256(LABEL_CONFIG)
    assert labels["sealed_decisions_sha256"] == _file_sha256(
        STUDY / "candidate_decisions.json"
    )
    assert labels["candidate_manifest_sha256"] == _file_sha256(
        STUDY / "candidates/manifest.json"
    )
    assert len(labels["gold_controls"]) == 3
    assert all(control["environment_valid"] for control in labels["gold_controls"])
    assert len(labels["records"]) == 6
    assert sum(record["correct"] for record in labels["records"]) == 3

    correct = [record for record in labels["records"] if record["correct"]]
    incorrect = [record for record in labels["records"] if not record["correct"]]
    assert all(record["sealed_baseline_decision"] == "accept" for record in labels["records"])
    assert all(record["sealed_devalign_decision"] == "accept" for record in correct)
    assert sum(record["sealed_devalign_decision"] == "accept" for record in incorrect) == 1
