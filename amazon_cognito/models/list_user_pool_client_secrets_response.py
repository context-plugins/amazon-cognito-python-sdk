from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .client_secret_descriptor_type import ClientSecretDescriptorType, ClientSecretDescriptorTypeDict


class ListUserPoolClientSecretsResponse(SdkBaseModel):
    client_secrets: Optional[list[ClientSecretDescriptorType]] = Field(default=UNSET, alias="ClientSecrets")
    """A list of client secret descriptors containing the identifier and creation date for each secret. For security
    reasons, the response never reveals the actual secret value in ClientSecretValue."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The identifier that Amazon Cognito returned with the previous request to this operation. When you include a
    pagination token in your request, Amazon Cognito returns the next set of items in the list. By use of this token,
    you can paginate through the full list of items."""


class ListUserPoolClientSecretsResponseDict(TypedDict):
    client_secrets: NotRequired[list[ClientSecretDescriptorTypeDict]]
    next_token: NotRequired[str]
