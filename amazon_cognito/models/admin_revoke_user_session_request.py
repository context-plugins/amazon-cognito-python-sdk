from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.revoke_associated_sessions_amazon_cognito_identity_provider_operations_api import (
    RevokeAssociatedSessionsAmazonCognitoIdentityProviderOperationsApiOrStr,
)


class AdminRevokeUserSessionRequest(SdkBaseModel):
    user_pool_id: str = Field(alias="UserPoolId")
    """The ID of the user pool that contains the session."""

    username: str = Field(alias="Username")
    """The username of the user who owns the session. The username must match the user associated with the SessionId, to
    confirm they are the intended target user."""

    session_id: str = Field(alias="SessionId")
    """The ID of the session to revoke. This is a 28-character string of lowercase letters and digits, prefixed with tkn
    for a token session or sso for an SSO session."""

    revoke_associated_sessions: Optional[
        RevokeAssociatedSessionsAmazonCognitoIdentityProviderOperationsApiOrStr
    ] = Field(default=UNSET, alias="RevokeAssociatedSessions")
    """Specifies whether to also revoke the sessions that are linked to the targeted session. NONE, the default, revokes
    only the targeted session. LINKED also revokes the directly linked session or sessions, interpreted relative to the
    type of the targeted session: revoking a token session also revokes the parent SSO session it came through, and
    revoking an SSO session also revokes the token sessions that came through it. The set of linked sessions is
    eventually consistent, so associated sessions are typically revoked within a few seconds."""


class AdminRevokeUserSessionRequestDict(TypedDict):
    user_pool_id: str
    username: str
    session_id: str
    revoke_associated_sessions: NotRequired[RevokeAssociatedSessionsAmazonCognitoIdentityProviderOperationsApiOrStr]
