from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .limit_type import LimitType, LimitTypeDict


class UpdateProvisionedLimitResponse(SdkBaseModel):
    limit: LimitType = Field(alias="Limit")


class UpdateProvisionedLimitResponseDict(TypedDict):
    limit: LimitTypeDict
