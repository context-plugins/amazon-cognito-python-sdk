from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ChallengeResponse(str, Enum):
    """The set of key-value pairs that provides a response to the requested challenge."""

    SUCCESS = "Success"
    FAILURE = "Failure"

    __str__ = str.__str__


ChallengeResponseOrStr: TypeAlias = Annotated[ChallengeResponse | str, open_enum_validator(ChallengeResponse)]
