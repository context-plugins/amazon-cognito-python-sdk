from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGetIdentityPoolRoles(str, Enum):
    AWS_COGNITO_IDENTITY_SERVICE_GET_IDENTITY_POOL_ROLES = "AWSCognitoIdentityService.GetIdentityPoolRoles"

    __str__ = str.__str__


XAmzTargetGetIdentityPoolRolesOrStr: TypeAlias = Annotated[
    XAmzTargetGetIdentityPoolRoles | str, open_enum_validator(XAmzTargetGetIdentityPoolRoles)
]
