from aws_cdk import (
    Stack,
)
from aws_cdk import (
    aws_apigateway as apigateway,
)
from aws_cdk import (
    aws_lambda as _lambda,
)
from constructs import Construct


class CdkAppStack(Stack):
    def __init__(self, scope: Construct, construct_id: str, **kwargs) -> None:
        super().__init__(scope, construct_id, **kwargs)

        self.hello_lambda = _lambda.Function(
            self,
            "HelloLambda",
            runtime=_lambda.Runtime.PYTHON_3_9,
            code=_lambda.Code.from_asset("lambda_handler"),
            handler="main.handler",
        )

        api = apigateway.SpecRestApi(
            self,
            "SpecRestApi",
            api_definition=apigateway.ApiDefinition.from_asset("openapi.yaml"),
        )
        api.root.add_method("ANY")
