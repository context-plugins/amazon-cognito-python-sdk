from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.category import CategoryOrStr
from .enums.color_mode import ColorModeOrStr
from .enums.extension import ExtensionOrStr


class AssetType(SdkBaseModel):
    category: CategoryOrStr = Field(alias="Category")
    """The category that the image corresponds to in your managed login configuration. Managed login has asset
    categories for different types of logos, backgrounds, and icons."""

    color_mode: ColorModeOrStr = Field(alias="ColorMode")
    """The display-mode target of the asset: light, dark, or browser-adaptive. For example, Amazon Cognito displays a
    dark-mode image only when the browser or application is in dark mode, but displays a browser-adaptive file in all
    contexts."""

    extension: ExtensionOrStr = Field(alias="Extension")
    """The file type of the image file."""

    bytes_: Optional[str] = Field(default=UNSET, alias="Bytes")
    """The image file, in Base64-encoded binary."""

    resource_id: Optional[str] = Field(default=UNSET, alias="ResourceId")
    """The ID of the asset."""


class AssetTypeDict(TypedDict):
    category: CategoryOrStr
    color_mode: ColorModeOrStr
    extension: ExtensionOrStr
    bytes_: NotRequired[str]
    resource_id: NotRequired[str]
