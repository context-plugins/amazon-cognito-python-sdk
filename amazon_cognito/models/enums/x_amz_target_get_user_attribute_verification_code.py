from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGetUserAttributeVerificationCode(str, Enum):
    AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_GET_USER_ATTRIBUTE_VERIFICATION_CODE = "AWSCognitoIdentityProviderService.GetUserAttributeVerificationCode"

    __str__ = str.__str__


XAmzTargetGetUserAttributeVerificationCodeOrStr: TypeAlias = Annotated[
    XAmzTargetGetUserAttributeVerificationCode | str, open_enum_validator(XAmzTargetGetUserAttributeVerificationCode)
]
