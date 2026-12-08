from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class InvalidConfigurationExceptionError(SdkBaseModel):
    message: str
    """Message returned by InvalidConfigurationException."""


class InvalidConfigurationExceptionErrorDict(TypedDict):
    message: str
