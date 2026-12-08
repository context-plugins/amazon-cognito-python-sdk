from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetResendConfirmationCode(str, Enum):
    AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_RESEND_CONFIRMATION_CODE = "AWSCognitoIdentityProviderService.ResendConfirmationCode"

    __str__ = str.__str__


XAmzTargetResendConfirmationCodeOrStr: TypeAlias = Annotated[
    XAmzTargetResendConfirmationCode | str, open_enum_validator(XAmzTargetResendConfirmationCode)
]
