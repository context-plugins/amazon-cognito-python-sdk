from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class GetClientTokenRequest(SdkBaseModel):
    client_id: str = Field(alias="ClientId")
    """The ID of the app client that requests the access token. The app client must have a client secret and the
    ALLOW_CLIENT_TOKEN_AUTH authentication flow."""

    secret: str = Field(alias="Secret")
    """An active secret for the app client."""

    scopes: Optional[list[str]] = Field(default=UNSET, alias="Scopes")
    """The custom scopes to authorize in the access token, in the format resource-server-identifier/scope-name. Each
    scope must belong to a resource server in your user pool. If you don't specify any scopes, Amazon Cognito authorizes
    the scopes that are configured for the app client."""

    client_metadata: Optional[dict[str, str]] = Field(default=UNSET, alias="ClientMetadata")
    """A map of custom key-value pairs that you can provide as input for any custom workflows that this action triggers.
    You create custom workflows by assigning Lambda functions to user pool triggers. When Amazon Cognito invokes any of
    these functions, it passes a JSON payload, which the function receives as input. This payload contains a
    clientMetadata attribute that provides the data that you assigned to the ClientMetadata parameter in your request.
    In your function code, you can process the clientMetadata value to enhance your workflow for your specific needs. To
    review the Lambda trigger types t"""


class GetClientTokenRequestDict(TypedDict):
    client_id: str
    secret: str
    scopes: NotRequired[list[str]]
    client_metadata: NotRequired[dict[str, str]]
