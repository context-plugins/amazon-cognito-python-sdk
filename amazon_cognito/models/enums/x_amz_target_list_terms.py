from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListTerms(str, Enum):
    AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_LIST_TERMS = "AWSCognitoIdentityProviderService.ListTerms"

    __str__ = str.__str__


XAmzTargetListTermsOrStr: TypeAlias = Annotated[XAmzTargetListTerms | str, open_enum_validator(XAmzTargetListTerms)]
