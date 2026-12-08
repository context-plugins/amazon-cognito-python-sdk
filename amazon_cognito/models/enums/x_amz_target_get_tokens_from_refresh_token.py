from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGetTokensFromRefreshToken(str, Enum):
    AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_GET_TOKENS_FROM_REFRESH_TOKEN = "AWSCognitoIdentityProviderService.GetTokensFromRefreshToken"

    __str__ = str.__str__


XAmzTargetGetTokensFromRefreshTokenOrStr: TypeAlias = Annotated[
    XAmzTargetGetTokensFromRefreshToken | str, open_enum_validator(XAmzTargetGetTokensFromRefreshToken)
]
