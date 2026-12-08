from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetForgetDevice(str, Enum):
    AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_FORGET_DEVICE = "AWSCognitoIdentityProviderService.ForgetDevice"

    __str__ = str.__str__


XAmzTargetForgetDeviceOrStr: TypeAlias = Annotated[
    XAmzTargetForgetDevice | str, open_enum_validator(XAmzTargetForgetDevice)
]
