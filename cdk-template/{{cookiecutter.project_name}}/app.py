#!/usr/bin/env python3
import aws_cdk as cdk
from cdk_app.stack import CdkAppStack

app = cdk.App()
CdkAppStack(app, "{{cookiecutter.project_name}}")

app.synth()
