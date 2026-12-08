from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DescribeUserPoolClientRequest(SdkBaseModel):
    user_pool_id: str = Field(alias="UserPoolId")
    """The ID of the user pool that contains the app client you want to describe."""

    client_id: str = Field(alias="ClientId")
    """The ID of the app client that you want to describe."""


class DescribeUserPoolClientRequestDict(TypedDict):
    user_pool_id: str
    client_id: str
