from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class InvalidConfigurationException(SdkBaseModel):
    message: str
    """Message returned by InvalidConfigurationException."""


class InvalidConfigurationExceptionDict(TypedDict):
    message: str
