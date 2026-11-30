"""Inspect a bounded prefix of newline-delimited THEIA CDM records."""

import argparse
from collections import Counter
from itertools import islice
import json
from pathlib import Path

DEFAULT_INPUT = Path(__file__).resolve().parents[1] / "data/raw/ta1-theia-e3-official-5m.json"


def record_type(record):
    """Read the schema tag without confusing it with an event's type field."""
    if not isinstance(record, dict):
        raise ValueError("Record must be a JSON object.")
    datum = record.get("datum")
    if not isinstance(datum, dict) or len(datum) != 1:
        raise ValueError("Expected exactly one tagged object inside datum.")
    tag, payload = next(iter(datum.items()))
    if not isinstance(payload, dict) or not tag.startswith("com.bbn.tc.schema.avro.cdm"):
        raise ValueError("Expected a CDM schema tag with an object payload.")
    return tag.rsplit(".", 1)[-1]


def inspect_file(path, limit=20, preview=3):
    if limit < 1 or preview < 0:
        raise ValueError("limit must be positive and preview must be nonnegative.")
    counts, versions, sources = Counter(), Counter(), Counter()
    examples = []
    scanned = 0
    # islice stops before reading line limit + 1; no whole-file JSON load.
    with Path(path).open(encoding="utf-8-sig") as stream:
        for line_number, line in enumerate(islice(stream, limit), 1):
            try:
                record = json.loads(line)
                kind = record_type(record)
            except (ValueError, TypeError) as error:
                raise ValueError(f"Invalid record on line {line_number}: {error}") from error
            counts[kind] = counts[kind] + 1
            version = str(record.get("CDMVersion", "unknown"))
            versions[version] = versions[version] + 1
            source = str(record.get("source", "unknown"))
            sources[source] = sources[source] + 1
            scanned = scanned + 1
            if len(examples) < preview:
                examples.append({"record_number": line_number, "record_type": kind})
    return {
        "input_file": Path(path).name,
        "limit": limit,
        "records_scanned": scanned,
        "scope": "prefix only; not full-dataset counts",
        "record_type_counts": dict(sorted(counts.items())),
        "cdm_versions": dict(sorted(versions.items())),
        "sources": dict(sorted(sources.items())),
        "first_records": examples,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("path", nargs="?", type=Path, default=DEFAULT_INPUT)
    parser.add_argument("--limit", type=int, default=20)
    parser.add_argument("--preview", type=int, default=3)
    args = parser.parse_args()
    try:
        report = inspect_file(args.path, args.limit, args.preview)
    except (OSError, ValueError) as error:
        parser.exit(1, f"Error: {error}\n")
    print(json.dumps(report, indent=2))


if __name__ == "__main__":
    main()
