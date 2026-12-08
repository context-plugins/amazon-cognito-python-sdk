from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetSetUiCustomization(str, Enum):
    AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_SET_UI_CUSTOMIZATION = "AWSCognitoIdentityProviderService.SetUICustomization"

    __str__ = str.__str__


XAmzTargetSetUiCustomizationOrStr: TypeAlias = Annotated[
    XAmzTargetSetUiCustomization | str, open_enum_validator(XAmzTargetSetUiCustomization)
]
