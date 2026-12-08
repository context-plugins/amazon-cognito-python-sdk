from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .terms_description_type import TermsDescriptionType, TermsDescriptionTypeDict


class ListTermsResponse(SdkBaseModel):
    terms: list[TermsDescriptionType] = Field(alias="Terms")
    """A summary of the requested terms documents. Includes unique identifiers for later changes to the terms
    documents."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """This API operation returns a limited number of results. The pagination token is an identifier that you can
    present in an additional API request with the same parameters. When you include the pagination token, Amazon Cognito
    returns the next set of items after the current list. Subsequent requests return a new pagination token. By use of
    this token, you can paginate through the full list of items."""


class ListTermsResponseDict(TypedDict):
    terms: list[TermsDescriptionTypeDict]
    next_token: NotRequired[str]
