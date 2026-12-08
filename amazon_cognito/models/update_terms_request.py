from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.enforcement import EnforcementOrStr
from .enums.terms_source import TermsSourceOrStr


class UpdateTermsRequest(SdkBaseModel):
    terms_id: str = Field(alias="TermsId")
    """The ID of the terms document that you want to update."""

    user_pool_id: str = Field(alias="UserPoolId")
    """The ID of the user pool that contains the terms that you want to update."""

    terms_name: Optional[str] = Field(default=UNSET, alias="TermsName")
    """The new name that you want to apply to the requested terms documents."""

    terms_source: Optional[TermsSourceOrStr] = Field(default=UNSET, alias="TermsSource")
    """This parameter is reserved for future use and currently accepts only one value."""

    enforcement: Optional[EnforcementOrStr] = Field(default=UNSET, alias="Enforcement")
    """This parameter is reserved for future use and currently accepts only one value."""

    links: Optional[dict[str, str]] = Field(default=UNSET, alias="Links")
    """A map of URLs to languages. For each localized language that will view the requested TermsName, assign a URL. A
    selection of cognito:default displays for all languages that don't have a language-specific URL. For example,
    "cognito:default": "https://terms.example.com", "cognito:spanish": "https://terms.example.com/es"."""


class UpdateTermsRequestDict(TypedDict):
    terms_id: str
    user_pool_id: str
    terms_name: NotRequired[str]
    terms_source: NotRequired[TermsSourceOrStr]
    enforcement: NotRequired[EnforcementOrStr]
    links: NotRequired[dict[str, str]]
