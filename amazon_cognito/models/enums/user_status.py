from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class UserStatus(str, Enum):
    """The user status. This can be one of the following: UNCONFIRMED: User has been created but not confirmed.
    CONFIRMED: User has been confirmed. EXTERNAL_PROVIDER: User signed in with a third-party IdP. RESET_REQUIRED: User
    is confirmed, but the user must request a code and reset their password before they can sign in.
    FORCE_CHANGE_PASSWORD: The user is confirmed and the user can sign in using a temporary password, but on first
    sign-in, the user must change their password to a new value before doing anything else. The statuses ARCHIVED,
    UNKNOWN, and COMPROMISED are no longer used."""

    UNCONFIRMED = "UNCONFIRMED"
    CONFIRMED = "CONFIRMED"
    ARCHIVED = "ARCHIVED"
    COMPROMISED = "COMPROMISED"
    UNKNOWN = "UNKNOWN"
    RESET_REQUIRED = "RESET_REQUIRED"
    FORCE_CHANGE_PASSWORD = "FORCE_CHANGE_PASSWORD"
    EXTERNAL_PROVIDER = "EXTERNAL_PROVIDER"

    __str__ = str.__str__


UserStatusOrStr: TypeAlias = Annotated[UserStatus | str, open_enum_validator(UserStatus)]
