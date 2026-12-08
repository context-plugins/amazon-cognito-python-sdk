from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Extension(str, Enum):
    """The file type of the image file."""

    ICO = "ICO"
    JPEG = "JPEG"
    PNG = "PNG"
    SVG = "SVG"
    WEBP = "WEBP"

    __str__ = str.__str__


ExtensionOrStr: TypeAlias = Annotated[Extension | str, open_enum_validator(Extension)]
