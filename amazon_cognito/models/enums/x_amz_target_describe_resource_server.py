from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDescribeResourceServer(str, Enum):
    AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_DESCRIBE_RESOURCE_SERVER = "AWSCognitoIdentityProviderService.DescribeResourceServer"

    __str__ = str.__str__


XAmzTargetDescribeResourceServerOrStr: TypeAlias = Annotated[
    XAmzTargetDescribeResourceServer | str, open_enum_validator(XAmzTargetDescribeResourceServer)
]
