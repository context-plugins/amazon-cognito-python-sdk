from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAdminListGroupsForUser(str, Enum):
    AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_ADMIN_LIST_GROUPS_FOR_USER = "AWSCognitoIdentityProviderService.AdminListGroupsForUser"

    __str__ = str.__str__


XAmzTargetAdminListGroupsForUserOrStr: TypeAlias = Annotated[
    XAmzTargetAdminListGroupsForUser | str, open_enum_validator(XAmzTargetAdminListGroupsForUser)
]
