from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class MergeDeveloperIdentitiesResponse(SdkBaseModel):
    identity_id: Optional[str] = Field(default=UNSET, alias="IdentityId")
    """A unique identifier in the format REGION:GUID."""


class MergeDeveloperIdentitiesResponseDict(TypedDict):
    identity_id: NotRequired[str]
