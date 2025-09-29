import typer, yaml
from pathlib import Path
from .pipeline.run import AlignmentPipeline

app = typer.Typer(add_completion=False)

@app.command()
def run(artifacts: str = typer.Option(..., help="Path to Artifact Extractor features dir (e.g., outputs/features)"),
        code: str = typer.Option(..., help="Path to Code Extractor code.jsonl"),
        out: str = typer.Option("outputs", help="Output directory"),
        tau_dm: float = typer.Option(None, help="Override tau_dm"),
        tau_compat: float = typer.Option(None, help="Override tau_compat")):
    base = Path(__file__).resolve().parents[1]
    thresholds = yaml.safe_load((base/"config"/"thresholds.yml").read_text())
    weights = yaml.safe_load((base/"config"/"weights.yml").read_text())
    ontology = yaml.safe_load((base/"config"/"ontology.yml").read_text())
    if tau_dm is not None: thresholds["tau_dm"] = float(tau_dm)
    if tau_compat is not None: thresholds["tau_compat"] = float(tau_compat)
    AlignmentPipeline(thresholds["tau_dm"], thresholds["tau_compat"], weights, ontology).run(
        Path(artifacts), Path(code), Path(out)
    )

if __name__ == "__main__":
    app()