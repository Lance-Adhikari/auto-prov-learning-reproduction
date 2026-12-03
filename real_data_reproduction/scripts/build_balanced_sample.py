"""
Build a balanced random sample from the THEIA E3 dataset.
"""

import json
import random
from pathlib import Path

INPUT_FILE = (
    Path(__file__).resolve().parents[1]
    / "data"
    / "raw"
    / "ta1-theia-e3-official-5m.json"
)

OUTPUT_FILE = (
    Path(__file__).resolve().parents[1]
    / "data"
    / "processed"
    / "theia_balanced_250.jsonl"
)

TARGET_TYPES = [
    "Event",
    "MemoryObject",
    "FileObject",
    "Subject",
    "NetFlowObject",
]

SAMPLES_PER_TYPE = 50

RANDOM_SEED = 42


def get_record_type(record):
    """
    Return the CDM record type stored inside datum.
    """
    datum = record.get("datum")

    if not isinstance(datum, dict) or len(datum) != 1:
        return None

    tag = next(iter(datum))

    return tag.rsplit(".", 1)[-1]


def build_reservoir_samples(input_file):
    """
    Scan the THEIA file and keep a random sample for each target type.
    """
    random.seed(RANDOM_SEED)

    samples = {}
    counts_seen = {}

    for record_type in TARGET_TYPES:
        samples[record_type] = []
        counts_seen[record_type] = 0

    with Path(input_file).open(encoding="utf-8-sig") as stream:
        for line in stream:
            record = json.loads(line)
            record_type = get_record_type(record)

            if record_type not in TARGET_TYPES:
                continue

            counts_seen[record_type] = counts_seen[record_type] + 1

            if len(samples[record_type]) < SAMPLES_PER_TYPE:
                samples[record_type].append(record)

            else:
                # Each occurrence has the same chance of entering its type reservoir.
                random_index = random.randint(
                    0,
                    counts_seen[record_type] - 1
                )

                if random_index < SAMPLES_PER_TYPE:
                    samples[record_type][random_index] = record

    return samples, counts_seen


def save_balanced_sample(samples, output_file):
    """
    Combine the samples, shuffle them, and save them as JSON Lines.
    """
    balanced_records = []

    for record_type in TARGET_TYPES:
        if len(samples[record_type]) < SAMPLES_PER_TYPE:
            raise ValueError(
                f"Not enough {record_type} records. "
                f"Found {len(samples[record_type])}, "
                f"but need {SAMPLES_PER_TYPE}."
            )

        for record in samples[record_type]:
            balanced_records.append(
                {
                    "ground_truth_type": record_type,
                    "record": record
                }
            )

    # Preserve labels for evaluation; these records are not masked embedding inputs.
    random.shuffle(balanced_records)

    output_file.parent.mkdir(parents=True, exist_ok=True)

    with output_file.open("w", encoding="utf-8") as stream:
        for item in balanced_records:
            stream.write(json.dumps(item) + "\n")

    return balanced_records


def main():
    """
    Build and save the balanced THEIA sample.
    """
    print("Scanning THEIA dataset...")

    samples, counts_seen = build_reservoir_samples(INPUT_FILE)

    print("\nRecords found in the full dataset:")

    for record_type in TARGET_TYPES:
        print(f"{record_type}: {counts_seen[record_type]}")

    balanced_records = save_balanced_sample(
        samples,
        OUTPUT_FILE
    )

    print("\nBalanced sample created:")

    for record_type in TARGET_TYPES:
        print(f"{record_type}: {SAMPLES_PER_TYPE}")

    print(f"\nTotal records: {len(balanced_records)}")
    print(f"Random seed: {RANDOM_SEED}")
    print(f"Output file: {OUTPUT_FILE}")


if __name__ == "__main__":
    main()