from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDescribeManagedLoginBranding(str, Enum):
    AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_DESCRIBE_MANAGED_LOGIN_BRANDING = "AWSCognitoIdentityProviderService.DescribeManagedLoginBranding"

    __str__ = str.__str__


XAmzTargetDescribeManagedLoginBrandingOrStr: TypeAlias = Annotated[
    XAmzTargetDescribeManagedLoginBranding | str, open_enum_validator(XAmzTargetDescribeManagedLoginBranding)
]
