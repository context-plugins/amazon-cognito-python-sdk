from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAmazonCognitoIdentityProviderManagedLoginBrandingApi(str, Enum):
    AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_CREATE_MANAGED_LOGIN_BRANDING = "AWSCognitoIdentityProviderService.CreateManagedLoginBranding"

    __str__ = str.__str__


XAmzTargetAmazonCognitoIdentityProviderManagedLoginBrandingApiOrStr: TypeAlias = Annotated[
    XAmzTargetAmazonCognitoIdentityProviderManagedLoginBrandingApi | str,
    open_enum_validator(XAmzTargetAmazonCognitoIdentityProviderManagedLoginBrandingApi),
]
