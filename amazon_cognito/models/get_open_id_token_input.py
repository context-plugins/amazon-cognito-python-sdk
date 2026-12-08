from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class GetOpenIdTokenInput(SdkBaseModel):
    identity_id: str = Field(alias="IdentityId")
    """A unique identifier in the format REGION:GUID."""

    logins: Optional[dict[str, str]] = Field(default=UNSET, alias="Logins")
    """A set of optional name-value pairs that map provider names to provider tokens. When using graph.facebook.com and
    www.amazon.com, supply the access_token returned from the provider's authflow. For accounts.google.com, an Amazon
    Cognito user pool provider, or any other OpenID Connect provider, always include the id_token."""


class GetOpenIdTokenInputDict(TypedDict):
    identity_id: str
    logins: NotRequired[dict[str, str]]
