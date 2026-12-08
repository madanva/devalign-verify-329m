"""Generate vector figures for the CS 329M final report."""

from __future__ import annotations

import json
import os
from pathlib import Path
import tempfile

os.environ.setdefault("MPLCONFIGDIR", str(Path(tempfile.gettempdir()) / "devalign-matplotlib"))
os.environ.setdefault("XDG_CACHE_HOME", str(Path(tempfile.gettempdir()) / "devalign-cache"))
os.environ.setdefault("MPLBACKEND", "Agg")

import matplotlib

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import FancyArrowPatch, FancyBboxPatch


ROOT = Path(__file__).parents[1]
OUT = ROOT / "outputs" / "figures"
OUT.mkdir(exist_ok=True)
SUMMARY = ROOT / "outputs" / "release_summary.json"


def load_summary() -> dict[str, object]:
    return json.loads(SUMMARY.read_text(encoding="utf-8"))

NAVY = "#172738"
SLATE = "#60758A"
GRID = "#D8E1E8"
TEAL = "#169D8C"
BLUE = "#197FB0"
ORANGE = "#D95F02"
PURPLE = "#6B4FAF"
PALE = "#F4F7F9"

plt.rcParams.update(
    {
        "font.family": "DejaVu Sans",
        "font.size": 10,
        "axes.labelcolor": NAVY,
        "axes.edgecolor": SLATE,
        "axes.titlecolor": NAVY,
        "xtick.color": SLATE,
        "ytick.color": SLATE,
        "pdf.fonttype": 42,
        "ps.fonttype": 42,
    }
)


def save(fig: plt.Figure, name: str) -> None:
    fig.savefig(OUT / f"{name}.pdf", bbox_inches="tight", facecolor="white")
    fig.savefig(OUT / f"{name}.png", dpi=240, bbox_inches="tight", facecolor="white")
    plt.close(fig)


def rounded_box(ax, xy, width, height, title, lines, color):
    x, y = xy
    box = FancyBboxPatch(
        (x, y),
        width,
        height,
        boxstyle="round,pad=0.018,rounding_size=0.025",
        linewidth=1.6,
        edgecolor=color,
        facecolor="white",
    )
    ax.add_patch(box)
    ax.text(x + width / 2, y + height * 0.68, title, ha="center", va="center", color=NAVY, weight="bold", fontsize=11)
    ax.text(x + width / 2, y + height * 0.34, lines, ha="center", va="center", color=SLATE, fontsize=9, linespacing=1.25)


def system_overview() -> None:
    fig, ax = plt.subplots(figsize=(11.2, 3.4))
    ax.set_xlim(0, 1)
    ax.set_ylim(0, 1)
    ax.axis("off")

    rounded_box(ax, (0.02, 0.50), 0.18, 0.34, "Inputs", "candidate repair\nissue and repository", BLUE)
    rounded_box(ax, (0.02, 0.08), 0.18, 0.27, "Customer choices", "four plan comparisons", PURPLE)
    rounded_box(ax, (0.27, 0.50), 0.19, 0.34, "Allowed plans", "contract-grounded\nexecutable checks", TEAL)
    rounded_box(ax, (0.27, 0.08), 0.19, 0.27, "Preference model", "cost and evidence\ntradeoff", PURPLE)
    rounded_box(ax, (0.53, 0.29), 0.19, 0.34, "Policy compiler", "assurance minimum\nthen customer fit", ORANGE)
    rounded_box(ax, (0.79, 0.29), 0.19, 0.34, "Agent action", "run check\nask or defer", TEAL)

    arrows = [
        ((0.20, 0.67), (0.27, 0.67)),
        ((0.20, 0.215), (0.27, 0.215)),
        ((0.46, 0.67), (0.53, 0.52)),
        ((0.46, 0.215), (0.53, 0.40)),
        ((0.72, 0.46), (0.79, 0.46)),
    ]
    for start, end in arrows:
        ax.add_patch(FancyArrowPatch(start, end, arrowstyle="-|>", mutation_scale=13, linewidth=1.5, color=SLATE))

    save(fig, "system_overview")


