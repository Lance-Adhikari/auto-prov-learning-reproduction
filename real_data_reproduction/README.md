# Real-Data Reproduction

Workspace for planned Auto-Prov experiments using DARPA Transparent Computing E3 THEIA logs.

- `data/raw/`: original dataset files, stored locally.
- `data/processed/`: prepared samples and labels, stored locally.
- `scripts/`: acquisition, preprocessing, and experiment scripts.
- `notebooks/`: exploratory analysis.
- `results/`: small summaries, metrics, and figures.

Status: the user-supplied THEIA JSON is installed locally and the first 20 records have been inspected. The [inspector](scripts/README.md) streams a bounded prefix; [results](results/README.md) report the observed types. Raw data stays out of GitHub.

Planned experiments are the Figure 3a embedding comparison (RoBERTa, MPNet, and DistilBERT) and Figure 3b streaming-clustering comparison, evaluated with Adjusted Rand Index (ARI). The original download source still needs verification. Balanced sampling and the embedding/clustering experiments have not started.
