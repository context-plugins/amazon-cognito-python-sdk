from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDeleteResourceServer(str, Enum):
    AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_DELETE_RESOURCE_SERVER = "AWSCognitoIdentityProviderService.DeleteResourceServer"

    __str__ = str.__str__


XAmzTargetDeleteResourceServerOrStr: TypeAlias = Annotated[
    XAmzTargetDeleteResourceServer | str, open_enum_validator(XAmzTargetDeleteResourceServer)
]
