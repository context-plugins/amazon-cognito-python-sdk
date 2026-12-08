from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAdminSetUserPassword(str, Enum):
    AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_ADMIN_SET_USER_PASSWORD = "AWSCognitoIdentityProviderService.AdminSetUserPassword"

    __str__ = str.__str__


XAmzTargetAdminSetUserPasswordOrStr: TypeAlias = Annotated[
    XAmzTargetAdminSetUserPassword | str, open_enum_validator(XAmzTargetAdminSetUserPassword)
]
