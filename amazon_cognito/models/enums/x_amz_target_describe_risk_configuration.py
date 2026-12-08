from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDescribeRiskConfiguration(str, Enum):
    AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_DESCRIBE_RISK_CONFIGURATION = "AWSCognitoIdentityProviderService.DescribeRiskConfiguration"

    __str__ = str.__str__


XAmzTargetDescribeRiskConfigurationOrStr: TypeAlias = Annotated[
    XAmzTargetDescribeRiskConfiguration | str, open_enum_validator(XAmzTargetDescribeRiskConfiguration)
]
