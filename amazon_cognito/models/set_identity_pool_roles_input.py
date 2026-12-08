from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .role_mapping import RoleMapping, RoleMappingDict


class SetIdentityPoolRolesInput(SdkBaseModel):
    identity_pool_id: str = Field(alias="IdentityPoolId")
    """An identity pool ID in the format REGION:GUID."""

    roles: dict[str, str] = Field(alias="Roles")
    """The map of roles associated with this pool. For a given role, the key will be either "authenticated" or
    "unauthenticated" and the value will be the Role ARN."""

    role_mappings: Optional[dict[str, RoleMapping]] = Field(default=UNSET, alias="RoleMappings")
    """How users for a specific identity provider are to mapped to roles. This is a string to RoleMapping object map.
    The string identifies the identity provider, for example, graph.facebook.com or
    cognito-idp.us-east-1.amazonaws.com/us-east-1_abcdefghi:app_client_id. Up to 25 rules can be specified per identity
    provider."""


class SetIdentityPoolRolesInputDict(TypedDict):
    identity_pool_id: str
    roles: dict[str, str]
    role_mappings: NotRequired[dict[str, RoleMappingDict]]
