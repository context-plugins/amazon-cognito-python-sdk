from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDeleteUserPoolReplica(str, Enum):
    AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_DELETE_USER_POOL_REPLICA = "AWSCognitoIdentityProviderService.DeleteUserPoolReplica"

    __str__ = str.__str__


XAmzTargetDeleteUserPoolReplicaOrStr: TypeAlias = Annotated[
    XAmzTargetDeleteUserPoolReplica | str, open_enum_validator(XAmzTargetDeleteUserPoolReplica)
]
