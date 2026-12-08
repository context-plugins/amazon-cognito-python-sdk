from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetUpdateResourceServer(str, Enum):
    AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_UPDATE_RESOURCE_SERVER = "AWSCognitoIdentityProviderService.UpdateResourceServer"

    __str__ = str.__str__


XAmzTargetUpdateResourceServerOrStr: TypeAlias = Annotated[
    XAmzTargetUpdateResourceServer | str, open_enum_validator(XAmzTargetUpdateResourceServer)
]
