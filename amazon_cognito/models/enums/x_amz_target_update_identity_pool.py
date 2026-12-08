from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetUpdateIdentityPool(str, Enum):
    AWS_COGNITO_IDENTITY_SERVICE_UPDATE_IDENTITY_POOL = "AWSCognitoIdentityService.UpdateIdentityPool"

    __str__ = str.__str__


XAmzTargetUpdateIdentityPoolOrStr: TypeAlias = Annotated[
    XAmzTargetUpdateIdentityPool | str, open_enum_validator(XAmzTargetUpdateIdentityPool)
]
