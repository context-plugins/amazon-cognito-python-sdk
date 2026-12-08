from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DeleteManagedLoginBrandingRequest(SdkBaseModel):
    managed_login_branding_id: str = Field(alias="ManagedLoginBrandingId")
    """The ID of the managed login branding style that you want to delete."""

    user_pool_id: str = Field(alias="UserPoolId")
    """The ID of the user pool that contains the managed login branding style that you want to delete."""


class DeleteManagedLoginBrandingRequestDict(TypedDict):
    managed_login_branding_id: str
    user_pool_id: str
