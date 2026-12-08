from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListResourceServers(str, Enum):
    AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_LIST_RESOURCE_SERVERS = "AWSCognitoIdentityProviderService.ListResourceServers"

    __str__ = str.__str__


XAmzTargetListResourceServersOrStr: TypeAlias = Annotated[
    XAmzTargetListResourceServers | str, open_enum_validator(XAmzTargetListResourceServers)
]
