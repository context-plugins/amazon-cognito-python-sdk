from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .user_pool_client_description import UserPoolClientDescription, UserPoolClientDescriptionDict


class ListUserPoolClientsResponse(SdkBaseModel):
    user_pool_clients: Optional[list[UserPoolClientDescription]] = Field(default=UNSET, alias="UserPoolClients")
    """An array of app clients and their details. Includes app client ID and name."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The identifier that Amazon Cognito returned with the previous request to this operation. When you include a
    pagination token in your request, Amazon Cognito returns the next set of items in the list. By use of this token,
    you can paginate through the full list of items."""


class ListUserPoolClientsResponseDict(TypedDict):
    user_pool_clients: NotRequired[list[UserPoolClientDescriptionDict]]
    next_token: NotRequired[str]
