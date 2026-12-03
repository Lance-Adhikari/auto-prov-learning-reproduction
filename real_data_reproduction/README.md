# Real-Data Reproduction

Workspace for Auto-Prov experiments using DARPA Transparent Computing E3 THEIA logs.

- `data/raw/`: original dataset files, stored locally.
- `data/processed/`: prepared samples and labels, stored locally.
- `scripts/`: acquisition, preprocessing, and experiment scripts.
- `notebooks/`: exploratory analysis.
- `results/`: small summaries, metrics, and figures.

Status: Steps 5 through 6D are complete. The inspector streams record-type counts, and the sampler scans the full local THEIA file to select 50 records from each of five types with seed 42. The shuffled 250-record sample remains local. See [commands](scripts/README.md) and [results](results/README.md).

These are pilot settings, not verified Auto-Prov author settings. The original download source still needs verification.

Next is Step 6E: independently review the sample and determine which schema tags and other type-revealing information must be hidden before embedding. The current output retains original records and ground-truth labels and is not ready for embedding. RoBERTa, MPNet, DistilBERT, DBStream, and ARI evaluation remain future work.
