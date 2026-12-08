from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDescribeIdentityPool(str, Enum):
    AWS_COGNITO_IDENTITY_SERVICE_DESCRIBE_IDENTITY_POOL = "AWSCognitoIdentityService.DescribeIdentityPool"

    __str__ = str.__str__


XAmzTargetDescribeIdentityPoolOrStr: TypeAlias = Annotated[
    XAmzTargetDescribeIdentityPool | str, open_enum_validator(XAmzTargetDescribeIdentityPool)
]
