from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AddUserPoolClientSecretRequest(SdkBaseModel):
    user_pool_id: str = Field(alias="UserPoolId")
    """The ID of the user pool that contains the app client."""

    client_id: str = Field(alias="ClientId")
    """The ID of the app client for which you want to create a new secret."""

    client_secret: Optional[str] = Field(default=UNSET, alias="ClientSecret")
    """The client secret value you want to use. If you don't provide this parameter, Amazon Cognito generates a secure
    secret for you."""


class AddUserPoolClientSecretRequestDict(TypedDict):
    user_pool_id: str
    client_id: str
    client_secret: NotRequired[str]
