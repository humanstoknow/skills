#!/usr/bin/env python3
"""Replay the submitted summary and the scoring rule on the bundled fixture."""

import csv
from collections import Counter
from fractions import Fraction
from pathlib import Path


def load_counts():
    with Path(__file__).with_name("runs.csv").open(newline="", encoding="utf-8") as file:
        rows = list(csv.DictReader(file))
    assigned = [f"fix-{i:02d}" for i in range(1, 13)]
    if sorted(row["task_id"] for row in rows) != assigned:
        raise ValueError("Expected one result per agent for each of the 12 assigned fixes")
    counts = {}
    for agent in ("baseline", "candidate"):
        counts[agent] = Counter(row[agent] for row in rows)
        if counts[agent].keys() - {"pass", "fail", "timeout"}:
            raise ValueError(f"Unexpected outcome for {agent}")
    return counts


def score(counts, include_timeouts):
    scores = {}
    for agent, outcomes in counts.items():
        denominator = outcomes["pass"] + outcomes["fail"]
        if include_timeouts:
            denominator += outcomes["timeout"]
        scores[agent] = (outcomes["pass"], denominator)
    return scores


def show(label, scores):
    rates = {agent: Fraction(*pair) for agent, pair in scores.items()}
    winners = [agent for agent, rate in rates.items() if rate == max(rates.values())]
    winner = winners[0] if len(winners) == 1 else "tie"
    details = [f"{agent} {n}/{d} ({float(rates[agent]):.1%})" for agent, (n, d) in scores.items()]
    print(f"{label}: {', '.join(details)}. Winner: {winner}.")


if __name__ == "__main__":
    counts = load_counts()
    reported = score(counts, include_timeouts=False)
    assigned = score(counts, include_timeouts=True)
    show("Submitted denominator", reported)
    show("Scorecard denominator", assigned)
    expected_report = {"baseline": (8, 12), "candidate": (7, 8)}
    expected_assigned = {"baseline": (8, 12), "candidate": (7, 12)}
    if reported != expected_report or assigned != expected_assigned:
        raise SystemExit("Replay differs from the published fixture results")
