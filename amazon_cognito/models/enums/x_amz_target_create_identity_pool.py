from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetCreateIdentityPool(str, Enum):
    AWS_COGNITO_IDENTITY_SERVICE_CREATE_IDENTITY_POOL = "AWSCognitoIdentityService.CreateIdentityPool"

    __str__ = str.__str__


XAmzTargetCreateIdentityPoolOrStr: TypeAlias = Annotated[
    XAmzTargetCreateIdentityPool | str, open_enum_validator(XAmzTargetCreateIdentityPool)
]
