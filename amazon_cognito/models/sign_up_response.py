from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .code_delivery_details_type import CodeDeliveryDetailsType, CodeDeliveryDetailsTypeDict


class SignUpResponse(SdkBaseModel):
    user_confirmed: bool = Field(alias="UserConfirmed")
    """Indicates whether the user was automatically confirmed. You can auto-confirm users with a pre sign-up Lambda
    trigger."""

    code_delivery_details: Optional[CodeDeliveryDetailsType] = Field(default=UNSET, alias="CodeDeliveryDetails")
    user_sub: str = Field(alias="UserSub")
    """The unique identifier of the new user, for example a1b2c3d4-5678-90ab-cdef-EXAMPLE11111."""

    session: Optional[str] = Field(default=UNSET, alias="Session")
    """A session Id that you can pass to ConfirmSignUp when you want to immediately sign in your user with the USER_AUTH
    flow after they complete sign-up."""


class SignUpResponseDict(TypedDict):
    user_confirmed: bool
    code_delivery_details: NotRequired[CodeDeliveryDetailsTypeDict]
    user_sub: str
    session: NotRequired[str]
