from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAdminResetUserPassword(str, Enum):
    AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_ADMIN_RESET_USER_PASSWORD = "AWSCognitoIdentityProviderService.AdminResetUserPassword"

    __str__ = str.__str__


XAmzTargetAdminResetUserPasswordOrStr: TypeAlias = Annotated[
    XAmzTargetAdminResetUserPassword | str, open_enum_validator(XAmzTargetAdminResetUserPassword)
]
