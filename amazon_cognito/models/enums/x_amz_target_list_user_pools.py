from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListUserPools(str, Enum):
    AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_LIST_USER_POOLS = "AWSCognitoIdentityProviderService.ListUserPools"

    __str__ = str.__str__


XAmzTargetListUserPoolsOrStr: TypeAlias = Annotated[
    XAmzTargetListUserPools | str, open_enum_validator(XAmzTargetListUserPools)
]
