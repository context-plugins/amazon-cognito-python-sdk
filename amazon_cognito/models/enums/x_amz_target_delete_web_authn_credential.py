from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDeleteWebAuthnCredential(str, Enum):
    AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_DELETE_WEB_AUTHN_CREDENTIAL = "AWSCognitoIdentityProviderService.DeleteWebAuthnCredential"

    __str__ = str.__str__


XAmzTargetDeleteWebAuthnCredentialOrStr: TypeAlias = Annotated[
    XAmzTargetDeleteWebAuthnCredential | str, open_enum_validator(XAmzTargetDeleteWebAuthnCredential)
]
