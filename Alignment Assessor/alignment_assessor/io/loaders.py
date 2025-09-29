import json, csv
from pathlib import Path
from typing import Dict, Set
import yaml
from .normalization import normalize_term
from ..model.entities import ArtifactEvidence, CodeEvidence, AlignmentInputs

class InputsLoader:
    def __init__(self, ontology: dict):
        self.cat_alias = (ontology or {}).get("category_aliases", {})
        self.pur_alias = (ontology or {}).get("purpose_aliases", {})

    def _c(self, s: str) -> str: return normalize_term(s, self.cat_alias)
    def _p(self, s: str) -> str: return normalize_term(s, self.pur_alias)

    def load_artifacts_from_features(self, features_dir: Path) -> ArtifactEvidence:
        declared, req = set(), {}
        artifact_id = features_dir.parent.name if features_dir.parent else "artifact"
        for p in features_dir.glob("*_features.csv"):
            with p.open("r", encoding="utf-8") as f:
                rdr = csv.DictReader(f)
                for row in rdr:
                    pur = self._p(row.get("purpose",""))
                    if not pur: continue
                    declared.add(pur)
                    for col,val in row.items():
                        if col in {"purpose","num_data_categories","num_relations"}: continue
                        if val and val != "0":
                            req.setdefault(pur,set()).add(self._c(col))
        return ArtifactEvidence(artifact_id=artifact_id, purposes=declared, required_by_purpose=req)

    def load_code_from_jsonl(self, code_jsonl: Path) -> CodeEvidence:
        accessed, by_pur, modules = set(), {}, []
        with code_jsonl.open("r", encoding="utf-8") as f:
            for line in f:
                j = json.loads(line)
                modules.append(j.get("module_id",""))
                cats = { self._c(d.get("category","")) for d in j.get("data_accesses",[]) if d.get("category") }
                accessed |= cats
                for p in j.get("purposes",[]):
                    pur = self._p(p.get("name",""))
                    if pur: by_pur.setdefault(pur,set()).update(cats)
        return CodeEvidence(modules=modules, accessed_categories=accessed, by_purpose=by_pur)

    def compose(self, features_dir: Path, code_jsonl: Path) -> AlignmentInputs:
        return AlignmentInputs(self.load_artifacts_from_features(features_dir), self.load_code_from_jsonl(code_jsonl))