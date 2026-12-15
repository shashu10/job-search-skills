"""Count one task's explicit quality reviews. Reads stdin, writes no state."""

from __future__ import annotations

import json
import sys

# (distinct reviews required, useful reviews required)
WINDOWS = {"role": (10, 9), "contact": (10, 9), "resume": (5, 5), "answer": (3, 3)}


def summarize(data: dict) -> dict:
    """Input is a chronological projection of one comparable scope, oldest first."""
    if not isinstance(data, dict) or data.keys() != {"task", "scope", "events"}:
        raise ValueError("Expected task, scope and events.")
    task, scope, events = data["task"], data["scope"], data["events"]
    if not isinstance(task, str) or task not in WINDOWS:
        raise ValueError("Choose role, contact, resume or answer.")
    if not isinstance(scope, str) or not scope.strip() or not isinstance(events, list):
        raise ValueError("Provide one scope ID and a list of events.")
    size, minimum = WINDOWS[task]
    ratings: dict[str, str] = {}
    for event in events:
        if not isinstance(event, dict):
            raise ValueError("Each event must be an object.")
        if event.keys() == {"reset"} and event["reset"] is True:
            ratings.clear()
            continue
        if event.keys() != {"item", "rating"}:
            raise ValueError("Expected item and rating, or a reset event.")
        item, rating = event["item"], event["rating"]
        if not isinstance(item, str) or not item.strip() or rating not in ("useful", "missed", "skip"):
            raise ValueError("Provide a stable item ID and a valid review.")
        if rating != "skip":
            # Revising a vote replaces its value without refreshing its position.
            ratings[item.strip()] = rating

    window = list(ratings.values())[-size:]
    useful = window.count("useful")
    return {
        "task": task, "reviewed": len(window), "useful": useful,
        "window": size, "minimum_useful": minimum,
        "threshold_met": len(window) == size and useful >= minimum,
    }


def main() -> int:
    try:
        result = summarize(json.load(sys.stdin))
    except (ValueError, RecursionError):
        print("Invalid review input. Keep full review and check the projection.", file=sys.stderr)
        return 2
    print(json.dumps(result))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
