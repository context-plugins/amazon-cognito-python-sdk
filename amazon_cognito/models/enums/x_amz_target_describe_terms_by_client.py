from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDescribeTermsByClient(str, Enum):
    AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_DESCRIBE_TERMS_BY_CLIENT = "AWSCognitoIdentityProviderService.DescribeTermsByClient"

    __str__ = str.__str__


XAmzTargetDescribeTermsByClientOrStr: TypeAlias = Annotated[
    XAmzTargetDescribeTermsByClient | str, open_enum_validator(XAmzTargetDescribeTermsByClient)
]
