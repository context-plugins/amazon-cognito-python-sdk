from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.streaming_status import StreamingStatusOrStr


class CognitoStreams(SdkBaseModel):
    stream_name: Optional[str] = Field(default=UNSET, alias="StreamName")
    """The name of the Cognito stream to receive updates. This stream must be in the developers account and in the same
    region as the identity pool."""

    role_arn: Optional[str] = Field(default=UNSET, alias="RoleArn")
    """The ARN of the role Amazon Cognito can assume in order to publish to the stream. This role must grant access to
    Amazon Cognito (cognito-sync) to invoke PutRecord on your Cognito stream."""

    streaming_status: Optional[StreamingStatusOrStr] = Field(default=UNSET, alias="StreamingStatus")
    """Status of the Cognito streams. Valid values are: ENABLED - Streaming of updates to identity pool is enabled.
    DISABLED - Streaming of updates to identity pool is disabled. Bulk publish will also fail if StreamingStatus is
    DISABLED."""


class CognitoStreamsDict(TypedDict):
    stream_name: NotRequired[str]
    role_arn: NotRequired[str]
    streaming_status: NotRequired[StreamingStatusOrStr]
