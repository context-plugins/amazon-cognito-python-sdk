from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DescribeIdentityPoolInput(SdkBaseModel):
    identity_pool_id: str = Field(alias="IdentityPoolId")
    """An identity pool ID in the format REGION:GUID."""


class DescribeIdentityPoolInputDict(TypedDict):
    identity_pool_id: str
