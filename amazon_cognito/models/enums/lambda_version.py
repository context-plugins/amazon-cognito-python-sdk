from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class LambdaVersion(str, Enum):
    """The user pool trigger version of the request that Amazon Cognito sends to your Lambda function. Higher-numbered
    versions add fields that support new features."""

    V1_0 = "V1_0"
    V2_0 = "V2_0"
    V3_0 = "V3_0"

    __str__ = str.__str__


LambdaVersionOrStr: TypeAlias = Annotated[LambdaVersion | str, open_enum_validator(LambdaVersion)]
