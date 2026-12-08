from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListUserPoolClients(str, Enum):
    AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_LIST_USER_POOL_CLIENTS = "AWSCognitoIdentityProviderService.ListUserPoolClients"

    __str__ = str.__str__


XAmzTargetListUserPoolClientsOrStr: TypeAlias = Annotated[
    XAmzTargetListUserPoolClients | str, open_enum_validator(XAmzTargetListUserPoolClients)
]
