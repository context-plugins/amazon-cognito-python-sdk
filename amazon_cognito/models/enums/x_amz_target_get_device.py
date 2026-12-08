from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGetDevice(str, Enum):
    AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_GET_DEVICE = "AWSCognitoIdentityProviderService.GetDevice"

    __str__ = str.__str__


XAmzTargetGetDeviceOrStr: TypeAlias = Annotated[XAmzTargetGetDevice | str, open_enum_validator(XAmzTargetGetDevice)]
