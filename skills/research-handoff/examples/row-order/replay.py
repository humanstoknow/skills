#!/usr/bin/env python3
"""Replay a positional comparison and the scorecard's ID-based comparison."""

import csv
from pathlib import Path


def read_teams(path, column):
    teams = {}
    with path.open(newline="", encoding="utf-8") as file:
        for row in csv.DictReader(file):
            ticket = row["ticket_id"]
            if not ticket or ticket in teams:
                raise ValueError(f"Empty or repeated ticket ID in {path.name}: {ticket!r}")
            teams[ticket] = row[column]
    return teams


if __name__ == "__main__":
    folder = Path(__file__).parent
    labels = read_teams(folder / "labels.csv", "team")
    predictions = read_teams(folder / "predictions.csv", "predicted_team")
    if labels.keys() != predictions.keys():
        raise SystemExit("The two files cover different ticket IDs")

    by_row = sum(a == b for a, b in zip(labels.values(), predictions.values()))
    by_id = sum(expected == predictions[ticket] for ticket, expected in labels.items())
    print(f"Joined by row position: {by_row}/{len(labels)} correct")
    print(f"Joined by ticket ID:    {by_id}/{len(labels)} correct")
    if (by_row, by_id, len(labels)) != (6, 2, 6):
        raise SystemExit("Replay differs from the published fixture results")
