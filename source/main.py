from typing import Optional
import typer
from controller import ingest, bronze_to_silver_local, consumer

__app_name__ = "Technical-test"
__version__ = "0.0.1"

app = typer.Typer()
app.add_typer(ingest.app, name="ingest")
app.add_typer(bronze_to_silver_local.app, name="bronze_silver")
app.add_typer(consumer.app, name="consumer")

def _version_callback(value: bool) -> None:
    if value:
        typer.echo(f"{__app_name__} v{__version__}")
        raise typer.Exit()

@app.callback()
def main(version: Optional[bool] = typer.Option(
    None,
    "--version",
    "-v",
    help="Show the application's version and exit.",
    callback=_version_callback,
    is_eager=True,
)
) -> None:
    return


if __name__ == '__main__':
    app()