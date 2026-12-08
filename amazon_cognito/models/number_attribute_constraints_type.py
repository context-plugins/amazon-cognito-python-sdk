from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class NumberAttributeConstraintsType(SdkBaseModel):
    min_value: Optional[str] = Field(default=UNSET, alias="MinValue")
    """The minimum value of an attribute that is of the number data type."""

    max_value: Optional[str] = Field(default=UNSET, alias="MaxValue")
    """The maximum length of a number attribute value. Must be a number less than or equal to 2^1023, represented as a
    string with a length of 131072 characters or fewer."""


class NumberAttributeConstraintsTypeDict(TypedDict):
    min_value: NotRequired[str]
    max_value: NotRequired[str]
