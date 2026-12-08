from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAdminAddUserToGroup(str, Enum):
    AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_ADMIN_ADD_USER_TO_GROUP = "AWSCognitoIdentityProviderService.AdminAddUserToGroup"

    __str__ = str.__str__


XAmzTargetAdminAddUserToGroupOrStr: TypeAlias = Annotated[
    XAmzTargetAdminAddUserToGroup | str, open_enum_validator(XAmzTargetAdminAddUserToGroup)
]
