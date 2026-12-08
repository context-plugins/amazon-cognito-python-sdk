from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGetOpenIdTokenForDeveloperIdentity(str, Enum):
    AWS_COGNITO_IDENTITY_SERVICE_GET_OPEN_ID_TOKEN_FOR_DEVELOPER_IDENTITY = "AWSCognitoIdentityService.GetOpenIdTokenForDeveloperIdentity"

    __str__ = str.__str__


XAmzTargetGetOpenIdTokenForDeveloperIdentityOrStr: TypeAlias = Annotated[
    XAmzTargetGetOpenIdTokenForDeveloperIdentity | str,
    open_enum_validator(XAmzTargetGetOpenIdTokenForDeveloperIdentity),
]
