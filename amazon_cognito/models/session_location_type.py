from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class SessionLocationType(SdkBaseModel):
    city: Optional[str] = Field(default=UNSET, alias="City")
    """The city of the most recent activity on the session, derived from the IP address. This value can be null if
    geo-IP resolution fails. The maximum length is 256 characters."""

    country: Optional[str] = Field(default=UNSET, alias="Country")
    """The country of the most recent activity on the session, derived from the IP address and returned in English (for
    example, United States). This is a country name as returned by the geo-IP database, not an ISO country code, and can
    be unknown if geo-IP resolution fails."""


class SessionLocationTypeDict(TypedDict):
    city: NotRequired[str]
    country: NotRequired[str]
