from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetChangePassword(str, Enum):
    AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_CHANGE_PASSWORD = "AWSCognitoIdentityProviderService.ChangePassword"

    __str__ = str.__str__


XAmzTargetChangePasswordOrStr: TypeAlias = Annotated[
    XAmzTargetChangePassword | str, open_enum_validator(XAmzTargetChangePassword)
]
