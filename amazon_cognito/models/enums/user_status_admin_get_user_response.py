from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class UserStatusAdminGetUserResponse(str, Enum):
    """The user's status. Can be one of the following: UNCONFIRMED - User has been created but not confirmed. CONFIRMED
    - User has been confirmed. UNKNOWN - User status isn't known. RESET_REQUIRED - User is confirmed, but the user must
    request a code and reset their password before they can sign in. FORCE_CHANGE_PASSWORD - The user is confirmed and
    the user can sign in using a temporary password, but on first sign-in, the user must change their password to a new
    value before doing anything else. EXTERNAL_PROVIDER - The user signed in with a third-party identity provider."""

    UNCONFIRMED = "UNCONFIRMED"
    CONFIRMED = "CONFIRMED"
    ARCHIVED = "ARCHIVED"
    COMPROMISED = "COMPROMISED"
    UNKNOWN = "UNKNOWN"
    RESET_REQUIRED = "RESET_REQUIRED"
    FORCE_CHANGE_PASSWORD = "FORCE_CHANGE_PASSWORD"
    EXTERNAL_PROVIDER = "EXTERNAL_PROVIDER"

    __str__ = str.__str__


UserStatusAdminGetUserResponseOrStr: TypeAlias = Annotated[
    UserStatusAdminGetUserResponse | str, open_enum_validator(UserStatusAdminGetUserResponse)
]
