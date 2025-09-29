# Code Extractor

Purpose
This component analyzes source code to identify accessed data elements and to infer processing purposes from implementation logic.

Scope
It implements:
1. AST-level parsing for Python and Java (extensible via Tree-sitter).
2. Control-flow and data-flow graphs to locate reads/writes of personal data.
3. Privacy concept mapping from identifiers, types, and I/O schemas to a normalized data category taxonomy.
4. Heuristics and optional embeddings to infer likely processing purposes from call graphs, module names, and comments.

Outputs
The extractor writes a JSON Lines file where each record contains:
- module_id and language
- data_accesses: list of {symbol, location, data_category, evidence}
- inferred_purposes: list with evidence
- relations: list of (data_category, purpose, code_location)
- provenance: repo commit, path, and hashing

Quick start
1. Install with Poetry.
   ```bash
   poetry install
   ```
2. Point to a repository path:
   ```bash
   poetry run code-extractor --repo /path/to/repo --out outputs/code.jsonl
   ```

Configuration
- config/mapping.yml: maps domain identifiers to data categories.
- config/languages.yml: language adapters and parser settings.
- config/purposes.yml: purpose heuristics and signals.

Environment variables
- LLM_API_KEY: optional, when enabling purpose inference via LLM prompts.

Testing
- Unit tests validate parsers on fixtures, mapping rules, and JSON schema conformance.

Notes
- The initial implementation supports Python and Java via LibCST/ast and javalang. Tree-sitter adapters enable extension to other languages.
