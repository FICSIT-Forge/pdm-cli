from typer.testing import CliRunner

from pdm_cli.main import __version__, app

runner = CliRunner()


def test_version():
    result = runner.invoke(app, ["--version"])
    assert result.exit_code == 0
    assert f"pdm version: {__version__}" in result.stdout
