from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AmbiguousRoleResolution(str, Enum):
    """If you specify Token or Rules as the Type, AmbiguousRoleResolution is required. Specifies the action to be taken
    if either no rules match the claim value for the Rules type, or there is no cognito:preferred_role claim and there
    are multiple cognito:roles matches for the Token type."""

    AUTHENTICATED_ROLE = "AuthenticatedRole"
    DENY = "Deny"

    __str__ = str.__str__


AmbiguousRoleResolutionOrStr: TypeAlias = Annotated[
    AmbiguousRoleResolution | str, open_enum_validator(AmbiguousRoleResolution)
]
