from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetSetUserSettings(str, Enum):
    AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_SET_USER_SETTINGS = "AWSCognitoIdentityProviderService.SetUserSettings"

    __str__ = str.__str__


XAmzTargetSetUserSettingsOrStr: TypeAlias = Annotated[
    XAmzTargetSetUserSettings | str, open_enum_validator(XAmzTargetSetUserSettings)
]
