from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Role(str, Enum):
    """The role of the user pool replica that determines which API operations are enabled. PRIMARY The primary replica
    supports all end user and administrator operations. SECONDARY The secondary replica supports a limited set of end
    user and administrator operations. Generally, only administrator operations that set configurations specific to the
    replica, and only end-user operations that do not create or change attributes of a user are supported."""

    PRIMARY = "PRIMARY"
    SECONDARY = "SECONDARY"

    __str__ = str.__str__


RoleOrStr: TypeAlias = Annotated[Role | str, open_enum_validator(Role)]
