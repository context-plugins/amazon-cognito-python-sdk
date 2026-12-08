from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetUnlinkDeveloperIdentity(str, Enum):
    AWS_COGNITO_IDENTITY_SERVICE_UNLINK_DEVELOPER_IDENTITY = "AWSCognitoIdentityService.UnlinkDeveloperIdentity"

    __str__ = str.__str__


XAmzTargetUnlinkDeveloperIdentityOrStr: TypeAlias = Annotated[
    XAmzTargetUnlinkDeveloperIdentity | str, open_enum_validator(XAmzTargetUnlinkDeveloperIdentity)
]
