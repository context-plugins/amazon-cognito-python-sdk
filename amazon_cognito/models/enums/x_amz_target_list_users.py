from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListUsers(str, Enum):
    AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_LIST_USERS = "AWSCognitoIdentityProviderService.ListUsers"

    __str__ = str.__str__


XAmzTargetListUsersOrStr: TypeAlias = Annotated[XAmzTargetListUsers | str, open_enum_validator(XAmzTargetListUsers)]
