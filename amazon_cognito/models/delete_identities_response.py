from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .unprocessed_identity_id import UnprocessedIdentityId, UnprocessedIdentityIdDict


class DeleteIdentitiesResponse(SdkBaseModel):
    unprocessed_identity_ids: Optional[list[UnprocessedIdentityId]] = Field(
        default=UNSET, alias="UnprocessedIdentityIds"
    )
    """An array of UnprocessedIdentityId objects, each of which contains an ErrorCode and IdentityId."""


class DeleteIdentitiesResponseDict(TypedDict):
    unprocessed_identity_ids: NotRequired[list[UnprocessedIdentityIdDict]]
