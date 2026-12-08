from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .resource_server_scope_type import ResourceServerScopeType, ResourceServerScopeTypeDict


class CreateResourceServerRequest(SdkBaseModel):
    user_pool_id: str = Field(alias="UserPoolId")
    """The ID of the user pool where you want to create a resource server."""

    identifier: str = Field(alias="Identifier")
    """A unique resource server identifier for the resource server. The identifier can be an API friendly name like
    solar-system-data. You can also set an API URL like https://solar-system-data-api.example.com as your identifier.
    Amazon Cognito represents scopes in the access token in the format $resource-server-identifier/$scope. Longer
    scope-identifier strings increase the size of your access tokens."""

    name: str = Field(alias="Name")
    """A friendly name for the resource server."""

    scopes: Optional[list[ResourceServerScopeType]] = Field(default=UNSET, alias="Scopes")
    """A list of custom scopes. Each scope is a key-value map with the keys ScopeName and ScopeDescription. The name of
    a custom scope is a combination of ScopeName and the resource server Name in this request, for example
    MyResourceServerName/MyScopeName."""


class CreateResourceServerRequestDict(TypedDict):
    user_pool_id: str
    identifier: str
    name: str
    scopes: NotRequired[list[ResourceServerScopeTypeDict]]
