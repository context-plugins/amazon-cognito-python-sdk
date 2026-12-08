from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .code_delivery_details_type import CodeDeliveryDetailsType, CodeDeliveryDetailsTypeDict


class ForgotPasswordResponse(SdkBaseModel):
    code_delivery_details: Optional[CodeDeliveryDetailsType] = Field(default=UNSET, alias="CodeDeliveryDetails")


class ForgotPasswordResponseDict(TypedDict):
    code_delivery_details: NotRequired[CodeDeliveryDetailsTypeDict]
