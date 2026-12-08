from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class FeatureUnavailableInTierExceptionError(SdkBaseModel):
    message: Optional[str] = UNSET


class FeatureUnavailableInTierExceptionErrorDict(TypedDict):
    message: NotRequired[str]
