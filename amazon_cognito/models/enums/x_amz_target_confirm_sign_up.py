from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetConfirmSignUp(str, Enum):
    AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_CONFIRM_SIGN_UP = "AWSCognitoIdentityProviderService.ConfirmSignUp"

    __str__ = str.__str__


XAmzTargetConfirmSignUpOrStr: TypeAlias = Annotated[
    XAmzTargetConfirmSignUp | str, open_enum_validator(XAmzTargetConfirmSignUp)
]
