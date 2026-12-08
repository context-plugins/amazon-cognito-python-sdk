from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CognitoIdentityProvider(SdkBaseModel):
    provider_name: Optional[str] = Field(default=UNSET, alias="ProviderName")
    """The provider name for an Amazon Cognito user pool. For example,
    cognito-idp.us-east-1.amazonaws.com/us-east-1_123456789."""

    client_id: Optional[str] = Field(default=UNSET, alias="ClientId")
    """The client ID for the Amazon Cognito user pool."""

    server_side_token_check: Optional[bool] = Field(default=UNSET, alias="ServerSideTokenCheck")
    """TRUE if server-side token validation is enabled for the identity provider’s token. Once you set
    ServerSideTokenCheck to TRUE for an identity pool, that identity pool will check with the integrated user pools to
    make sure that the user has not been globally signed out or deleted before the identity pool provides an OIDC token
    or Amazon Web Services credentials for the user. If the user is signed out or deleted, the identity pool will return
    a 400 Not Authorized error."""


class CognitoIdentityProviderDict(TypedDict):
    provider_name: NotRequired[str]
    client_id: NotRequired[str]
    server_side_token_check: NotRequired[bool]
