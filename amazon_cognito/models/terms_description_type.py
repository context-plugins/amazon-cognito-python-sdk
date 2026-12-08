from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import RFC3339DateTime, SdkBaseModel


class TermsDescriptionType(SdkBaseModel):
    terms_id: str = Field(alias="TermsId")
    """The ID of the requested terms documents."""

    terms_name: str = Field(alias="TermsName")
    """The type and friendly name of the requested terms documents."""

    enforcement: Literal["NONE"] = Field(default="NONE", alias="Enforcement")
    """This parameter is reserved for future use and currently accepts one value."""

    creation_date: RFC3339DateTime = Field(alias="CreationDate")
    """The date and time when the item was created. Amazon Cognito returns this timestamp in UNIX epoch time format.
    Your SDK might render the output in a human-readable format like ISO 8601 or a Java Date object."""

    last_modified_date: RFC3339DateTime = Field(alias="LastModifiedDate")
    """The date and time when the item was modified. Amazon Cognito returns this timestamp in UNIX epoch time format.
    Your SDK might render the output in a human-readable format like ISO 8601 or a Java Date object."""


class TermsDescriptionTypeDict(TypedDict):
    terms_id: str
    terms_name: str
    enforcement: Literal["NONE"]
    creation_date: RFC3339DateTime
    last_modified_date: RFC3339DateTime
