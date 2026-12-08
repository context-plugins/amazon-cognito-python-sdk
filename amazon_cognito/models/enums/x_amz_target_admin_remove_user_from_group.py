from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAdminRemoveUserFromGroup(str, Enum):
    AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_ADMIN_REMOVE_USER_FROM_GROUP = "AWSCognitoIdentityProviderService.AdminRemoveUserFromGroup"

    __str__ = str.__str__


XAmzTargetAdminRemoveUserFromGroupOrStr: TypeAlias = Annotated[
    XAmzTargetAdminRemoveUserFromGroup | str, open_enum_validator(XAmzTargetAdminRemoveUserFromGroup)
]
