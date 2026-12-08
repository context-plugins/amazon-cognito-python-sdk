from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.feature import FeatureOrStr


class RefreshTokenRotationType(SdkBaseModel):
    feature: FeatureOrStr = Field(alias="Feature")
    """The state of refresh token rotation for the current app client."""

    retry_grace_period_seconds: Optional[int] = Field(default=UNSET, alias="RetryGracePeriodSeconds")
    """When you request a token refresh with GetTokensFromRefreshToken, the original refresh token that you're rotating
    out can remain valid for a period of time of up to 60 seconds. This allows for client-side retries. When
    RetryGracePeriodSeconds is 0, the grace period is disabled and a successful request immediately invalidates the
    submitted refresh token."""


class RefreshTokenRotationTypeDict(TypedDict):
    feature: FeatureOrStr
    retry_grace_period_seconds: NotRequired[int]
