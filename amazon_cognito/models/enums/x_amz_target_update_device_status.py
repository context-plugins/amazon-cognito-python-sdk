from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetUpdateDeviceStatus(str, Enum):
    AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_UPDATE_DEVICE_STATUS = "AWSCognitoIdentityProviderService.UpdateDeviceStatus"

    __str__ = str.__str__


XAmzTargetUpdateDeviceStatusOrStr: TypeAlias = Annotated[
    XAmzTargetUpdateDeviceStatus | str, open_enum_validator(XAmzTargetUpdateDeviceStatus)
]
