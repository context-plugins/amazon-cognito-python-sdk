from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class TagResourceRequest(SdkBaseModel):
    resource_arn: str = Field(alias="ResourceArn")
    """The Amazon Resource Name (ARN) of the user pool to assign the tags to."""

    tags: dict[str, str] = Field(alias="Tags")
    """An array of tag keys and values that you want to assign to the user pool."""


class TagResourceRequestDict(TypedDict):
    resource_arn: str
    tags: dict[str, str]
