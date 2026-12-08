from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDescribeManagedLoginBrandingByClient(str, Enum):
    AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_DESCRIBE_MANAGED_LOGIN_BRANDING_BY_CLIENT = "AWSCognitoIdentityProviderService.DescribeManagedLoginBrandingByClient"

    __str__ = str.__str__


XAmzTargetDescribeManagedLoginBrandingByClientOrStr: TypeAlias = Annotated[
    XAmzTargetDescribeManagedLoginBrandingByClient | str,
    open_enum_validator(XAmzTargetDescribeManagedLoginBrandingByClient),
]
