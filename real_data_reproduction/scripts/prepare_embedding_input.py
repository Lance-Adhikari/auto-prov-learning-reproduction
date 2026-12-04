"""
Prepare candidate embedding text by removing the outer CDM type wrapper.
Nested type information may remain and is diagnosed below.

This script:
1. Reads the balanced 250-record THEIA sample.
2. Removes the outer CDM type wrapper.
3. Converts the remaining payload to consistent text.
4. Keeps the ground-truth type separately for later evaluation.
5. Checks and diagnoses remaining occurrences of the type label.
"""

import json
from pathlib import Path


INPUT_FILE = (
    Path(__file__).resolve().parents[1]
    / "data"
    / "processed"
    / "theia_balanced_250.jsonl"
)

OUTPUT_FILE = (
    Path(__file__).resolve().parents[1]
    / "data"
    / "processed"
    / "theia_embedding_input_250.jsonl"
)

EXPECTED_TYPES = [
    "Event",
    "MemoryObject",
    "FileObject",
    "Subject",
    "NetFlowObject",
]


def extract_payload(record):
    """
    Return the payload inside the CDM datum wrapper.
    """
    datum = record.get("datum")

    if not isinstance(datum, dict) or len(datum) != 1:
        raise ValueError("Unexpected THEIA datum structure.")

    payload = next(iter(datum.values()))

    if not isinstance(payload, dict):
        raise ValueError(
            "Expected the CDM payload to be a dictionary."
        )

    return payload


def payload_to_text(payload):
    """
    Convert a payload into a consistent JSON text representation.
    """
    return json.dumps(
        payload,
        sort_keys=True,
        separators=(",", ":")
    )


def prepare_records(input_file, output_file):
    """
    Create embedding inputs while keeping ground truth separate.
    """
    prepared_count = 0

    with input_file.open(encoding="utf-8") as source:
        with output_file.open("w", encoding="utf-8") as destination:

            for line in source:
                item = json.loads(line)

                ground_truth_type = item["ground_truth_type"]
                record = item["record"]

                payload = extract_payload(record)
                embedding_text = payload_to_text(payload)

                # Only embedding_text should reach a model; the label is evaluation metadata.
                prepared_item = {
                    "ground_truth_type": ground_truth_type,
                    "embedding_text": embedding_text
                }

                destination.write(
                    json.dumps(prepared_item) + "\n"
                )

                prepared_count = prepared_count + 1

    return prepared_count


def count_label_leakage(output_file):
    """
    Count embedding texts that still contain their
    ground-truth type name.
    """
    # This case-sensitive substring check does not detect every form of leakage.
    leakage_count = 0

    with output_file.open(encoding="utf-8") as stream:
        for line in stream:
            item = json.loads(line)

            ground_truth_type = item["ground_truth_type"]
            embedding_text = item["embedding_text"]

            if ground_truth_type in embedding_text:
                leakage_count = leakage_count + 1

    return leakage_count


def diagnose_label_leakage(output_file):
    """
    Count remaining label occurrences by record type and
    display a small context around the first two matches
    for each type.
    """
    leakage_by_type = {}

    for record_type in EXPECTED_TYPES:
        leakage_by_type[record_type] = 0

    with output_file.open(encoding="utf-8") as stream:
        for line in stream:
            item = json.loads(line)

            label = item["ground_truth_type"]
            text = item["embedding_text"]

            if label in text:
                leakage_by_type[label] = leakage_by_type[label] + 1

                if leakage_by_type[label] <= 2:
                    position = text.find(label)

                    start = max(
                        0,
                        position - 100
                    )

                    end = min(
                        len(text),
                        position + len(label) + 100
                    )

                    print(
                        f"\nLeakage example for {label}:"
                    )

                    print(
                        text[start:end]
                    )

    print("\nLeakage by type:")
    print("----------------")

    for record_type in EXPECTED_TYPES:
        print(
            f"{record_type}: "
            f"{leakage_by_type[record_type]}"
        )

    return leakage_by_type


def main():
    """
    Prepare and verify embedding input.
    """
    OUTPUT_FILE.parent.mkdir(
        parents=True,
        exist_ok=True
    )

    prepared_count = prepare_records(
        INPUT_FILE,
        OUTPUT_FILE
    )

    leakage_count = count_label_leakage(
        OUTPUT_FILE
    )

    print("Embedding input preparation")
    print("---------------------------")

    print(
        f"\nRecords prepared: {prepared_count}"
    )

    print(
        f"Explicit label occurrences: {leakage_count}"
    )

    diagnose_label_leakage(
        OUTPUT_FILE
    )

    print(
        f"\nOutput file: {OUTPUT_FILE}"
    )


if __name__ == "__main__":
    main()