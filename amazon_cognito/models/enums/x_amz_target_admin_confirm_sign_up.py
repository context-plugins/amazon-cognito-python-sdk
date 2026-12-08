from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAdminConfirmSignUp(str, Enum):
    AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_ADMIN_CONFIRM_SIGN_UP = "AWSCognitoIdentityProviderService.AdminConfirmSignUp"

    __str__ = str.__str__


XAmzTargetAdminConfirmSignUpOrStr: TypeAlias = Annotated[
    XAmzTargetAdminConfirmSignUp | str, open_enum_validator(XAmzTargetAdminConfirmSignUp)
]
