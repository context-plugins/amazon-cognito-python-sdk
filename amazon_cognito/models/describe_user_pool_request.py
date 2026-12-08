from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DescribeUserPoolRequest(SdkBaseModel):
    user_pool_id: str = Field(alias="UserPoolId")
    """The ID of the user pool you want to describe."""


class DescribeUserPoolRequestDict(TypedDict):
    user_pool_id: str
