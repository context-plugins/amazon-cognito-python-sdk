from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetUpdateManagedLoginBranding(str, Enum):
    AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_UPDATE_MANAGED_LOGIN_BRANDING = "AWSCognitoIdentityProviderService.UpdateManagedLoginBranding"

    __str__ = str.__str__


XAmzTargetUpdateManagedLoginBrandingOrStr: TypeAlias = Annotated[
    XAmzTargetUpdateManagedLoginBranding | str, open_enum_validator(XAmzTargetUpdateManagedLoginBranding)
]
