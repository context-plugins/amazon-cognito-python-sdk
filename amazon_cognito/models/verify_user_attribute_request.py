from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class VerifyUserAttributeRequest(SdkBaseModel):
    access_token: str = Field(alias="AccessToken")
    """A valid access token that Amazon Cognito issued to the currently signed-in user. Must include a scope claim for
    aws.cognito.signin.user.admin."""

    attribute_name: str = Field(alias="AttributeName")
    """The name of the attribute that you want to verify."""

    code: str = Field(alias="Code")
    """The verification code that your user pool sent to the added or changed attribute, for example the user's email
    address."""


class VerifyUserAttributeRequestDict(TypedDict):
    access_token: str
    attribute_name: str
    code: str
