# Real-Data Reproduction

Workspace for Auto-Prov experiments using DARPA Transparent Computing E3 THEIA logs.

- `data/raw/`: original dataset files, stored locally.
- `data/processed/`: prepared samples and labels, stored locally.
- `scripts/`: acquisition, preprocessing, and experiment scripts.
- `notebooks/`: exploratory analysis.
- `results/`: small summaries, metrics, and figures.

Status: Steps 5 through 6D are complete. The inspector streams record-type counts, and the sampler scans the full local THEIA file to select 50 records from each of five types with seed 42. The shuffled 250-record sample remains local. See [commands](scripts/README.md) and [results](results/README.md).

These are pilot settings, not verified Auto-Prov author settings. The original download source still needs verification.

Step 6E is in progress: the sample passes count and label verification, and candidate embedding text is prepared by removing the outer CDM wrapper and serializing the payload consistently. Labels remain in a separate field. The diagnostic still finds the Subject label in all 50 Subject texts; masking is not complete. RoBERTa, MPNet, DistilBERT, DBStream, and ARI evaluation remain future work.
