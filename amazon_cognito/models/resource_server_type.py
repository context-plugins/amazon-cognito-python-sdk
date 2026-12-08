from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .resource_server_scope_type import ResourceServerScopeType, ResourceServerScopeTypeDict


class ResourceServerType(SdkBaseModel):
    user_pool_id: Optional[str] = Field(default=UNSET, alias="UserPoolId")
    """The ID of the user pool that contains the resource server configuration."""

    identifier: Optional[str] = Field(default=UNSET, alias="Identifier")
    """A unique resource server identifier for the resource server. The identifier can be an API friendly name like
    solar-system-data. You can also set an API URL like https://solar-system-data-api.example.com as your identifier.
    Amazon Cognito represents scopes in the access token in the format $resource-server-identifier/$scope. Longer
    scope-identifier strings increase the size of your access tokens."""

    name: Optional[str] = Field(default=UNSET, alias="Name")
    """The name of the resource server."""

    scopes: Optional[list[ResourceServerScopeType]] = Field(default=UNSET, alias="Scopes")
    """A list of scopes that are defined for the resource server."""


class ResourceServerTypeDict(TypedDict):
    user_pool_id: NotRequired[str]
    identifier: NotRequired[str]
    name: NotRequired[str]
    scopes: NotRequired[list[ResourceServerScopeTypeDict]]
