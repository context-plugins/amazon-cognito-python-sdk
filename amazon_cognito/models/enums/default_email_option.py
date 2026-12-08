from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class DefaultEmailOption(str, Enum):
    """The configuration of verification emails to contain a clickable link or a verification code. For link, your
    template body must contain link text in the format {##Click here##}. "Click here" in the example is a customizable
    string. For code, your template body must contain a code placeholder in the format {####}."""

    CONFIRM_WITH_LINK = "CONFIRM_WITH_LINK"
    CONFIRM_WITH_CODE = "CONFIRM_WITH_CODE"

    __str__ = str.__str__


DefaultEmailOptionOrStr: TypeAlias = Annotated[DefaultEmailOption | str, open_enum_validator(DefaultEmailOption)]
