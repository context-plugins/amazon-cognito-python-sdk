from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .cognito_streams import CognitoStreams, CognitoStreamsDict
from .push_sync import PushSync, PushSyncDict


class IdentitypoolsConfigurationRequest(SdkBaseModel):
    push_sync: Optional[PushSync] = Field(default=UNSET, alias="PushSync")
    cognito_streams: Optional[CognitoStreams] = Field(default=UNSET, alias="CognitoStreams")


class IdentitypoolsConfigurationRequestDict(TypedDict):
    push_sync: NotRequired[PushSyncDict]
    cognito_streams: NotRequired[CognitoStreamsDict]
