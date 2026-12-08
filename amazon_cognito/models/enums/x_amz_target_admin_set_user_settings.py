from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAdminSetUserSettings(str, Enum):
    AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_ADMIN_SET_USER_SETTINGS = "AWSCognitoIdentityProviderService.AdminSetUserSettings"

    __str__ = str.__str__


XAmzTargetAdminSetUserSettingsOrStr: TypeAlias = Annotated[
    XAmzTargetAdminSetUserSettings | str, open_enum_validator(XAmzTargetAdminSetUserSettings)
]
