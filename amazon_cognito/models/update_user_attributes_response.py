from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .code_delivery_details_type import CodeDeliveryDetailsType, CodeDeliveryDetailsTypeDict


class UpdateUserAttributesResponse(SdkBaseModel):
    code_delivery_details_list: Optional[list[CodeDeliveryDetailsType]] = Field(
        default=UNSET, alias="CodeDeliveryDetailsList"
    )
    """When the attribute-update request includes an email address or phone number attribute, Amazon Cognito sends a
    message to users with a code that confirms ownership of the new value that they entered. The CodeDeliveryDetails
    object is information about the delivery destination for that link or code. This behavior happens in user pools
    configured to automatically verify changes to those attributes. For more information, see Verifying when users
    change their email or phone number."""


class UpdateUserAttributesResponseDict(TypedDict):
    code_delivery_details_list: NotRequired[list[CodeDeliveryDetailsTypeDict]]
