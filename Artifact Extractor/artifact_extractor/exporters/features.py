
import csv
from pathlib import Path
from typing import Dict, List
from ..model.entities import ArtifactRecord

class FeaturesExporter:
    def __init__(self, out_dir: Path):
        self.out_dir = out_dir
        self.out_dir.mkdir(parents=True, exist_ok=True)

    def export(self, rec: ArtifactRecord) -> Path:
        path = self.out_dir / f"{rec.artifact_id}_features.csv"
        dc_vocab = sorted({dc.name for dc in rec.data_categories})
        purposes = sorted({p for p in (n for _, n in rec.relations)} | {p.name for p in rec.purposes})
        rel_by_purpose: Dict[str, List[str]] = {p: [] for p in purposes}
        for d, p in rec.relations:
            rel_by_purpose.setdefault(p, []).append(d)
        fields = ["purpose"] + dc_vocab + ["num_data_categories", "num_relations"]
        with path.open('w', newline='', encoding='utf-8') as f:
            w = csv.DictWriter(f, fieldnames=fields)
            w.writeheader()
            for p in purposes:
                row = {k: 0 for k in fields}
                row["purpose"] = p
                cats = set(rel_by_purpose.get(p, []))
                for c in cats:
                    if c in row:
                        row[c] = 1
                row["num_data_categories"] = len(cats)
                row["num_relations"] = len(rel_by_purpose.get(p, []))
                w.writerow(row)
        return path
