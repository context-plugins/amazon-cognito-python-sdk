from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .new_device_metadata_type import NewDeviceMetadataType, NewDeviceMetadataTypeDict


class AuthenticationResultType(SdkBaseModel):
    access_token: Optional[str] = Field(default=UNSET, alias="AccessToken")
    """Your user's access token."""

    expires_in: Optional[int] = Field(default=UNSET, alias="ExpiresIn")
    """The expiration period of the authentication result in seconds."""

    token_type: Optional[str] = Field(default=UNSET, alias="TokenType")
    """The intended use of the token, for example Bearer."""

    refresh_token: Optional[str] = Field(default=UNSET, alias="RefreshToken")
    """Your user's refresh token."""

    id_token: Optional[str] = Field(default=UNSET, alias="IdToken")
    """Your user's ID token."""

    new_device_metadata: Optional[NewDeviceMetadataType] = Field(default=UNSET, alias="NewDeviceMetadata")


class AuthenticationResultTypeDict(TypedDict):
    access_token: NotRequired[str]
    expires_in: NotRequired[int]
    token_type: NotRequired[str]
    refresh_token: NotRequired[str]
    id_token: NotRequired[str]
    new_device_metadata: NotRequired[NewDeviceMetadataTypeDict]
