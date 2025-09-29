
from pathlib import Path
from typing import List
from ..model.entities import ArtifactRecord

class TextReportExporter:
    def __init__(self, out_dir: Path):
        self.out_dir = out_dir
        self.out_dir.mkdir(parents=True, exist_ok=True)

    def export(self, rec: ArtifactRecord) -> Path:
        path = self.out_dir / f"{rec.artifact_id}_report.txt"
        lines: List[str] = []
        lines.append(f"Artifact: {rec.artifact_id}")
        lines.append("")
        lines.append("Data collected, Type:")
        seen = set()
        for dc in rec.data_categories:
            key = (dc.name, dc.type)
            if key in seen:
                continue
            seen.add(key)
            lines.append(f"- {dc.name}, {dc.type}")
        lines.append("")
        lines.append("Purpose collected:")
        pset = sorted({p.name for p in rec.purposes})
        for p in pset:
            lines.append(f"- {p}")
        lines.append("")
        lines.append("Relations (data -> purpose):")
        for d, p in sorted(set(rec.relations)):
            lines.append(f"- {d} -> {p}")
        path.write_text('\n'.join(lines), encoding='utf-8')
        return path
