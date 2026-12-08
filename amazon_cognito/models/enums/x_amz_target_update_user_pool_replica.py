from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetUpdateUserPoolReplica(str, Enum):
    AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_UPDATE_USER_POOL_REPLICA = "AWSCognitoIdentityProviderService.UpdateUserPoolReplica"

    __str__ = str.__str__


XAmzTargetUpdateUserPoolReplicaOrStr: TypeAlias = Annotated[
    XAmzTargetUpdateUserPoolReplica | str, open_enum_validator(XAmzTargetUpdateUserPoolReplica)
]
