from __future__ import annotations

from typing import Any

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .asset_type import AssetType, AssetTypeDict


class CreateManagedLoginBrandingRequest(SdkBaseModel):
    user_pool_id: str = Field(alias="UserPoolId")
    """The ID of the user pool where you want to create a new branding style."""

    client_id: str = Field(alias="ClientId")
    """The app client that you want to create the branding style for. Each style is linked to an app client until you
    delete it."""

    use_cognito_provided_values: Optional[bool] = Field(default=UNSET, alias="UseCognitoProvidedValues")
    """When true, applies the default branding style options. These default options are managed by Amazon Cognito. You
    can modify them later in the branding editor. When you specify true for this option, you must also omit values for
    Settings and Assets in the request."""

    settings: Optional[dict[str, Any]] = Field(default=UNSET, alias="Settings")
    """A JSON file, encoded as a Document type, with the the settings that you want to apply to your style. The
    following components are not currently implemented and reserved for future use: signUp instructions
    sessionTimerDisplay languageSelector (for localization, see Managed login localization)"""

    assets: Optional[list[AssetType]] = Field(default=UNSET, alias="Assets")
    """An array of image files that you want to apply to functions like backgrounds, logos, and icons. Each object must
    also indicate whether it is for dark mode, light mode, or browser-adaptive mode."""


class CreateManagedLoginBrandingRequestDict(TypedDict):
    user_pool_id: str
    client_id: str
    use_cognito_provided_values: NotRequired[bool]
    settings: NotRequired[dict[str, Any]]
    assets: NotRequired[list[AssetTypeDict]]
