from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDeleteIdentityPool(str, Enum):
    AWS_COGNITO_IDENTITY_SERVICE_DELETE_IDENTITY_POOL = "AWSCognitoIdentityService.DeleteIdentityPool"

    __str__ = str.__str__


XAmzTargetDeleteIdentityPoolOrStr: TypeAlias = Annotated[
    XAmzTargetDeleteIdentityPool | str, open_enum_validator(XAmzTargetDeleteIdentityPool)
]
