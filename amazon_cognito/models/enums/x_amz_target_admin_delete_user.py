from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAdminDeleteUser(str, Enum):
    AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_ADMIN_DELETE_USER = "AWSCognitoIdentityProviderService.AdminDeleteUser"

    __str__ = str.__str__


XAmzTargetAdminDeleteUserOrStr: TypeAlias = Annotated[
    XAmzTargetAdminDeleteUser | str, open_enum_validator(XAmzTargetAdminDeleteUser)
]
