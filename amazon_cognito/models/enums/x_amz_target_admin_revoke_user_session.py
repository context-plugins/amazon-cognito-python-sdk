from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAdminRevokeUserSession(str, Enum):
    AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_ADMIN_REVOKE_USER_SESSION = "AWSCognitoIdentityProviderService.AdminRevokeUserSession"

    __str__ = str.__str__


XAmzTargetAdminRevokeUserSessionOrStr: TypeAlias = Annotated[
    XAmzTargetAdminRevokeUserSession | str, open_enum_validator(XAmzTargetAdminRevokeUserSession)
]
