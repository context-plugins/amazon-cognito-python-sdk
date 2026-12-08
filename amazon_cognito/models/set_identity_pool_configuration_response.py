from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .cognito_streams import CognitoStreams, CognitoStreamsDict
from .push_sync import PushSync, PushSyncDict


class SetIdentityPoolConfigurationResponse(SdkBaseModel):
    identity_pool_id: Optional[str] = Field(default=UNSET, alias="IdentityPoolId")
    """A name-spaced GUID (for example, us-east-1:23EC4050-6AEA-7089-A2DD-08002EXAMPLE) created by Amazon Cognito."""

    push_sync: Optional[PushSync] = Field(default=UNSET, alias="PushSync")
    cognito_streams: Optional[CognitoStreams] = Field(default=UNSET, alias="CognitoStreams")


class SetIdentityPoolConfigurationResponseDict(TypedDict):
    identity_pool_id: NotRequired[str]
    push_sync: NotRequired[PushSyncDict]
    cognito_streams: NotRequired[CognitoStreamsDict]
