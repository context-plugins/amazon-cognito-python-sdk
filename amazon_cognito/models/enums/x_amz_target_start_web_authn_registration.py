from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetStartWebAuthnRegistration(str, Enum):
    AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_START_WEB_AUTHN_REGISTRATION = "AWSCognitoIdentityProviderService.StartWebAuthnRegistration"

    __str__ = str.__str__


XAmzTargetStartWebAuthnRegistrationOrStr: TypeAlias = Annotated[
    XAmzTargetStartWebAuthnRegistration | str, open_enum_validator(XAmzTargetStartWebAuthnRegistration)
]
