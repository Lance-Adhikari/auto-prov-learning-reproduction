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

## Balanced sampling: Steps 5 through 6D

Repeated prefix inspections show changing class proportions. Events account for 9,801 of the first 10,000 records (98.01%), while MemoryObject rises from 29 in that prefix to 12,125 in the first 100,000. Full prefix counts are saved in [the sampling summary](theia_sampling_summary.json).

The sampler uses reservoir sampling across the full file instead of taking the first 50 occurrences. Each type retains up to 50 records, then all selected records are shuffled.

| Type | Found in full file | Selected |
|---|---:|---:|
| Event | 915,579 | 50 |
| MemoryObject | 139,712 | 50 |
| FileObject | 20,012 | 50 |
| Subject | 13,916 | 50 |
| NetFlowObject | 907 | 50 |

The saved sample contains 250 records. A fresh full-file run with seed 42 reproduced the existing sample byte for byte, and all stored labels match their original CDM schema tags. The summary includes the sample SHA-256 without publishing raw records. These balanced pilot proportions do not represent the natural stream distribution.

At the end of Step 6D, Step 6E remained pending: review label leakage and define masked embedding inputs. Separating `ground_truth_type` alone is insufficient because the original `datum` schema tag still exposes the record type. No embeddings, DBStream clustering, or ARI results have been produced for this sample.

## Step 6E: verification and initial wrapper removal

The [preparation summary](theia_embedding_preparation_summary.json) records the latest verified results:

- 250 records, 50 per type, with zero schema-label mismatches.
- All 250 original records contain their own type label.
- Removing the outer wrapper leaves 50 prepared texts containing their own label, all Subject records.
- Regenerating the candidate inputs matches the saved local file byte for byte; its SHA-256 is included in the summary.

These counts use case-sensitive substring matching against each record's own label. Zero matches for the other types does not establish that their payloads are free of type clues. Full masking and embedding/clustering experiments remain unfinished. Raw records and prepared inputs stay local.
