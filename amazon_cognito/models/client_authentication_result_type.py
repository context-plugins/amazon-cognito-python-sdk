from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ClientAuthenticationResultType(SdkBaseModel):
    access_token: Optional[str] = Field(default=UNSET, alias="AccessToken")
    """The access token for the requested app client. Present this token to a resource server to authorize a request,
    using the scopes granted in the token."""

    expires_in: Optional[int] = Field(default=UNSET, alias="ExpiresIn")
    """The number of seconds until the access token expires."""

    token_type: Optional[str] = Field(default=UNSET, alias="TokenType")
    """The type of the token. For example, Bearer."""


class ClientAuthenticationResultTypeDict(TypedDict):
    access_token: NotRequired[str]
    expires_in: NotRequired[int]
    token_type: NotRequired[str]
