from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.lambda_version import LambdaVersionOrStr


class PreTokenGenerationVersionConfigType(SdkBaseModel):
    lambda_version: LambdaVersionOrStr = Field(alias="LambdaVersion")
    """The user pool trigger version of the request that Amazon Cognito sends to your Lambda function. Higher-numbered
    versions add fields that support new features."""

    lambda_arn: str = Field(alias="LambdaArn")
    """The Amazon Resource Name (ARN) of the function that you want to assign to your Lambda trigger. This parameter and
    the PreTokenGeneration property of LambdaConfig have the same value. For new instances of pre token generation
    triggers, set LambdaArn."""


class PreTokenGenerationVersionConfigTypeDict(TypedDict):
    lambda_version: LambdaVersionOrStr
    lambda_arn: str
