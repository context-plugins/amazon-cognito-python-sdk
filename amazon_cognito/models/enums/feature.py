from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Feature(str, Enum):
    """The state of refresh token rotation for the current app client."""

    ENABLED = "ENABLED"
    DISABLED = "DISABLED"

    __str__ = str.__str__


FeatureOrStr: TypeAlias = Annotated[Feature | str, open_enum_validator(Feature)]
