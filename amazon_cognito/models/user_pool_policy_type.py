from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .password_policy_type import PasswordPolicyType, PasswordPolicyTypeDict
from .sign_in_policy_type import SignInPolicyType, SignInPolicyTypeDict


class UserPoolPolicyType(SdkBaseModel):
    password_policy: Optional[PasswordPolicyType] = Field(default=UNSET, alias="PasswordPolicy")
    sign_in_policy: Optional[SignInPolicyType] = Field(default=UNSET, alias="SignInPolicy")


class UserPoolPolicyTypeDict(TypedDict):
    password_policy: NotRequired[PasswordPolicyTypeDict]
    sign_in_policy: NotRequired[SignInPolicyTypeDict]
