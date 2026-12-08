from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListUserSessions(str, Enum):
    AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_LIST_USER_SESSIONS = "AWSCognitoIdentityProviderService.ListUserSessions"

    __str__ = str.__str__


XAmzTargetListUserSessionsOrStr: TypeAlias = Annotated[
    XAmzTargetListUserSessions | str, open_enum_validator(XAmzTargetListUserSessions)
]
