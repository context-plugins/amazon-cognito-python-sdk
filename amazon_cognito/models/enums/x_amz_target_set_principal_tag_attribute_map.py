from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetSetPrincipalTagAttributeMap(str, Enum):
    AWS_COGNITO_IDENTITY_SERVICE_SET_PRINCIPAL_TAG_ATTRIBUTE_MAP = "AWSCognitoIdentityService.SetPrincipalTagAttributeMap"

    __str__ = str.__str__


XAmzTargetSetPrincipalTagAttributeMapOrStr: TypeAlias = Annotated[
    XAmzTargetSetPrincipalTagAttributeMap | str, open_enum_validator(XAmzTargetSetPrincipalTagAttributeMap)
]
