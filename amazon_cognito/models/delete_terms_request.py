from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DeleteTermsRequest(SdkBaseModel):
    terms_id: str = Field(alias="TermsId")
    """The ID of the terms documents that you want to delete."""

    user_pool_id: str = Field(alias="UserPoolId")
    """The ID of the user pool that contains the terms documents that you want to delete."""


class DeleteTermsRequestDict(TypedDict):
    terms_id: str
    user_pool_id: str
