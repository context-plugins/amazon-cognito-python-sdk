from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .identity_pool_usage import IdentityPoolUsage, IdentityPoolUsageDict


class DescribeIdentityPoolUsageResponse(SdkBaseModel):
    identity_pool_usage: Optional[IdentityPoolUsage] = Field(default=UNSET, alias="IdentityPoolUsage")


class DescribeIdentityPoolUsageResponseDict(TypedDict):
    identity_pool_usage: NotRequired[IdentityPoolUsageDict]