def historical_replay() -> None:
    summary = load_summary()["historical_replay"]
    policies = ["Always accept", "Issue-level", "Issue + scoped", "Deeper check"]
    correct = np.array(summary["correct_accepted"])
    incorrect = np.array(summary["incorrect_accepted"])
    x = np.arange(len(policies))
    width = 0.34

    fig, ax = plt.subplots(figsize=(8.2, 3.6))
    ax.bar(x - width / 2, correct, width, color=TEAL, label="Correct repairs accepted")
    ax.bar(x + width / 2, incorrect, width, color=ORANGE, label="Incorrect repairs accepted")
    ax.set_ylabel("Repairs")
    ax.set_xticks(x, policies)
    ax.set_ylim(0, 17)
    ax.grid(axis="y", color=GRID, linewidth=0.8)
    ax.set_axisbelow(True)
    ax.spines[["top", "right"]].set_visible(False)
    ax.legend(frameon=False, ncol=2, loc="upper center", bbox_to_anchor=(0.5, 1.10))
    for xpos, values in ((x - width / 2, correct), (x + width / 2, incorrect)):
        for xx, value in zip(xpos, values):
            ax.text(xx, value + 0.35, str(value), ha="center", fontsize=9, color=NAVY)
    save(fig, "historical_replay")


def prospective_studies() -> None:
    studies = load_summary()["prospective_studies"]
    labels = ["State owner", "Mixed portfolio", "Contract gate"]
    correct_base = np.array([study["baseline"]["correct_rate"] for study in studies])
    correct_system = np.array([study["devalign"]["correct_rate"] for study in studies])
    false_base = np.array([study["baseline"]["incorrect_rate"] for study in studies])
    false_system = np.array([study["devalign"]["incorrect_rate"] for study in studies])
    y = np.arange(len(labels))

    fig, axes = plt.subplots(1, 2, figsize=(10.7, 4.0), sharey=True)
    panels = [
        (axes[0], correct_base, correct_system, "Correct-repair acceptance", "Higher is better"),
        (axes[1], false_base, false_system, "Incorrect-repair acceptance", "Lower is better"),
    ]
    for ax, baseline, system, title, subtitle in panels:
        for row, left, right in zip(y, baseline, system):
            ax.plot([left, right], [row - 0.07, row + 0.07], color=GRID, linewidth=3, zorder=1)
        ax.scatter(baseline, y - 0.07, s=60, facecolor="white", edgecolor=SLATE, linewidth=2, label="Issue-level baseline", zorder=3)
        ax.scatter(system, y + 0.07, s=60, color=TEAL, label="DevAlign policy", zorder=3)
        ax.set_xlim(-0.05, 1.05)
        ax.set_xticks([0, 0.25, 0.5, 0.75, 1.0], ["0", "25", "50", "75", "100"])
        ax.set_xlabel("Percent")
        ax.set_title(title, weight="bold", fontsize=11.5, pad=14)
        ax.text(0.5, 1.02, subtitle, transform=ax.transAxes, ha="center", color=SLATE, fontsize=9)
        ax.grid(axis="x", color=GRID, linewidth=0.8)
        ax.set_axisbelow(True)
        ax.spines[["top", "right", "left"]].set_visible(False)
        ax.tick_params(axis="y", length=0)
    axes[0].set_yticks(y, labels)
    axes[0].invert_yaxis()
    handles, legend_labels = axes[1].get_legend_handles_labels()
    fig.legend(
        handles,
        legend_labels,
        frameon=False,
        loc="upper center",
        bbox_to_anchor=(0.5, 1.04),
        ncol=2,
        fontsize=8.5,
    )
    save(fig, "prospective_studies")


def check_requirements() -> None:
    fig, ax = plt.subplots(figsize=(9.8, 2.8))
    ax.set_xlim(0, 1)
    ax.set_ylim(0, 1)
    ax.axis("off")

    boxes = [
        (0.04, "Public contract", "Does the expected behavior\nfollow from public evidence?", BLUE),
        (0.365, "Executable validity", "Does the fixture reach the\nintended semantic assertion?", TEAL),
        (0.69, "Target alignment", "Do the public task and the\nevaluation target agree?", PURPLE),
    ]
    for x, title, text, color in boxes:
        rounded_box(ax, (x, 0.30), 0.27, 0.44, title, text, color)
    for x in (0.31, 0.635):
        ax.add_patch(FancyArrowPatch((x, 0.52), (x + 0.045, 0.52), arrowstyle="-|>", mutation_scale=13, linewidth=1.5, color=SLATE))
    ax.text(0.5, 0.12, "A check may block completion only when all three conditions hold", ha="center", color=NAVY, weight="bold", fontsize=10.5)
    save(fig, "check_requirements")


if __name__ == "__main__":
    system_overview()
    historical_replay()
    prospective_studies()
    check_requirements()
