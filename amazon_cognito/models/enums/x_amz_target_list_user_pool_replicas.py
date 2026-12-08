from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListUserPoolReplicas(str, Enum):
    AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_LIST_USER_POOL_REPLICAS = "AWSCognitoIdentityProviderService.ListUserPoolReplicas"

    __str__ = str.__str__


XAmzTargetListUserPoolReplicasOrStr: TypeAlias = Annotated[
    XAmzTargetListUserPoolReplicas | str, open_enum_validator(XAmzTargetListUserPoolReplicas)
]
