from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .resource_server_scope_type import ResourceServerScopeType, ResourceServerScopeTypeDict


class UpdateResourceServerRequest(SdkBaseModel):
    user_pool_id: str = Field(alias="UserPoolId")
    """The ID of the user pool that contains the resource server that you want to update."""

    identifier: str = Field(alias="Identifier")
    """A unique resource server identifier for the resource server. The identifier can be an API friendly name like
    solar-system-data. You can also set an API URL like https://solar-system-data-api.example.com as your identifier.
    Amazon Cognito represents scopes in the access token in the format $resource-server-identifier/$scope. Longer
    scope-identifier strings increase the size of your access tokens."""

    name: str = Field(alias="Name")
    """The updated name of the resource server."""

    scopes: Optional[list[ResourceServerScopeType]] = Field(default=UNSET, alias="Scopes")
    """An array of updated custom scope names and descriptions that you want to associate with your resource server."""


class UpdateResourceServerRequestDict(TypedDict):
    user_pool_id: str
    identifier: str
    name: str
    scopes: NotRequired[list[ResourceServerScopeTypeDict]]
