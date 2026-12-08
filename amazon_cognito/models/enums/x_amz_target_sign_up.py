from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetSignUp(str, Enum):
    AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_SIGN_UP = "AWSCognitoIdentityProviderService.SignUp"

    __str__ = str.__str__


XAmzTargetSignUpOrStr: TypeAlias = Annotated[XAmzTargetSignUp | str, open_enum_validator(XAmzTargetSignUp)]
