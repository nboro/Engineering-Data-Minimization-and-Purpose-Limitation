
import typer
from pathlib import Path
from .pipeline.pipeline import ArtifactPipeline

app = typer.Typer(add_completion=False)

@app.command()
def run(in_dir: str = typer.Argument(..., help="Directory containing .txt/.docx artifacts"),
        out_dir: str = typer.Option("outputs", help="Output directory"),
        ):
    in_path = Path(in_dir)
    out_path = Path(out_dir)
    reports = out_path / "reports"
    features = out_path / "features"
    ArtifactPipeline().run(in_path, reports, features)

if __name__ == "__main__":
    app()
