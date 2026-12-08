from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAdminCreateUser(str, Enum):
    AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_ADMIN_CREATE_USER = "AWSCognitoIdentityProviderService.AdminCreateUser"

    __str__ = str.__str__


XAmzTargetAdminCreateUserOrStr: TypeAlias = Annotated[
    XAmzTargetAdminCreateUser | str, open_enum_validator(XAmzTargetAdminCreateUser)
]
