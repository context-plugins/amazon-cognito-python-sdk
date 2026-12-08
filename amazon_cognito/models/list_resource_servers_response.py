from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .resource_server_type import ResourceServerType, ResourceServerTypeDict


class ListResourceServersResponse(SdkBaseModel):
    resource_servers: list[ResourceServerType] = Field(alias="ResourceServers")
    """An array of resource servers and the details of their configuration. For each, the response includes names,
    identifiers, and custom scopes."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The identifier that Amazon Cognito returned with the previous request to this operation. When you include a
    pagination token in your request, Amazon Cognito returns the next set of items in the list. By use of this token,
    you can paginate through the full list of items."""


class ListResourceServersResponseDict(TypedDict):
    resource_servers: list[ResourceServerTypeDict]
    next_token: NotRequired[str]
