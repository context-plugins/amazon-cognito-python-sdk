from __future__ import annotations

from typing import Any

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .asset_type import AssetType, AssetTypeDict


class ManagedLoginBrandingType(SdkBaseModel):
    managed_login_branding_id: Optional[str] = Field(default=UNSET, alias="ManagedLoginBrandingId")
    """The ID of the managed login branding style."""

    user_pool_id: Optional[str] = Field(default=UNSET, alias="UserPoolId")
    """The user pool where the branding style is assigned."""

    use_cognito_provided_values: Optional[bool] = Field(default=UNSET, alias="UseCognitoProvidedValues")
    """When true, applies the default branding style options. This option reverts to default style options that are
    managed by Amazon Cognito. You can modify them later in the branding editor. When you specify true for this option,
    you must also omit values for Settings and Assets in the request."""

    settings: Optional[dict[str, Any]] = Field(default=UNSET, alias="Settings")
    """A JSON file, encoded as a Document type, with the the settings that you want to apply to your style. The
    following components are not currently implemented and reserved for future use: signUp instructions
    sessionTimerDisplay languageSelector (for localization, see Managed login localization)"""

    assets: Optional[list[AssetType]] = Field(default=UNSET, alias="Assets")
    """An array of image files that you want to apply to roles like backgrounds, logos, and icons. Each object must also
    indicate whether it is for dark mode, light mode, or browser-adaptive mode."""

    creation_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="CreationDate")
    """The date and time when the item was created. Amazon Cognito returns this timestamp in UNIX epoch time format.
    Your SDK might render the output in a human-readable format like ISO 8601 or a Java Date object."""

    last_modified_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="LastModifiedDate")
    """The date and time when the item was modified. Amazon Cognito returns this timestamp in UNIX epoch time format.
    Your SDK might render the output in a human-readable format like ISO 8601 or a Java Date object."""


class ManagedLoginBrandingTypeDict(TypedDict):
    managed_login_branding_id: NotRequired[str]
    user_pool_id: NotRequired[str]
    use_cognito_provided_values: NotRequired[bool]
    settings: NotRequired[dict[str, Any]]
    assets: NotRequired[list[AssetTypeDict]]
    creation_date: NotRequired[RFC3339DateTime]
    last_modified_date: NotRequired[RFC3339DateTime]
