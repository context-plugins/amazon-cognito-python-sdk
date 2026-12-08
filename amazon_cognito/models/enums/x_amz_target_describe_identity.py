from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDescribeIdentity(str, Enum):
    AWS_COGNITO_IDENTITY_SERVICE_DESCRIBE_IDENTITY = "AWSCognitoIdentityService.DescribeIdentity"

    __str__ = str.__str__


XAmzTargetDescribeIdentityOrStr: TypeAlias = Annotated[
    XAmzTargetDescribeIdentity | str, open_enum_validator(XAmzTargetDescribeIdentity)
]
