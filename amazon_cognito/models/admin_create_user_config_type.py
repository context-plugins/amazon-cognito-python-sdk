from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .message_template_type import MessageTemplateType, MessageTemplateTypeDict


class AdminCreateUserConfigType(SdkBaseModel):
    allow_admin_create_user_only: Optional[bool] = Field(default=UNSET, alias="AllowAdminCreateUserOnly")
    """The setting for allowing self-service sign-up. When true, only administrators can create new user profiles. When
    false, users can register themselves and create a new user profile with the SignUp operation."""

    unused_account_validity_days: Optional[int] = Field(default=UNSET, alias="UnusedAccountValidityDays")
    """This parameter is no longer in use. The password expiration limit in days for administrator-created users. When
    this time expires, the user can't sign in with their temporary password. To reset the account after that time limit,
    you must call AdminCreateUser again, specifying RESEND for the MessageAction parameter. The default value for this
    parameter is 7."""

    invite_message_template: Optional[MessageTemplateType] = Field(default=UNSET, alias="InviteMessageTemplate")


class AdminCreateUserConfigTypeDict(TypedDict):
    allow_admin_create_user_only: NotRequired[bool]
    unused_account_validity_days: NotRequired[int]
    invite_message_template: NotRequired[MessageTemplateTypeDict]
