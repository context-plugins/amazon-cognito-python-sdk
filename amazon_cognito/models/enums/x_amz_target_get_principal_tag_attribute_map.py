from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGetPrincipalTagAttributeMap(str, Enum):
    AWS_COGNITO_IDENTITY_SERVICE_GET_PRINCIPAL_TAG_ATTRIBUTE_MAP = "AWSCognitoIdentityService.GetPrincipalTagAttributeMap"

    __str__ = str.__str__


XAmzTargetGetPrincipalTagAttributeMapOrStr: TypeAlias = Annotated[
    XAmzTargetGetPrincipalTagAttributeMap | str, open_enum_validator(XAmzTargetGetPrincipalTagAttributeMap)
]
