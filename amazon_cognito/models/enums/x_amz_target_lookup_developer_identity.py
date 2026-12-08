from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetLookupDeveloperIdentity(str, Enum):
    AWS_COGNITO_IDENTITY_SERVICE_LOOKUP_DEVELOPER_IDENTITY = "AWSCognitoIdentityService.LookupDeveloperIdentity"

    __str__ = str.__str__


XAmzTargetLookupDeveloperIdentityOrStr: TypeAlias = Annotated[
    XAmzTargetLookupDeveloperIdentity | str, open_enum_validator(XAmzTargetLookupDeveloperIdentity)
]
