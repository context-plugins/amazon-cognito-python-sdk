from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CreateTermsRequest(SdkBaseModel):
    user_pool_id: str = Field(alias="UserPoolId")
    """The ID of the user pool where you want to create terms documents."""

    client_id: str = Field(alias="ClientId")
    """The ID of the app client where you want to create terms documents. Must be an app client in the requested user
    pool."""

    terms_name: str = Field(alias="TermsName")
    """A friendly name for the document that you want to create in the current request. Must begin with terms-of-use or
    privacy-policy as identification of the document type. Provide URLs for both terms-of-use and privacy-policy in
    separate requests."""

    terms_source: Literal["LINK"] = Field(default="LINK", alias="TermsSource")
    """This parameter is reserved for future use and currently accepts only one value."""

    enforcement: Literal["NONE"] = Field(default="NONE", alias="Enforcement")
    """This parameter is reserved for future use and currently accepts only one value."""

    links: Optional[dict[str, str]] = Field(default=UNSET, alias="Links")
    """A map of URLs to languages. For each localized language that will view the requested TermsName, assign a URL. A
    selection of cognito:default displays for all languages that don't have a language-specific URL. For example,
    "cognito:default": "https://terms.example.com", "cognito:spanish": "https://terms.example.com/es"."""


class CreateTermsRequestDict(TypedDict):
    user_pool_id: str
    client_id: str
    terms_name: str
    terms_source: Literal["LINK"]
    enforcement: Literal["NONE"]
    links: NotRequired[dict[str, str]]
