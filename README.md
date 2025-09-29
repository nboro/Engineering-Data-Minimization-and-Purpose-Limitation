# Engineering Data Minimization and Purpose Limitation Pipeline

Purpose
This repository provides an initial implementation blueprint for verifying Data Minimization and Purpose Limitation by aligning claims in privacy-related artifacts with observations from source code. It contains three components: Artifact Extractor, Code Extractor and Alignment Assessor.

Overview
- Artifact Extractor parses privacy-related artifacts and normalizes declared data categories and processing purposes.
- Code Extractor analyzes the codebase to recover accessed data and infer processing purposes.
- Alignment Assessor aligns artifact claims and code observations to compute the Data Minimization Indicator, Purpose Alignment Score, and Compatibility Ratio.

Diagram
![Framework](assets/pl_dm_framework.png)

Structure
- Artifact Extractor/
- Code Extractor/
- Alignment Assessor/
- assets/

Quick start
1. Enter a component directory and install with Poetry.
2. Run the provided CLI to produce intermediate JSONL outputs.
3. Use Alignment Assessor to compute the metrics.

Inputs and outputs
- artifacts.jsonl produced by Artifact Extractor.
- code.jsonl produced by Code Extractor.
- metrics.json, alignment matrices, and a brief report produced by Alignment Assessor.

Notes
The initial version emphasizes deterministic steps. Semantic alignment and summarization can optionally use an LLM backend configured via environment variables.
