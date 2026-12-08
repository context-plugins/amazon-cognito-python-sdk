from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetUpdateTerms(str, Enum):
    AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_UPDATE_TERMS = "AWSCognitoIdentityProviderService.UpdateTerms"

    __str__ = str.__str__


XAmzTargetUpdateTermsOrStr: TypeAlias = Annotated[
    XAmzTargetUpdateTerms | str, open_enum_validator(XAmzTargetUpdateTerms)
]
