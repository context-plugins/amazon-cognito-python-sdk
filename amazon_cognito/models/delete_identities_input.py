from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DeleteIdentitiesInput(SdkBaseModel):
    identity_ids_to_delete: list[str] = Field(alias="IdentityIdsToDelete")
    """A list of 1-60 identities that you want to delete."""


class DeleteIdentitiesInputDict(TypedDict):
    identity_ids_to_delete: list[str]
