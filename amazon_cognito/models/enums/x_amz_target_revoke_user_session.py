from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetRevokeUserSession(str, Enum):
    AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_REVOKE_USER_SESSION = "AWSCognitoIdentityProviderService.RevokeUserSession"

    __str__ = str.__str__


XAmzTargetRevokeUserSessionOrStr: TypeAlias = Annotated[
    XAmzTargetRevokeUserSession | str, open_enum_validator(XAmzTargetRevokeUserSession)
]
