from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetMergeDeveloperIdentities(str, Enum):
    AWS_COGNITO_IDENTITY_SERVICE_MERGE_DEVELOPER_IDENTITIES = "AWSCognitoIdentityService.MergeDeveloperIdentities"

    __str__ = str.__str__


XAmzTargetMergeDeveloperIdentitiesOrStr: TypeAlias = Annotated[
    XAmzTargetMergeDeveloperIdentities | str, open_enum_validator(XAmzTargetMergeDeveloperIdentities)
]
