from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .managed_login_branding_type import ManagedLoginBrandingType, ManagedLoginBrandingTypeDict


class DescribeManagedLoginBrandingResponse(SdkBaseModel):
    managed_login_branding: Optional[ManagedLoginBrandingType] = Field(default=UNSET, alias="ManagedLoginBranding")


class DescribeManagedLoginBrandingResponseDict(TypedDict):
    managed_login_branding: NotRequired[ManagedLoginBrandingTypeDict]
