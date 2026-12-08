from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class AlreadyStreamedException(SdkBaseModel):
    message: str
    """The message associated with the AlreadyStreamedException exception."""


class AlreadyStreamedExceptionDict(TypedDict):
    message: str
