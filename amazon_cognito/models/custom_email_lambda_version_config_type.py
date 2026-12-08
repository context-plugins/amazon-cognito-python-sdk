from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class CustomEmailLambdaVersionConfigType(SdkBaseModel):
    lambda_version: Literal["V1_0"] = Field(default="V1_0", alias="LambdaVersion")
    """The user pool trigger version of the request that Amazon Cognito sends to your Lambda function. Higher-numbered
    versions add fields that support new features. You must use a LambdaVersion of V1_0 with a custom sender
    function."""

    lambda_arn: str = Field(alias="LambdaArn")
    """The Amazon Resource Name (ARN) of the function that you want to assign to your Lambda trigger."""


class CustomEmailLambdaVersionConfigTypeDict(TypedDict):
    lambda_version: Literal["V1_0"]
    lambda_arn: str
