from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGetUser(str, Enum):
    AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_GET_USER = "AWSCognitoIdentityProviderService.GetUser"

    __str__ = str.__str__


XAmzTargetGetUserOrStr: TypeAlias = Annotated[XAmzTargetGetUser | str, open_enum_validator(XAmzTargetGetUser)]
