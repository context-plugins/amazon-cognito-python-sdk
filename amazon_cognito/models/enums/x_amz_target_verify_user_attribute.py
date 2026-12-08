from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetVerifyUserAttribute(str, Enum):
    AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_VERIFY_USER_ATTRIBUTE = "AWSCognitoIdentityProviderService.VerifyUserAttribute"

    __str__ = str.__str__


XAmzTargetVerifyUserAttributeOrStr: TypeAlias = Annotated[
    XAmzTargetVerifyUserAttribute | str, open_enum_validator(XAmzTargetVerifyUserAttribute)
]
