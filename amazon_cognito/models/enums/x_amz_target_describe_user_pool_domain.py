from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDescribeUserPoolDomain(str, Enum):
    AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_DESCRIBE_USER_POOL_DOMAIN = "AWSCognitoIdentityProviderService.DescribeUserPoolDomain"

    __str__ = str.__str__


XAmzTargetDescribeUserPoolDomainOrStr: TypeAlias = Annotated[
    XAmzTargetDescribeUserPoolDomain | str, open_enum_validator(XAmzTargetDescribeUserPoolDomain)
]
