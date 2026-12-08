from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .failover_type import FailoverType, FailoverTypeDict


class RoutingType(SdkBaseModel):
    failover: Optional[FailoverType] = Field(default=UNSET, alias="Failover")


class RoutingTypeDict(TypedDict):
    failover: NotRequired[FailoverTypeDict]
