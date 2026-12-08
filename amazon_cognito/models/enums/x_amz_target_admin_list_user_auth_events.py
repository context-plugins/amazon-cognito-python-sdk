from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAdminListUserAuthEvents(str, Enum):
    AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_ADMIN_LIST_USER_AUTH_EVENTS = "AWSCognitoIdentityProviderService.AdminListUserAuthEvents"

    __str__ = str.__str__


XAmzTargetAdminListUserAuthEventsOrStr: TypeAlias = Annotated[
    XAmzTargetAdminListUserAuthEvents | str, open_enum_validator(XAmzTargetAdminListUserAuthEvents)
]
