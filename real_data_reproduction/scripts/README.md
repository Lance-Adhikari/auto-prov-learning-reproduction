# THEIA Inspector

Read a bounded prefix of newline-delimited JSON, identify record types from the CDM schema tag inside `datum`, and count the types found.

From the repository root:

```bash
python real_data_reproduction/scripts/inspect_theia.py
python real_data_reproduction/scripts/inspect_theia.py --limit 100 --preview 10
python real_data_reproduction/scripts/inspect_theia.py /path/to/theia.json --limit 20
```

The default is 20 records and three preview labels. Only one line is loaded at a time; raw record contents are not printed. Invalid JSON or schema structure stops the scan with a line number. Counts describe only the inspected prefix and are not balanced samples or dataset-wide totals.

The input must contain one JSON record per line. No additional dependencies are required.
