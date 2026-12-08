from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.delivery_medium_code_delivery_details_type import DeliveryMediumCodeDeliveryDetailsTypeOrStr


class CodeDeliveryDetailsType(SdkBaseModel):
    destination: Optional[str] = Field(default=UNSET, alias="Destination")
    """The email address or phone number destination where Amazon Cognito sent the code."""

    delivery_medium: Optional[DeliveryMediumCodeDeliveryDetailsTypeOrStr] = Field(default=UNSET, alias="DeliveryMedium")
    """The method that Amazon Cognito used to send the code."""

    attribute_name: Optional[str] = Field(default=UNSET, alias="AttributeName")
    """The name of the attribute that Amazon Cognito verifies with the code."""


class CodeDeliveryDetailsTypeDict(TypedDict):
    destination: NotRequired[str]
    delivery_medium: NotRequired[DeliveryMediumCodeDeliveryDetailsTypeOrStr]
    attribute_name: NotRequired[str]
