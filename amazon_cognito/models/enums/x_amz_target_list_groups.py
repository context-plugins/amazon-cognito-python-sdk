from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListGroups(str, Enum):
    AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_LIST_GROUPS = "AWSCognitoIdentityProviderService.ListGroups"

    __str__ = str.__str__


XAmzTargetListGroupsOrStr: TypeAlias = Annotated[XAmzTargetListGroups | str, open_enum_validator(XAmzTargetListGroups)]
