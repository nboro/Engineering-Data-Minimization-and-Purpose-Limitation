# Alignment Assessor

Purpose
This component aligns artifact-level declarations with code-level observations and computes the Data Minimization Indicator, the Purpose Alignment Score, and the Compatibility Ratio.

Inputs
- artifacts.jsonl from Artifact Extractor
- code.jsonl from Code Extractor

Outputs
- metrics.json with per-purpose and global scores
- matrices/*.csv with alignment matrices and confusion details
- report.md with thresholds, decisions, and provenance links

Metrics
- Data Minimization Indicator (per purpose): compares required versus accessed data with penalties for undeclared access and declared-but-unaccessed items.
- Purpose Alignment Score: evaluates semantic fit between activities and declared purposes, conditioned on minimization.
- Compatibility Ratio: checks whether residual activities remain compatible given a threshold.

CLI
```bash
poetry install
poetry run alignment-assessor           --artifacts outputs/artifacts.jsonl           --code outputs/code.jsonl           --tau-dm 0.8           --tau-compat 0.7           --out outputs/assessment
```

Configuration
- config/weights.yml: penalties and weights for DM.
- config/thresholds.yml: τDM and τC defaults.
- config/ontology.yml: taxonomy and term normalizers.

Environment variables
- LLM_API_KEY: optional if semantic alignment uses an embedding or LLM backend.

Testing
- Unit tests cover alignment functions, metric calculus, and CSV/JSON outputs.
