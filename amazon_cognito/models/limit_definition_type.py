from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class LimitDefinitionType(SdkBaseModel):
    limit_class: Literal["API_CATEGORY"] = Field(default="API_CATEGORY", alias="LimitClass")
    """The class of the limit. For API rate limits, this is API_CATEGORY."""

    attributes: dict[str, str] = Field(alias="Attributes")
    """The attributes that identify the specific limit. For API rate limits, specify the Category key with a value like
    UserAuthentication or UserCreation."""


class LimitDefinitionTypeDict(TypedDict):
    limit_class: Literal["API_CATEGORY"]
    attributes: dict[str, str]
