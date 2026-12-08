from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGetGroup(str, Enum):
    AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_GET_GROUP = "AWSCognitoIdentityProviderService.GetGroup"

    __str__ = str.__str__


XAmzTargetGetGroupOrStr: TypeAlias = Annotated[XAmzTargetGetGroup | str, open_enum_validator(XAmzTargetGetGroup)]
