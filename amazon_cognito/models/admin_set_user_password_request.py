from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AdminSetUserPasswordRequest(SdkBaseModel):
    user_pool_id: str = Field(alias="UserPoolId")
    """The ID of the user pool where you want to set the user's password."""

    username: str = Field(alias="Username")
    """The name of the user that you want to query or modify. The value of this parameter is typically your user's
    username, but it can be any of their alias attributes. If username isn't an alias attribute in your user pool, this
    value must be the sub of a local user or the username of a user from a third-party IdP."""

    password: str = Field(alias="Password")
    """The new temporary or permanent password that you want to set for the user. You can't remove the password for a
    user who already has a password so that they can only sign in with passwordless methods. In this scenario, you must
    create a new user without a password."""

    permanent: Optional[bool] = Field(default=UNSET, alias="Permanent")
    """Set to true to set a password that the user can immediately sign in with. Set to false to set a temporary
    password that the user must change on their next sign-in."""


class AdminSetUserPasswordRequestDict(TypedDict):
    user_pool_id: str
    username: str
    password: str
    permanent: NotRequired[bool]
