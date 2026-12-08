from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDescribeUserPoolClient(str, Enum):
    AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_DESCRIBE_USER_POOL_CLIENT = "AWSCognitoIdentityProviderService.DescribeUserPoolClient"

    __str__ = str.__str__


XAmzTargetDescribeUserPoolClientOrStr: TypeAlias = Annotated[
    XAmzTargetDescribeUserPoolClient | str, open_enum_validator(XAmzTargetDescribeUserPoolClient)
]
