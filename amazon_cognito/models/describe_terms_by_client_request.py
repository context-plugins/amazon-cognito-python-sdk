from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DescribeTermsByClientRequest(SdkBaseModel):
    client_id: str = Field(alias="ClientId")
    """The ID of the app client that the terms documents are associated with."""

    user_pool_id: str = Field(alias="UserPoolId")
    """The ID of the user pool that contains the terms documents that you want to describe."""

    terms_name: str = Field(alias="TermsName")
    """The name of the terms documents that you want to describe."""


class DescribeTermsByClientRequestDict(TypedDict):
    client_id: str
    user_pool_id: str
    terms_name: str
