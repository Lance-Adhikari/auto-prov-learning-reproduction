"""
Verify the balanced THEIA sample and check for label leakage.
"""

import json
from collections import Counter
from pathlib import Path

INPUT_FILE = (
    Path(__file__).resolve().parents[1]
    / "data"
    / "processed"
    / "theia_balanced_250.jsonl"
)

EXPECTED_TYPES = [
    "Event",
    "MemoryObject",
    "FileObject",
    "Subject",
    "NetFlowObject",
]

EXPECTED_PER_TYPE = 50

def get_actual_record_type(record):
    """
    Extract the actual CDM record type from the original THEIA record.
    """
    datum = record.get("datum")

    if not isinstance(datum, dict) or len(datum) != 1:
        return None

    tag = next(iter(datum))

    return tag.rsplit(".", 1)[-1]

def verify_sample(input_file):
    """
    Verify record count, class balance, and ground-truth labels.
    """
    label_counts = Counter()
    total_records = 0
    mismatches = []

    with input_file.open(encoding="utf-8") as stream:
        for line_number, line in enumerate(stream, 1):
            item = json.loads(line)

            ground_truth_type = item["ground_truth_type"]
            record = item["record"]

            actual_type = get_actual_record_type(record)

            label_counts[ground_truth_type] = label_counts[ground_truth_type] + 1
            total_records = total_records + 1

            if ground_truth_type != actual_type:
                mismatches.append(
                    {
                        "line": line_number,
                        "ground_truth": ground_truth_type,
                        "actual": actual_type
                    }
                )

    return total_records, label_counts, mismatches

def check_label_leakage(input_file):
    """
    Check whether the explicit ground-truth type appears in the stored record.
    """
    leakage_count = 0

    with input_file.open(encoding="utf-8") as stream:
        for line in stream:
            item = json.loads(line)

            ground_truth_type = item["ground_truth_type"]
            record_text = json.dumps(item["record"])

            if ground_truth_type in record_text:
                leakage_count = leakage_count + 1

    return leakage_count

def main():
    """
    Run all verification checks.
    """
    total_records, label_counts, mismatches = verify_sample(INPUT_FILE)

    print("Balanced sample verification")
    print("----------------------------")

    print(f"\nTotal records: {total_records}")

    print("\nRecords per type:")

    for record_type in EXPECTED_TYPES:
        print(f"{record_type}: {label_counts[record_type]}")

    print(f"\nLabel mismatches: {len(mismatches)}")

    leakage_count = check_label_leakage(INPUT_FILE)

    print(f"Records containing explicit type label: {leakage_count}")

    expected_total = len(EXPECTED_TYPES) * EXPECTED_PER_TYPE

    if (
        total_records == expected_total
        and all(
            label_counts[record_type] == EXPECTED_PER_TYPE
            for record_type in EXPECTED_TYPES
        )
        and len(mismatches) == 0
    ):
        print("\nVerification: PASSED")
    else:
        print("\nVerification: FAILED")


if __name__ == "__main__":
    main()