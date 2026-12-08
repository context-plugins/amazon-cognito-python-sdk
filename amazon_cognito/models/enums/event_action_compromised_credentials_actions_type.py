from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class EventActionCompromisedCredentialsActionsType(str, Enum):
    """The action that Amazon Cognito takes when it detects compromised credentials."""

    BLOCK = "BLOCK"
    NO_ACTION = "NO_ACTION"

    __str__ = str.__str__


EventActionCompromisedCredentialsActionsTypeOrStr: TypeAlias = Annotated[
    EventActionCompromisedCredentialsActionsType | str,
    open_enum_validator(EventActionCompromisedCredentialsActionsType),
]
