from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDeleteManagedLoginBranding(str, Enum):
    AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_DELETE_MANAGED_LOGIN_BRANDING = "AWSCognitoIdentityProviderService.DeleteManagedLoginBranding"

    __str__ = str.__str__


XAmzTargetDeleteManagedLoginBrandingOrStr: TypeAlias = Annotated[
    XAmzTargetDeleteManagedLoginBranding | str, open_enum_validator(XAmzTargetDeleteManagedLoginBranding)
]
