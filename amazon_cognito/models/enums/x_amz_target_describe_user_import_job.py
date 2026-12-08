from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDescribeUserImportJob(str, Enum):
    AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_DESCRIBE_USER_IMPORT_JOB = "AWSCognitoIdentityProviderService.DescribeUserImportJob"

    __str__ = str.__str__


XAmzTargetDescribeUserImportJobOrStr: TypeAlias = Annotated[
    XAmzTargetDescribeUserImportJob | str, open_enum_validator(XAmzTargetDescribeUserImportJob)
]
