from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGetUiCustomization(str, Enum):
    AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_GET_UI_CUSTOMIZATION = "AWSCognitoIdentityProviderService.GetUICustomization"

    __str__ = str.__str__


XAmzTargetGetUiCustomizationOrStr: TypeAlias = Annotated[
    XAmzTargetGetUiCustomization | str, open_enum_validator(XAmzTargetGetUiCustomization)
]
