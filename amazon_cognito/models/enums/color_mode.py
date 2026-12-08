from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ColorMode(str, Enum):
    """The display-mode target of the asset: light, dark, or browser-adaptive. For example, Amazon Cognito displays a
    dark-mode image only when the browser or application is in dark mode, but displays a browser-adaptive file in all
    contexts."""

    LIGHT = "LIGHT"
    DARK = "DARK"
    DYNAMIC = "DYNAMIC"

    __str__ = str.__str__


ColorModeOrStr: TypeAlias = Annotated[ColorMode | str, open_enum_validator(ColorMode)]
