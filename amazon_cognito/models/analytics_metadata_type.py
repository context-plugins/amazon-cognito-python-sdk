from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AnalyticsMetadataType(SdkBaseModel):
    analytics_endpoint_id: Optional[str] = Field(default=UNSET, alias="AnalyticsEndpointId")
    """The endpoint ID. Information that you want to pass to Amazon Pinpoint about where to send notifications."""


class AnalyticsMetadataTypeDict(TypedDict):
    analytics_endpoint_id: NotRequired[str]
