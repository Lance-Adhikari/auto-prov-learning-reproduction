# THEIA Inspection Results

`theia_first_20_summary.json` records the first bounded inspection on November 30, 2026. It contains counts and type labels only, not raw log records.

| Record type | Count in first 20 records |
|---|---:|
| Event | 11 |
| FileObject | 4 |
| Subject | 2 |
| Host | 1 |
| Principal | 1 |
| NetFlowObject | 1 |

The first three records are Host, Principal, and Subject. All 20 inspected records report CDM version 18 and `SOURCE_LINUX_THEIA`. These are prefix counts, not full-dataset totals or clustering results.

The first Host matches the supplied example (desktop host, eth0 interface). The Principal is local with userId 116. The Subject is a process with cid 29105 and a PostgreSQL command line. Full records remain local.

Reproduce with `python real_data_reproduction/scripts/inspect_theia.py`. Input sizes and SHA-256 hashes are documented in [data notes](../data/README.md).

Embeddings, DBStream, label masking, and ARI evaluation remain future work. Record-type tags must be kept separate from future embedding inputs to avoid directly exposing evaluation labels.
