from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class UserVerification(str, Enum):
    """When required, users can only register and sign in users with passkeys that are capable of user verification.
    When preferred, your user pool doesn't require the use of authenticators with user verification but encourages
    it."""

    REQUIRED = "required"
    PREFERRED = "preferred"

    __str__ = str.__str__


UserVerificationOrStr: TypeAlias = Annotated[UserVerification | str, open_enum_validator(UserVerification)]
