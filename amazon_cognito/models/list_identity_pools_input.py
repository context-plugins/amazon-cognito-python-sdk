from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ListIdentityPoolsInput(SdkBaseModel):
    max_results: int = Field(alias="MaxResults")
    """The maximum number of identities to return."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """A pagination token."""


class ListIdentityPoolsInputDict(TypedDict):
    max_results: int
    next_token: NotRequired[str]
