from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetConfirmForgotPassword(str, Enum):
    AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_CONFIRM_FORGOT_PASSWORD = "AWSCognitoIdentityProviderService.ConfirmForgotPassword"

    __str__ = str.__str__


XAmzTargetConfirmForgotPasswordOrStr: TypeAlias = Annotated[
    XAmzTargetConfirmForgotPassword | str, open_enum_validator(XAmzTargetConfirmForgotPassword)
]
