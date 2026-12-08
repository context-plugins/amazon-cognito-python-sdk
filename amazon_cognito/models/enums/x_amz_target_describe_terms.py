from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDescribeTerms(str, Enum):
    AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_DESCRIBE_TERMS = "AWSCognitoIdentityProviderService.DescribeTerms"

    __str__ = str.__str__


XAmzTargetDescribeTermsOrStr: TypeAlias = Annotated[
    XAmzTargetDescribeTerms | str, open_enum_validator(XAmzTargetDescribeTerms)
]
