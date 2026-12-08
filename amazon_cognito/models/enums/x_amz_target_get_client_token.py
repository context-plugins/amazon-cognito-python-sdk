from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGetClientToken(str, Enum):
    AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_GET_CLIENT_TOKEN = "AWSCognitoIdentityProviderService.GetClientToken"

    __str__ = str.__str__


XAmzTargetGetClientTokenOrStr: TypeAlias = Annotated[
    XAmzTargetGetClientToken | str, open_enum_validator(XAmzTargetGetClientToken)
]
