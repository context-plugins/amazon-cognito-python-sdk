from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDeleteIdentities(str, Enum):
    AWS_COGNITO_IDENTITY_SERVICE_DELETE_IDENTITIES = "AWSCognitoIdentityService.DeleteIdentities"

    __str__ = str.__str__


XAmzTargetDeleteIdentitiesOrStr: TypeAlias = Annotated[
    XAmzTargetDeleteIdentities | str, open_enum_validator(XAmzTargetDeleteIdentities)
]
