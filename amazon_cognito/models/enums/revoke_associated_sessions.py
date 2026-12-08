from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class RevokeAssociatedSessions(str, Enum):
    """Specifies whether to also revoke the SSO session that is linked to the token session being revoked. NONE, the
    default, revokes only the token session that is associated with the refresh token. LINKED also revokes the parent
    SSO session that the token session came through; the other token sessions that came through that SSO session aren't
    revoked. LINKED has no effect when session tracking is disabled or when the token session has no parent SSO
    session."""

    NONE = "NONE"
    LINKED = "LINKED"

    __str__ = str.__str__


RevokeAssociatedSessionsOrStr: TypeAlias = Annotated[
    RevokeAssociatedSessions | str, open_enum_validator(RevokeAssociatedSessions)
]
