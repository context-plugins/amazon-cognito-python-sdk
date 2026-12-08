from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetUnlinkIdentity(str, Enum):
    AWS_COGNITO_IDENTITY_SERVICE_UNLINK_IDENTITY = "AWSCognitoIdentityService.UnlinkIdentity"

    __str__ = str.__str__


XAmzTargetUnlinkIdentityOrStr: TypeAlias = Annotated[
    XAmzTargetUnlinkIdentity | str, open_enum_validator(XAmzTargetUnlinkIdentity)
]
