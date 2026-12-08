from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class AdminDeleteUserAttributesRequest(SdkBaseModel):
    user_pool_id: str = Field(alias="UserPoolId")
    """The ID of the user pool where you want to delete user attributes."""

    username: str = Field(alias="Username")
    """The name of the user that you want to query or modify. The value of this parameter is typically your user's
    username, but it can be any of their alias attributes. If username isn't an alias attribute in your user pool, this
    value must be the sub of a local user or the username of a user from a third-party IdP."""

    user_attribute_names: list[str] = Field(alias="UserAttributeNames")
    """An array of strings representing the user attribute names you want to delete. For custom attributes, you must
    prepend the custom: prefix to the attribute name."""


class AdminDeleteUserAttributesRequestDict(TypedDict):
    user_pool_id: str
    username: str
    user_attribute_names: list[str]
