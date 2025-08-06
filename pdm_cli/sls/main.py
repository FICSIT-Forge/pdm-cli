import shutil
import subprocess
import sys
import os
import typer
import yaml

app = typer.Typer()


def _check_sam_cli():
    if not shutil.which("sam"):
        print("AWS SAM CLI is not installed. Please install it to continue.")
        print("Installation instructions: https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/serverless-sam-cli-install.html")
        raise typer.Exit(code=1)


@app.command()
def init():
    """
    Initialize a new serverless project using AWS SAM and the default CDK template.
    """
    _check_sam_cli()
    print("Delegating control to AWS SAM CLI...")
    command = [
        "sam",
        "init",
        "--location",
        "./cdk-template",
    ]
    subprocess.run(command)


@app.command()
def build():
    """
    Build the serverless project using AWS SAM.
    """
    _check_sam_cli()

    print("Synthesizing CDK app to template.yml...")
    if sys.platform == "win32":
        subprocess.run(
            "cdk synth > template.yml",
            shell=True,
            check=True,
            encoding="utf-8",
        )
    else:
        with open("template.yml", "w", encoding="utf-8") as f:
            subprocess.run(["cdk", "synth"], stdout=f, check=True)

    print("Building serverless project with AWS SAM...")
    subprocess.run(["sam", "build", "--template", "template.yml"], check=True)

    print("Packaging Lambda function...")
    with open("template.yml", "r", encoding="utf-8") as f:
        template = yaml.safe_load(f)
        for resource, properties in template.get("Resources", {}).items():
            if properties.get("Type") == "AWS::Serverless::Function":
                function_name = resource
                break
        else:
            print("No Lambda function found in template.yml")
            raise typer.Exit(code=1)

    build_dir = os.path.join(".aws-sam", "build", function_name)
    shutil.make_archive("lambda_function", "zip", build_dir)
    print("Created lambda_function.zip")


@app.command()
def test():
    """
    Run tests for the serverless project using AWS SAM.
    """
    _check_sam_cli()
    print("Running local tests with AWS SAM...")
    subprocess.run(["sam", "local", "invoke"])
