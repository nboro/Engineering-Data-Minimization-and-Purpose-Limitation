# Alignment Assessor

Purpose
Compute three metrics by aligning artifact declarations with code observations, as defined in the manuscript:
1. Data Minimization Indicator (per purpose and global).
2. Purpose Alignment Score.
3. Compatibility Ratio.

Inputs
- Artifact features directory produced by Artifact Extractor (outputs/features).
- Code observations JSONL produced by Code Extractor (outputs/code.jsonl).

Outputs
- outputs/metrics.json
- outputs/matrices/required.csv and accessed.csv
- outputs/report.md

Run
poetry install
poetry run alignment-assessor run --artifacts /path/to/artifact_features_dir --code /path/to/code.jsonl --out outputs --tau-dm 0.8 --tau-compat 0.7