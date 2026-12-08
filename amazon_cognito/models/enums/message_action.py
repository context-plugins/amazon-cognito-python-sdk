from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class MessageAction(str, Enum):
    """Set to RESEND to resend the invitation message to a user that already exists, and to reset the temporary-password
    duration with a new temporary password. Set to SUPPRESS to suppress sending the message. You can specify only one
    value."""

    RESEND = "RESEND"
    SUPPRESS = "SUPPRESS"

    __str__ = str.__str__


MessageActionOrStr: TypeAlias = Annotated[MessageAction | str, open_enum_validator(MessageAction)]
