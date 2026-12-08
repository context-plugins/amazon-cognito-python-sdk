from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.attributes_require_verification_before_update import AttributesRequireVerificationBeforeUpdateOrStr


class UserAttributeUpdateSettingsType(SdkBaseModel):
    attributes_require_verification_before_update: Optional[
        list[AttributesRequireVerificationBeforeUpdateOrStr]
    ] = Field(default=UNSET, alias="AttributesRequireVerificationBeforeUpdate")
    """Requires that your user verifies their email address, phone number, or both before Amazon Cognito updates the
    value of that attribute. When you update a user attribute that has this option activated, Amazon Cognito sends a
    verification message to the new phone number or email address. Amazon Cognito doesn’t change the value of the
    attribute until your user responds to the verification message and confirms the new value. When
    AttributesRequireVerificationBeforeUpdate is false, your user pool doesn't require that your users verify attribute
    changes before Amazon Cognito updates them. In a user p"""


class UserAttributeUpdateSettingsTypeDict(TypedDict):
    attributes_require_verification_before_update: NotRequired[list[AttributesRequireVerificationBeforeUpdateOrStr]]
