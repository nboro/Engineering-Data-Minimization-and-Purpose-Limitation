# Artifact Extractor

Purpose
This component extracts declared personal data categories and processing purposes from privacy-related artifacts such as Privacy Policies, Data Processing Agreements, and DPIAs. It builds a normalized schema suitable for alignment with source code.

Scope
It implements four technique families aligned with the manuscript:
1. Pattern and rule-based extraction for explicit statements (Legalease-aligned patterns, regex, lexical cues).
2. Semantic frame and role labeling to capture who/what/why relations around data processing.
3. Weak supervision with embeddings to group and label spans into data categories and purposes.
4. LLM-assisted summaries for consolidation under strict prompts and guardrails.

Outputs
The extractor writes a JSON Lines file where each record contains:
- artifact_id
- sections: list of section descriptors
- data_categories: normalized list with offsets and evidence
- purposes: normalized list with offsets and evidence
- relations: list of (data_category, purpose, evidence_id) tuples
- provenance: hashing and section anchors for auditability

Quick start
1. Install with Poetry.
   ```bash
   poetry install
   poetry run python -m spacy download en_core_web_sm
   ```
2. Prepare inputs under data/artifacts/*.pdf|*.md|*.txt.
3. Run the CLI:
   ```bash
   poetry run artifact-extractor --in data/artifacts --out outputs/artifacts.jsonl
   ```

Configuration
- config/patterns.yml: pattern rules and lexical cues.
- config/categories.yml: target taxonomy for data categories.
- config/purposes.yml: target taxonomy for purposes.
- config/llm.yml: provider, model, and rate limits.

Environment variables
- LLM_API_KEY: key for the configured provider (only needed if LLM-assisted summaries are enabled).

Testing
- Unit tests cover pattern rules, normalizers, and JSON schema validation.

Notes
- LLM usage is optional and controlled via config; default pipeline runs with deterministic components only.
