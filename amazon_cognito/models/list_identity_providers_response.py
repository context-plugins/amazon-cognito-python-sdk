from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .provider_description import ProviderDescription, ProviderDescriptionDict


class ListIdentityProvidersResponse(SdkBaseModel):
    providers: list[ProviderDescription] = Field(alias="Providers")
    """An array of the IdPs in your user pool. For each, the response includes identifiers, the IdP name and type, and
    trust-relationship details like the issuer URL."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The identifier that Amazon Cognito returned with the previous request to this operation. When you include a
    pagination token in your request, Amazon Cognito returns the next set of items in the list. By use of this token,
    you can paginate through the full list of items."""


class ListIdentityProvidersResponseDict(TypedDict):
    providers: list[ProviderDescriptionDict]
    next_token: NotRequired[str]
