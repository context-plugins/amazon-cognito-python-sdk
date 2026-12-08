from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetRevokeToken(str, Enum):
    AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_REVOKE_TOKEN = "AWSCognitoIdentityProviderService.RevokeToken"

    __str__ = str.__str__


XAmzTargetRevokeTokenOrStr: TypeAlias = Annotated[
    XAmzTargetRevokeToken | str, open_enum_validator(XAmzTargetRevokeToken)
]
