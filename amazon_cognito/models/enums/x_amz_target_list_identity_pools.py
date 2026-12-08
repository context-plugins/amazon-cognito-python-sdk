from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListIdentityPools(str, Enum):
    AWS_COGNITO_IDENTITY_SERVICE_LIST_IDENTITY_POOLS = "AWSCognitoIdentityService.ListIdentityPools"

    __str__ = str.__str__


XAmzTargetListIdentityPoolsOrStr: TypeAlias = Annotated[
    XAmzTargetListIdentityPools | str, open_enum_validator(XAmzTargetListIdentityPools)
]
