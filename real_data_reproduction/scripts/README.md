# THEIA Scripts

Read a bounded prefix of newline-delimited JSON, identify record types from the CDM schema tag inside `datum`, and count the types found.

From the repository root:

```bash
python real_data_reproduction/scripts/inspect_theia.py
python real_data_reproduction/scripts/inspect_theia.py --limit 100 --preview 10
python real_data_reproduction/scripts/inspect_theia.py /path/to/theia.json --limit 20
```

The default is 20 records and three preview labels. Only one line is loaded at a time; raw record contents are not printed. Invalid JSON or schema structure stops the scan with a line number. Counts describe only the inspected prefix and are not balanced samples or dataset-wide totals.

The input must contain one JSON record per line. No additional dependencies are required.

## Balanced sample

```bash
python real_data_reproduction/scripts/build_balanced_sample.py
```

Scans the full default raw file using one reservoir per type: Event, MemoryObject, FileObject, Subject, and NetFlowObject. It keeps 50 records per type, validates availability, shuffles them, and saves `data/processed/theia_balanced_250.jsonl` under the real-data folder. Seed 42 reproduces the sample for the same input order and Python random implementation. Memory holds at most 250 selected records plus the current line.

Each output item contains `ground_truth_type` and the original `record`. Both raw and processed datasets are ignored by Git. Host and Principal are excluded from this pilot because they were rare in inspected prefixes. The 50/type and seed settings are pilot choices, not established paper settings. Label masking is still pending; do not embed the stored records as-is.
