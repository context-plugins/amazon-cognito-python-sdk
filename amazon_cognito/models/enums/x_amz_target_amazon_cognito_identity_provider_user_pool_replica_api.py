from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAmazonCognitoIdentityProviderUserPoolReplicaApi(str, Enum):
    AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_CREATE_USER_POOL_REPLICA = "AWSCognitoIdentityProviderService.CreateUserPoolReplica"

    __str__ = str.__str__


XAmzTargetAmazonCognitoIdentityProviderUserPoolReplicaApiOrStr: TypeAlias = Annotated[
    XAmzTargetAmazonCognitoIdentityProviderUserPoolReplicaApi | str,
    open_enum_validator(XAmzTargetAmazonCognitoIdentityProviderUserPoolReplicaApi),
]
