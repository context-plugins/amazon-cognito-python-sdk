from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDescribeIdentityProvider(str, Enum):
    AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_DESCRIBE_IDENTITY_PROVIDER = "AWSCognitoIdentityProviderService.DescribeIdentityProvider"

    __str__ = str.__str__


XAmzTargetDescribeIdentityProviderOrStr: TypeAlias = Annotated[
    XAmzTargetDescribeIdentityProvider | str, open_enum_validator(XAmzTargetDescribeIdentityProvider)
]
