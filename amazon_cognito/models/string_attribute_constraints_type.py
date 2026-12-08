from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class StringAttributeConstraintsType(SdkBaseModel):
    min_length: Optional[str] = Field(default=UNSET, alias="MinLength")
    """The minimum length of a string attribute value."""

    max_length: Optional[str] = Field(default=UNSET, alias="MaxLength")
    """The maximum length of a string attribute value. Must be a number less than or equal to 2^1023, represented as a
    string with a length of 131072 characters or fewer."""


class StringAttributeConstraintsTypeDict(TypedDict):
    min_length: NotRequired[str]
    max_length: NotRequired[str]
