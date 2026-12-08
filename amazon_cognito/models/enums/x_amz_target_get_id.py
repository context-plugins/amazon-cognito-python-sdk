from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGetId(str, Enum):
    AWS_COGNITO_IDENTITY_SERVICE_GET_ID = "AWSCognitoIdentityService.GetId"

    __str__ = str.__str__


XAmzTargetGetIdOrStr: TypeAlias = Annotated[XAmzTargetGetId | str, open_enum_validator(XAmzTargetGetId)]
