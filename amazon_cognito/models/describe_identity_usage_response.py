from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .identity_usage import IdentityUsage, IdentityUsageDict


class DescribeIdentityUsageResponse(SdkBaseModel):
    identity_usage: Optional[IdentityUsage] = Field(default=UNSET, alias="IdentityUsage")


class DescribeIdentityUsageResponseDict(TypedDict):
    identity_usage: NotRequired[IdentityUsageDict]
