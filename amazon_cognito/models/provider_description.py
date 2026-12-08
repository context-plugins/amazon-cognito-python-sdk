from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.provider_type_provider_description import ProviderTypeProviderDescriptionOrStr


class ProviderDescription(SdkBaseModel):
    provider_name: Optional[str] = Field(default=UNSET, alias="ProviderName")
    """The name of the IdP, for example MySAMLProvider."""

    provider_type: Optional[ProviderTypeProviderDescriptionOrStr] = Field(default=UNSET, alias="ProviderType")
    """The type of the provider, for example SAML. Amazon Cognito supports SAML 2.0, OIDC, and social IdPs. User pools
    list supported social IdPs by name in this response parameter: Facebook, Google, Login with Amazon, and Sign in with
    Apple."""

    last_modified_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="LastModifiedDate")
    """The date and time when the item was modified. Amazon Cognito returns this timestamp in UNIX epoch time format.
    Your SDK might render the output in a human-readable format like ISO 8601 or a Java Date object."""

    creation_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="CreationDate")
    """The date and time when the item was created. Amazon Cognito returns this timestamp in UNIX epoch time format.
    Your SDK might render the output in a human-readable format like ISO 8601 or a Java Date object."""


class ProviderDescriptionDict(TypedDict):
    provider_name: NotRequired[str]
    provider_type: NotRequired[ProviderTypeProviderDescriptionOrStr]
    last_modified_date: NotRequired[RFC3339DateTime]
    creation_date: NotRequired[RFC3339DateTime]
