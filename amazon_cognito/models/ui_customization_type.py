from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class UiCustomizationType(SdkBaseModel):
    user_pool_id: Optional[str] = Field(default=UNSET, alias="UserPoolId")
    """The ID of the user pool with hosted UI customizations."""

    client_id: Optional[str] = Field(default=UNSET, alias="ClientId")
    """The app client ID for your UI customization. When this value isn't present, the customization applies to all user
    pool app clients that don't have client-level settings.."""

    image_url: Optional[str] = Field(default=UNSET, alias="ImageUrl")
    """A URL path to the hosted logo image of your UI customization."""

    css: Optional[str] = Field(default=UNSET, alias="CSS")
    """The CSS values in the UI customization."""

    css_version: Optional[str] = Field(default=UNSET, alias="CSSVersion")
    """The CSS version number."""

    last_modified_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="LastModifiedDate")
    """The date and time when the item was modified. Amazon Cognito returns this timestamp in UNIX epoch time format.
    Your SDK might render the output in a human-readable format like ISO 8601 or a Java Date object."""

    creation_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="CreationDate")
    """The date and time when the item was created. Amazon Cognito returns this timestamp in UNIX epoch time format.
    Your SDK might render the output in a human-readable format like ISO 8601 or a Java Date object."""


class UiCustomizationTypeDict(TypedDict):
    user_pool_id: NotRequired[str]
    client_id: NotRequired[str]
    image_url: NotRequired[str]
    css: NotRequired[str]
    css_version: NotRequired[str]
    last_modified_date: NotRequired[RFC3339DateTime]
    creation_date: NotRequired[RFC3339DateTime]
