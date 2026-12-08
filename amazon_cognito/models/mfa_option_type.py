from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.delivery_medium import DeliveryMediumOrStr


class MfaOptionType(SdkBaseModel):
    delivery_medium: Optional[DeliveryMediumOrStr] = Field(default=UNSET, alias="DeliveryMedium")
    """The delivery medium to send the MFA code. You can use this parameter to set only the SMS delivery medium
    value."""

    attribute_name: Optional[str] = Field(default=UNSET, alias="AttributeName")
    """The attribute name of the MFA option type. The only valid value is phone_number."""


class MfaOptionTypeDict(TypedDict):
    delivery_medium: NotRequired[DeliveryMediumOrStr]
    attribute_name: NotRequired[str]
