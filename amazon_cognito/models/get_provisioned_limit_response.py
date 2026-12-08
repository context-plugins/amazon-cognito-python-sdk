from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .limit_type import LimitType, LimitTypeDict


class GetProvisionedLimitResponse(SdkBaseModel):
    limit: LimitType = Field(alias="Limit")


class GetProvisionedLimitResponseDict(TypedDict):
    limit: LimitTypeDict
