from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class FeatureUnavailableInTierException(SdkBaseModel):
    message: Optional[str] = UNSET


class FeatureUnavailableInTierExceptionDict(TypedDict):
    message: NotRequired[str]
