from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .role_mapping import RoleMapping, RoleMappingDict


class GetIdentityPoolRolesResponse(SdkBaseModel):
    identity_pool_id: Optional[str] = Field(default=UNSET, alias="IdentityPoolId")
    """An identity pool ID in the format REGION:GUID."""

    roles: Optional[dict[str, str]] = Field(default=UNSET, alias="Roles")
    """The map of roles associated with this pool. Currently only authenticated and unauthenticated roles are
    supported."""

    role_mappings: Optional[dict[str, RoleMapping]] = Field(default=UNSET, alias="RoleMappings")
    """How users for a specific identity provider are to mapped to roles. This is a String-to-RoleMapping object map.
    The string identifies the identity provider, for example, graph.facebook.com or
    cognito-idp.us-east-1.amazonaws.com/us-east-1_abcdefghi:app_client_id."""


class GetIdentityPoolRolesResponseDict(TypedDict):
    identity_pool_id: NotRequired[str]
    roles: NotRequired[dict[str, str]]
    role_mappings: NotRequired[dict[str, RoleMappingDict]]
