from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetCompleteWebAuthnRegistration(str, Enum):
    AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_COMPLETE_WEB_AUTHN_REGISTRATION = "AWSCognitoIdentityProviderService.CompleteWebAuthnRegistration"

    __str__ = str.__str__


XAmzTargetCompleteWebAuthnRegistrationOrStr: TypeAlias = Annotated[
    XAmzTargetCompleteWebAuthnRegistration | str, open_enum_validator(XAmzTargetCompleteWebAuthnRegistration)
]
