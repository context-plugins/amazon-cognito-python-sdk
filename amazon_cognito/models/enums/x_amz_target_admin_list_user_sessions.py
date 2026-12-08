from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAdminListUserSessions(str, Enum):
    AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_ADMIN_LIST_USER_SESSIONS = "AWSCognitoIdentityProviderService.AdminListUserSessions"

    __str__ = str.__str__


XAmzTargetAdminListUserSessionsOrStr: TypeAlias = Annotated[
    XAmzTargetAdminListUserSessions | str, open_enum_validator(XAmzTargetAdminListUserSessions)
]
