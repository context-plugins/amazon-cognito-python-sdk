from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGetCredentialsForIdentity(str, Enum):
    AWS_COGNITO_IDENTITY_SERVICE_GET_CREDENTIALS_FOR_IDENTITY = "AWSCognitoIdentityService.GetCredentialsForIdentity"

    __str__ = str.__str__


XAmzTargetGetCredentialsForIdentityOrStr: TypeAlias = Annotated[
    XAmzTargetGetCredentialsForIdentity | str, open_enum_validator(XAmzTargetGetCredentialsForIdentity)
]
