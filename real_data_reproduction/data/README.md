# THEIA Data

The user-supplied THEIA E3 file was installed locally on November 30, 2026. It contains newline-delimited JSON with CDM version 18 and `SOURCE_LINUX_THEIA` in the inspected prefix.

| Artifact | Bytes | SHA-256 |
|---|---:|---|
| `ta1-theia-e3-official-5m.json` | 771879841 | `f32cbafe3227bbb482980f04d9e9bc854f1ed113b4f3983263ff2a8fa2bb3e09` |
| `ta1-theia-e3-official-5m.json.tar.gz` | 28549962 | `8bfd590022b3674eb43808c42c7a74348909b5e152f0449af69a85ff37a9cdf6` |

The extracted JSON matched the archive member by SHA-256 before relocation, and its checksum was verified again afterward. This verifies local integrity, not authenticity against a publisher checksum. The exact download URL, original download date, and usage terms were not supplied and remain unverified.

The JSON is stored in `raw/`. The original archive remains in Downloads. Raw and processed data are excluded from GitHub; only documentation and empty-directory markers are tracked here.

Run `python real_data_reproduction/scripts/inspect_theia.py` from the repository root to inspect the first 20 records. The script does not modify the dataset. No preprocessing, balanced sampling, embedding, or clustering has been performed.
