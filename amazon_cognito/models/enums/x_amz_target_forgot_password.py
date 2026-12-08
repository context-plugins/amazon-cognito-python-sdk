from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetForgotPassword(str, Enum):
    AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_FORGOT_PASSWORD = "AWSCognitoIdentityProviderService.ForgotPassword"

    __str__ = str.__str__


XAmzTargetForgotPasswordOrStr: TypeAlias = Annotated[
    XAmzTargetForgotPassword | str, open_enum_validator(XAmzTargetForgotPassword)
]
