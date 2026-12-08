from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListIdentities(str, Enum):
    AWS_COGNITO_IDENTITY_SERVICE_LIST_IDENTITIES = "AWSCognitoIdentityService.ListIdentities"

    __str__ = str.__str__


XAmzTargetListIdentitiesOrStr: TypeAlias = Annotated[
    XAmzTargetListIdentities | str, open_enum_validator(XAmzTargetListIdentities)
]
