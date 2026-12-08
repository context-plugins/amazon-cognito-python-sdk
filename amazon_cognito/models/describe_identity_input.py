from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DescribeIdentityInput(SdkBaseModel):
    identity_id: str = Field(alias="IdentityId")
    """A unique identifier in the format REGION:GUID."""


class DescribeIdentityInputDict(TypedDict):
    identity_id: str
