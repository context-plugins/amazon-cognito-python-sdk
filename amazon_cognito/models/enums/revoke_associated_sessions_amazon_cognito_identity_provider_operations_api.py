from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class RevokeAssociatedSessionsAmazonCognitoIdentityProviderOperationsApi(str, Enum):
    """Specifies whether to also revoke the sessions that are linked to the targeted session. NONE, the default, revokes
    only the targeted session. LINKED also revokes the directly linked session or sessions, interpreted relative to the
    type of the targeted session: revoking a token session also revokes the parent SSO session it came through, and
    revoking an SSO session also revokes the token sessions that came through it. The set of linked sessions is
    eventually consistent, so associated sessions are typically revoked within a few seconds."""

    NONE = "NONE"
    LINKED = "LINKED"

    __str__ = str.__str__


RevokeAssociatedSessionsAmazonCognitoIdentityProviderOperationsApiOrStr: TypeAlias = Annotated[
    RevokeAssociatedSessionsAmazonCognitoIdentityProviderOperationsApi | str,
    open_enum_validator(RevokeAssociatedSessionsAmazonCognitoIdentityProviderOperationsApi),
]
