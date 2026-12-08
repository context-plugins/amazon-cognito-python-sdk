from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListWebAuthnCredentials(str, Enum):
    AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_LIST_WEB_AUTHN_CREDENTIALS = "AWSCognitoIdentityProviderService.ListWebAuthnCredentials"

    __str__ = str.__str__


XAmzTargetListWebAuthnCredentialsOrStr: TypeAlias = Annotated[
    XAmzTargetListWebAuthnCredentials | str, open_enum_validator(XAmzTargetListWebAuthnCredentials)
]
