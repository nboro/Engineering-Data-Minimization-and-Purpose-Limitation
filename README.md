# Engineering Data Minimization and Purpose Limitation Pipeline

Purpose
This repository provides an initial implementation baseline for verifying Data Minimization and Purpose Limitation by aligning declarations in privacy-related artifacts with observations from source code. It contains three components: Artifact Extractor, Code Extractor, and Alignment Assessor.

Overview
- Artifact Extractor extracts declared data categories and processing purposes from privacy-related artifacts and exports per-tech outputs plus a consolidated feature table.
- Code Extractor analyzes the codebase (Python, Java, Scala) using AST/CFG/PDG and semantic mapping to export normalized code observations.
- Alignment Assessor aligns artifact declarations and code observations to compute the Data Minimization Indicator (DM), the Purpose Alignment Score (PA), and the Compatibility Ratio (CR).

Diagram
![Framework](assets/pl_dm_framework.png)

Structure
- Artifact Extractor/
- Code Extractor/
- Alignment Assessor/
- assets/

Quick start
1) Artifact Extractor
   - Place .txt or .docx under Artifact Extractor/inputs/
   - Run: `poetry run artifact-extractor run inputs --out outputs`
   - Outputs (consolidated): Artifact Extractor/outputs/reports/*.txt, Artifact Extractor/outputs/features/*.csv
   - Per-tech outputs: Artifact Extractor/outputs/per_tech/<tech>/...
2) Code Extractor
   - Point to a repository: `poetry run code-extractor run --repo /path/to/repo --out outputs --langs py,java,scala`
   - Outputs: Code Extractor/outputs/code.jsonl, reports, features, and GraphML under outputs/graphs/
3) Alignment Assessor
   - Run: `poetry run alignment-assessor run --artifacts "Artifact Extractor/outputs/features" --code "Code Extractor/outputs/code.jsonl" --out outputs --tau-dm 0.8 --tau-compat 0.7`
   - Outputs: Alignment Assessor/outputs/metrics.json, Alignment Assessor/outputs/matrices/*.csv, Alignment Assessor/outputs/report.md

Inputs and outputs
- Artifact features: CSV files in Artifact Extractor/outputs/features/
- Code observations: Code Extractor/outputs/code.jsonl
- Metrics and matrices: Alignment Assessor/outputs/

Notes
- LLM-assisted steps are optional and controlled via environment variables (e.g., LLM_API_KEY). Defaults run deterministically.
- Model names and thresholds are set in each component's config/*.yml and can be changed without modifying code.
