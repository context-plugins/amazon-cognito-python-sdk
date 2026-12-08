from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusDomainDescriptionType(str, Enum):
    """The domain status."""

    CREATING = "CREATING"
    DELETING = "DELETING"
    UPDATING = "UPDATING"
    ACTIVE = "ACTIVE"
    FAILED = "FAILED"

    __str__ = str.__str__


StatusDomainDescriptionTypeOrStr: TypeAlias = Annotated[
    StatusDomainDescriptionType | str, open_enum_validator(StatusDomainDescriptionType)
]
