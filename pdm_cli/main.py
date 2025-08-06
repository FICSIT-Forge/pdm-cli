import typer
from typing_extensions import Annotated

from pdm_cli.sls.main import app as sls_app

__version__ = "0.1.0"


def version_callback(value: bool):
    if value:
        print(f"pdm version: {__version__}")
        raise typer.Exit()


app = typer.Typer()
app.add_typer(sls_app, name="sls")


@app.callback()
def main(
    version: Annotated[
        bool,
        typer.Option("--version", "-v", callback=version_callback, is_eager=True),
    ] = None,
):
    """
    Manage Python dependencies, run tests, and package projects.
    """
    pass


if __name__ == "__main__":
    app()
