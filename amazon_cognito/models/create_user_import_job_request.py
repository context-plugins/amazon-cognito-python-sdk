from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.password_hashing_algorithm import PasswordHashingAlgorithmOrStr


class CreateUserImportJobRequest(SdkBaseModel):
    job_name: str = Field(alias="JobName")
    """A friendly name for the user import job."""

    user_pool_id: str = Field(alias="UserPoolId")
    """The ID of the user pool that you want to import users into."""

    cloud_watch_logs_role_arn: str = Field(alias="CloudWatchLogsRoleArn")
    """You must specify an IAM role that has permission to log import-job results to Amazon CloudWatch Logs. This
    parameter is the ARN of that role."""

    password_hashing_algorithm: Optional[PasswordHashingAlgorithmOrStr] = Field(
        default=UNSET, alias="PasswordHashingAlgorithm"
    )
    """The password hashing algorithm used to generate the hashes in the CSV file for this import job. Valid values:
    BCRYPT | SCRYPT | ARGON2ID | PBKDF2_SHA256"""


class CreateUserImportJobRequestDict(TypedDict):
    job_name: str
    user_pool_id: str
    cloud_watch_logs_role_arn: str
    password_hashing_algorithm: NotRequired[PasswordHashingAlgorithmOrStr]
