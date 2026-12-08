from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGetUserPoolMfaConfig(str, Enum):
    AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_GET_USER_POOL_MFA_CONFIG = "AWSCognitoIdentityProviderService.GetUserPoolMfaConfig"

    __str__ = str.__str__


XAmzTargetGetUserPoolMfaConfigOrStr: TypeAlias = Annotated[
    XAmzTargetGetUserPoolMfaConfig | str, open_enum_validator(XAmzTargetGetUserPoolMfaConfig)
]
