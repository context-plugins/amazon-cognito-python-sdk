from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetCreateGroup(str, Enum):
    AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_CREATE_GROUP = "AWSCognitoIdentityProviderService.CreateGroup"

    __str__ = str.__str__


XAmzTargetCreateGroupOrStr: TypeAlias = Annotated[
    XAmzTargetCreateGroup | str, open_enum_validator(XAmzTargetCreateGroup)
]
