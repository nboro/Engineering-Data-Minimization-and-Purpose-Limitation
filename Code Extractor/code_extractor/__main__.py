
import typer

app = typer.Typer(add_completion=False)

@app.callback()
def main():
    """CLI entry point."""
    pass

if __name__ == "__main__":
    app()
