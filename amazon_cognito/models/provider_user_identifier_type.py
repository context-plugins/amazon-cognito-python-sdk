from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ProviderUserIdentifierType(SdkBaseModel):
    provider_name: Optional[str] = Field(default=UNSET, alias="ProviderName")
    """The name of the provider, such as Facebook, Google, or Login with Amazon."""

    provider_attribute_name: Optional[str] = Field(default=UNSET, alias="ProviderAttributeName")
    """The name of the provider attribute to link to, such as NameID."""

    provider_attribute_value: Optional[str] = Field(default=UNSET, alias="ProviderAttributeValue")
    """The value of the provider attribute to link to, such as xxxxx_account."""


class ProviderUserIdentifierTypeDict(TypedDict):
    provider_name: NotRequired[str]
    provider_attribute_name: NotRequired[str]
    provider_attribute_value: NotRequired[str]
