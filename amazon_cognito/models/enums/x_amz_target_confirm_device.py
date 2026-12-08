from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetConfirmDevice(str, Enum):
    AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_CONFIRM_DEVICE = "AWSCognitoIdentityProviderService.ConfirmDevice"

    __str__ = str.__str__


XAmzTargetConfirmDeviceOrStr: TypeAlias = Annotated[
    XAmzTargetConfirmDevice | str, open_enum_validator(XAmzTargetConfirmDevice)
]
