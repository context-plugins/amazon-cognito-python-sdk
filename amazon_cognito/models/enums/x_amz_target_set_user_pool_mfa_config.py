from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetSetUserPoolMfaConfig(str, Enum):
    AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_SET_USER_POOL_MFA_CONFIG = "AWSCognitoIdentityProviderService.SetUserPoolMfaConfig"

    __str__ = str.__str__


XAmzTargetSetUserPoolMfaConfigOrStr: TypeAlias = Annotated[
    XAmzTargetSetUserPoolMfaConfig | str, open_enum_validator(XAmzTargetSetUserPoolMfaConfig)
]
