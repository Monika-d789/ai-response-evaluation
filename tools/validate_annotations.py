#!/usr/bin/env python3
"""Validate the structure and label values in an annotation CSV.

Usage:
    python tools/validate_annotations.py path/to/annotations.csv
Only Python's standard library is required.
"""
import csv
import sys
from collections import Counter
from pathlib import Path

REQUIRED_COLUMNS = {"record_id", "text", "intent_label", "sentiment_label"}
VALID_INTENTS = {"ORDER_STATUS", "REFUND_REQUEST", "GENERAL_ENQUIRY", "FEEDBACK"}
VALID_SENTIMENTS = {"POSITIVE", "NEUTRAL", "NEGATIVE"}


def validate(path: Path) -> int:
    errors = []
    counts = Counter()
    seen_ids = set()

    try:
        with path.open("r", encoding="utf-8-sig", newline="") as handle:
            reader = csv.DictReader(handle)
            columns = set(reader.fieldnames or [])
            missing = REQUIRED_COLUMNS - columns
            if missing:
                print("ERROR: Missing required columns: " + ", ".join(sorted(missing)))
                return 1

            for line_number, row in enumerate(reader, start=2):
                record_id = (row.get("record_id") or "").strip()
                text = (row.get("text") or "").strip()
                intent = (row.get("intent_label") or "").strip()
                sentiment = (row.get("sentiment_label") or "").strip()

                if not record_id:
                    errors.append(f"Line {line_number}: record_id is empty")
                elif record_id in seen_ids:
                    errors.append(f"Line {line_number}: duplicate record_id '{record_id}'")
                seen_ids.add(record_id)

                if not text:
                    errors.append(f"Line {line_number}: text is empty")
                if intent not in VALID_INTENTS:
                    errors.append(f"Line {line_number}: invalid intent_label '{intent}'")
                else:
                    counts[f"intent:{intent}"] += 1
                if sentiment not in VALID_SENTIMENTS:
                    errors.append(f"Line {line_number}: invalid sentiment_label '{sentiment}'")
                else:
                    counts[f"sentiment:{sentiment}"] += 1

    except OSError as exc:
        print(f"ERROR: Cannot read file: {exc}")
        return 1

    if errors:
        print(f"Validation failed with {len(errors)} issue(s):")
        for error in errors:
            print(f"- {error}")
        return 1

    print("Validation passed.")
    print(f"Records checked: {sum(1 for _ in counts.values()) if False else len(seen_ids)}")
    print("Intent label counts:")
    for label in sorted(VALID_INTENTS):
        print(f"  {label}: {counts[f'intent:{label}']}")
    print("Sentiment label counts:")
    for label in sorted(VALID_SENTIMENTS):
        print(f"  {label}: {counts[f'sentiment:{label}']}")
    return 0


if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Usage: python tools/validate_annotations.py path/to/annotations.csv")
        raise SystemExit(2)
    raise SystemExit(validate(Path(sys.argv[1])))
