from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetVerifySoftwareToken(str, Enum):
    AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_VERIFY_SOFTWARE_TOKEN = "AWSCognitoIdentityProviderService.VerifySoftwareToken"

    __str__ = str.__str__


XAmzTargetVerifySoftwareTokenOrStr: TypeAlias = Annotated[
    XAmzTargetVerifySoftwareToken | str, open_enum_validator(XAmzTargetVerifySoftwareToken)
]
