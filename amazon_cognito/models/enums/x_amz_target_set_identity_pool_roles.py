from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetSetIdentityPoolRoles(str, Enum):
    AWS_COGNITO_IDENTITY_SERVICE_SET_IDENTITY_POOL_ROLES = "AWSCognitoIdentityService.SetIdentityPoolRoles"

    __str__ = str.__str__


XAmzTargetSetIdentityPoolRolesOrStr: TypeAlias = Annotated[
    XAmzTargetSetIdentityPoolRoles | str, open_enum_validator(XAmzTargetSetIdentityPoolRoles)
]
