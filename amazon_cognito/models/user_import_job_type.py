from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.password_hashing_algorithm import PasswordHashingAlgorithmOrStr
from .enums.status import StatusOrStr


class UserImportJobType(SdkBaseModel):
    job_name: Optional[str] = Field(default=UNSET, alias="JobName")
    """The friendly name of the user import job."""

    job_id: Optional[str] = Field(default=UNSET, alias="JobId")
    """The ID of the user import job."""

    user_pool_id: Optional[str] = Field(default=UNSET, alias="UserPoolId")
    """The ID of the user pool that the users are being imported into."""

    pre_signed_url: Optional[str] = Field(default=UNSET, alias="PreSignedUrl")
    """The pre-signed URL target for uploading the CSV file."""

    creation_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="CreationDate")
    """The date and time when the item was created. Amazon Cognito returns this timestamp in UNIX epoch time format.
    Your SDK might render the output in a human-readable format like ISO 8601 or a Java Date object."""

    start_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="StartDate")
    """The date when the user import job was started."""

    completion_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="CompletionDate")
    """The date when the user import job was completed."""

    status: Optional[StatusOrStr] = Field(default=UNSET, alias="Status")
    """The status of the user import job. One of the following: Created - The job was created but not started. Pending -
    A transition state. You have started the job, but it has not begun importing users yet. InProgress - The job has
    started, and users are being imported. Stopping - You have stopped the job, but the job has not stopped importing
    users yet. Stopped - You have stopped the job, and the job has stopped importing users. Succeeded - The job has
    completed successfully. Failed - The job has stopped due to an error. Expired - You created a job, but did not start
    the job within 24-48 hours. Al"""

    cloud_watch_logs_role_arn: Optional[str] = Field(default=UNSET, alias="CloudWatchLogsRoleArn")
    """The role Amazon Resource Name (ARN) for the Amazon CloudWatch Logging role for the user import job. For more
    information, see "Creating the CloudWatch Logs IAM Role" in the Amazon Cognito Developer Guide."""

    imported_users: Optional[int] = Field(default=UNSET, alias="ImportedUsers")
    """The number of users that were successfully imported."""

    skipped_users: Optional[int] = Field(default=UNSET, alias="SkippedUsers")
    """The number of users that were skipped."""

    failed_users: Optional[int] = Field(default=UNSET, alias="FailedUsers")
    """The number of users that couldn't be imported."""

    completion_message: Optional[str] = Field(default=UNSET, alias="CompletionMessage")
    """The message returned when the user import job is completed."""

    password_hashing_algorithm: Optional[PasswordHashingAlgorithmOrStr] = Field(
        default=UNSET, alias="PasswordHashingAlgorithm"
    )
    """The password hashing algorithm used to generate the hashes in the CSV file for this import job. Valid values:
    BCRYPT | SCRYPT | ARGON2ID | PBKDF2_SHA256"""


class UserImportJobTypeDict(TypedDict):
    job_name: NotRequired[str]
    job_id: NotRequired[str]
    user_pool_id: NotRequired[str]
    pre_signed_url: NotRequired[str]
    creation_date: NotRequired[RFC3339DateTime]
    start_date: NotRequired[RFC3339DateTime]
    completion_date: NotRequired[RFC3339DateTime]
    status: NotRequired[StatusOrStr]
    cloud_watch_logs_role_arn: NotRequired[str]
    imported_users: NotRequired[int]
    skipped_users: NotRequired[int]
    failed_users: NotRequired[int]
    completion_message: NotRequired[str]
    password_hashing_algorithm: NotRequired[PasswordHashingAlgorithmOrStr]
