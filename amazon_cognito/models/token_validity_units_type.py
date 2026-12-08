from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.access_token import AccessTokenOrStr
from .enums.id_token import IdTokenOrStr
from .enums.refresh_token import RefreshTokenOrStr


class TokenValidityUnitsType(SdkBaseModel):
    access_token: Optional[AccessTokenOrStr] = Field(default=UNSET, alias="AccessToken")
    """A time unit for the value that you set in the AccessTokenValidity parameter. The default AccessTokenValidity time
    unit is hours. AccessTokenValidity duration can range from five minutes to one day."""

    id_token: Optional[IdTokenOrStr] = Field(default=UNSET, alias="IdToken")
    """A time unit for the value that you set in the IdTokenValidity parameter. The default IdTokenValidity time unit is
    hours. IdTokenValidity duration can range from five minutes to one day."""

    refresh_token: Optional[RefreshTokenOrStr] = Field(default=UNSET, alias="RefreshToken")
    """A time unit for the value that you set in the RefreshTokenValidity parameter. The default RefreshTokenValidity
    time unit is days. RefreshTokenValidity duration can range from 60 minutes to 10 years."""


class TokenValidityUnitsTypeDict(TypedDict):
    access_token: NotRequired[AccessTokenOrStr]
    id_token: NotRequired[IdTokenOrStr]
    refresh_token: NotRequired[RefreshTokenOrStr]
