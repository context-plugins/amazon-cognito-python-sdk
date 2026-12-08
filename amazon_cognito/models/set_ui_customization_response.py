from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .ui_customization_type import UiCustomizationType, UiCustomizationTypeDict


class SetUiCustomizationResponse(SdkBaseModel):
    ui_customization: UiCustomizationType = Field(alias="UICustomization")


class SetUiCustomizationResponseDict(TypedDict):
    ui_customization: UiCustomizationTypeDict
