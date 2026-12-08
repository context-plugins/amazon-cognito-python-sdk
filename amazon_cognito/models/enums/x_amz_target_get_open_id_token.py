from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGetOpenIdToken(str, Enum):
    AWS_COGNITO_IDENTITY_SERVICE_GET_OPEN_ID_TOKEN = "AWSCognitoIdentityService.GetOpenIdToken"

    __str__ = str.__str__


XAmzTargetGetOpenIdTokenOrStr: TypeAlias = Annotated[
    XAmzTargetGetOpenIdToken | str, open_enum_validator(XAmzTargetGetOpenIdToken)
]
