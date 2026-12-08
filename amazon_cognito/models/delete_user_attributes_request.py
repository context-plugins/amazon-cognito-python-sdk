from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DeleteUserAttributesRequest(SdkBaseModel):
    user_attribute_names: list[str] = Field(alias="UserAttributeNames")
    """An array of strings representing the user attribute names you want to delete. For custom attributes, you must
    prepend the custom: prefix to the attribute name, for example custom:department."""

    access_token: str = Field(alias="AccessToken")
    """A valid access token that Amazon Cognito issued to the currently signed-in user. Must include a scope claim for
    aws.cognito.signin.user.admin."""


class DeleteUserAttributesRequestDict(TypedDict):
    user_attribute_names: list[str]
    access_token: str
