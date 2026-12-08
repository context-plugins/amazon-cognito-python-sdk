from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.bulk_publish_status import BulkPublishStatusOrStr


class GetBulkPublishDetailsResponse(SdkBaseModel):
    identity_pool_id: Optional[str] = Field(default=UNSET, alias="IdentityPoolId")
    """A name-spaced GUID (for example, us-east-1:23EC4050-6AEA-7089-A2DD-08002EXAMPLE) created by Amazon Cognito. GUID
    generation is unique within a region."""

    bulk_publish_start_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="BulkPublishStartTime")
    """The date/time at which the last bulk publish was initiated."""

    bulk_publish_complete_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="BulkPublishCompleteTime")
    """If BulkPublishStatus is SUCCEEDED, the time the last bulk publish operation completed."""

    bulk_publish_status: Optional[BulkPublishStatusOrStr] = Field(default=UNSET, alias="BulkPublishStatus")
    """Status of the last bulk publish operation, valid values are: NOT_STARTED - No bulk publish has been requested for
    this identity pool IN_PROGRESS - Data is being published to the configured stream SUCCEEDED - All data for the
    identity pool has been published to the configured stream FAILED - Some portion of the data has failed to publish,
    check FailureMessage for the cause."""

    failure_message: Optional[str] = Field(default=UNSET, alias="FailureMessage")
    """If BulkPublishStatus is FAILED this field will contain the error message that caused the bulk publish to fail."""


class GetBulkPublishDetailsResponseDict(TypedDict):
    identity_pool_id: NotRequired[str]
    bulk_publish_start_time: NotRequired[RFC3339DateTime]
    bulk_publish_complete_time: NotRequired[RFC3339DateTime]
    bulk_publish_status: NotRequired[BulkPublishStatusOrStr]
    failure_message: NotRequired[str]
