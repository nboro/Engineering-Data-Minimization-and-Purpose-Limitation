from pathlib import Path
class MarkdownReport:
    def __init__(self, out_dir: Path):
        self.path = out_dir / "report.md"; out_dir.mkdir(parents=True, exist_ok=True)
    def write(self, summary: dict):
        lines = [
            "# Alignment Assessment", "",
            "## Thresholds",
            f"- tau_dm: {summary['thresholds']['tau_dm']}",
            f"- tau_compat: {summary['thresholds']['tau_compat']}",
            "", "## Global",
            f"- Data Minimization: {summary['global']['dm']:.3f}",
            f"- Purpose Alignment: {summary['global']['purpose_alignment']:.3f}",
            f"- Compatibility: {summary['global']['compatibility']:.3f}", "", "## Per-purpose DM"
        ]
        for p, v in summary["per_purpose_dm"].items():
            lines.append(f"- {p}: {v:.3f}")
        self.path.write_text("\n".join(lines), encoding="utf-8")
        return self.path