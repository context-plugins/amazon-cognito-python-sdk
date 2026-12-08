from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import RFC3339DateTime, SdkBaseModel


class TermsType(SdkBaseModel):
    terms_id: str = Field(alias="TermsId")
    """The ID of the terms documents."""

    user_pool_id: str = Field(alias="UserPoolId")
    """The ID of the user pool that contains the terms documents."""

    client_id: str = Field(alias="ClientId")
    """The ID of the app client that the terms documents are assigned to."""

    terms_name: str = Field(alias="TermsName")
    """The type and friendly name of the terms documents."""

    terms_source: Literal["LINK"] = Field(default="LINK", alias="TermsSource")
    """This parameter is reserved for future use and currently accepts one value."""

    enforcement: Literal["NONE"] = Field(default="NONE", alias="Enforcement")
    """This parameter is reserved for future use and currently accepts one value."""

    links: dict[str, str] = Field(alias="Links")
    """A map of URLs to languages. For each localized language that will view the requested TermsName, assign a URL. A
    selection of cognito:default displays for all languages that don't have a language-specific URL. For example,
    "cognito:default": "https://terms.example.com", "cognito:spanish": "https://terms.example.com/es"."""

    creation_date: RFC3339DateTime = Field(alias="CreationDate")
    """The date and time when the item was created. Amazon Cognito returns this timestamp in UNIX epoch time format.
    Your SDK might render the output in a human-readable format like ISO 8601 or a Java Date object."""

    last_modified_date: RFC3339DateTime = Field(alias="LastModifiedDate")
    """The date and time when the item was modified. Amazon Cognito returns this timestamp in UNIX epoch time format.
    Your SDK might render the output in a human-readable format like ISO 8601 or a Java Date object."""


class TermsTypeDict(TypedDict):
    terms_id: str
    user_pool_id: str
    client_id: str
    terms_name: str
    terms_source: Literal["LINK"]
    enforcement: Literal["NONE"]
    links: dict[str, str]
    creation_date: RFC3339DateTime
    last_modified_date: RFC3339DateTime
