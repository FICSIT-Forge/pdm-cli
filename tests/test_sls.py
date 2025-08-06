from unittest.mock import patch, mock_open

from typer.testing import CliRunner

from pdm_cli.main import app

runner = CliRunner()


@patch("pdm_cli.sls.main._check_sam_cli")
@patch("subprocess.run")
def test_sls_init(mock_run, mock_check_sam_cli):
    result = runner.invoke(app, ["sls", "init"])
    assert result.exit_code == 0
    assert "Delegating control to AWS SAM CLI..." in result.stdout
    command = [
        "sam",
        "init",
        "--location",
        "./cdk-template",
    ]
    mock_run.assert_called_once_with(command)
    mock_check_sam_cli.assert_called_once()


@patch("pdm_cli.sls.main._check_sam_cli")
@patch("subprocess.run")
@patch("builtins.open", new_callable=mock_open)
@patch("yaml.safe_load")
@patch("shutil.make_archive")
@patch("sys.platform", "linux")
def test_sls_build(
    mock_make_archive,
    mock_safe_load,
    mock_open_file,
    mock_run,
    mock_check_sam_cli,
):
    mock_safe_load.return_value = {
        "Resources": {
            "MyLambdaFunction": {"Type": "AWS::Serverless::Function"}
        }
    }
    result = runner.invoke(app, ["sls", "build"])
    assert result.exit_code == 0
    assert "Synthesizing CDK app to template.yml..." in result.stdout
    assert "Building serverless project with AWS SAM..." in result.stdout
    assert "Packaging Lambda function..." in result.stdout
    assert "Created lambda_function.zip" in result.stdout

    mock_run.assert_any_call(["cdk", "synth"], stdout=mock_open_file(), check=True)
    mock_run.assert_any_call(
        ["sam", "build", "--template", "template.yml"], check=True
    )
    mock_make_archive.assert_called_once_with(
        "lambda_function", "zip", ".aws-sam/build/MyLambdaFunction"
    )
    mock_check_sam_cli.assert_called_once()


@patch("pdm_cli.sls.main._check_sam_cli")
@patch("subprocess.run")
def test_sls_test(mock_run, mock_check_sam_cli):
    result = runner.invoke(app, ["sls", "test"])
    assert result.exit_code == 0
    assert "Running local tests with AWS SAM..." in result.stdout
    mock_run.assert_called_once_with(["sam", "local", "invoke"])
    mock_check_sam_cli.assert_called_once()


@patch("shutil.which")
def test_check_sam_cli_not_found(mock_which):
    mock_which.return_value = None
    result = runner.invoke(app, ["sls", "init"])
    assert result.exit_code == 1
    assert "AWS SAM CLI is not installed" in result.stdout
