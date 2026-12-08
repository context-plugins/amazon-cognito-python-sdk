from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.revoke_associated_sessions import RevokeAssociatedSessionsOrStr


class RevokeTokenRequest(SdkBaseModel):
    token: str = Field(alias="Token")
    """The refresh token that you want to revoke."""

    client_id: str = Field(alias="ClientId")
    """The ID of the app client where the token that you want to revoke was issued."""

    client_secret: Optional[str] = Field(default=UNSET, alias="ClientSecret")
    """The client secret of the requested app client, if the client has a secret."""

    revoke_associated_sessions: Optional[RevokeAssociatedSessionsOrStr] = Field(
        default=UNSET, alias="RevokeAssociatedSessions"
    )
    """Specifies whether to also revoke the SSO session that is linked to the token session being revoked. NONE, the
    default, revokes only the token session that is associated with the refresh token. LINKED also revokes the parent
    SSO session that the token session came through; the other token sessions that came through that SSO session aren't
    revoked. LINKED has no effect when session tracking is disabled or when the token session has no parent SSO
    session."""


class RevokeTokenRequestDict(TypedDict):
    token: str
    client_id: str
    client_secret: NotRequired[str]
    revoke_associated_sessions: NotRequired[RevokeAssociatedSessionsOrStr]
