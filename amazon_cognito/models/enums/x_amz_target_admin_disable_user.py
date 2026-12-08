from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAdminDisableUser(str, Enum):
    AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_ADMIN_DISABLE_USER = "AWSCognitoIdentityProviderService.AdminDisableUser"

    __str__ = str.__str__


XAmzTargetAdminDisableUserOrStr: TypeAlias = Annotated[
    XAmzTargetAdminDisableUser | str, open_enum_validator(XAmzTargetAdminDisableUser)
]
