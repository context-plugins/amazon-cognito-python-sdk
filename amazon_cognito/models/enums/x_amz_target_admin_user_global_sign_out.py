from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAdminUserGlobalSignOut(str, Enum):
    AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_ADMIN_USER_GLOBAL_SIGN_OUT = "AWSCognitoIdentityProviderService.AdminUserGlobalSignOut"

    __str__ = str.__str__


XAmzTargetAdminUserGlobalSignOutOrStr: TypeAlias = Annotated[
    XAmzTargetAdminUserGlobalSignOut | str, open_enum_validator(XAmzTargetAdminUserGlobalSignOut)
]
