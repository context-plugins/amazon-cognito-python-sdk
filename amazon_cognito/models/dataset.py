from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class Dataset(SdkBaseModel):
    identity_id: Optional[str] = Field(default=UNSET, alias="IdentityId")
    """A name-spaced GUID (for example, us-east-1:23EC4050-6AEA-7089-A2DD-08002EXAMPLE) created by Amazon Cognito. GUID
    generation is unique within a region."""

    dataset_name: Optional[str] = Field(default=UNSET, alias="DatasetName")
    """A string of up to 128 characters. Allowed characters are a-z, A-Z, 0-9, '_' (underscore), '-' (dash), and '.'
    (dot)."""

    creation_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="CreationDate")
    """Date on which the dataset was created."""

    last_modified_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="LastModifiedDate")
    """Date when the dataset was last modified."""

    last_modified_by: Optional[str] = Field(default=UNSET, alias="LastModifiedBy")
    """The device that made the last change to this dataset."""

    data_storage: Optional[int] = Field(default=UNSET, alias="DataStorage")
    """Total size in bytes of the records in this dataset."""

    num_records: Optional[int] = Field(default=UNSET, alias="NumRecords")
    """Number of records in this dataset."""


class DatasetDict(TypedDict):
    identity_id: NotRequired[str]
    dataset_name: NotRequired[str]
    creation_date: NotRequired[RFC3339DateTime]
    last_modified_date: NotRequired[RFC3339DateTime]
    last_modified_by: NotRequired[str]
    data_storage: NotRequired[int]
    num_records: NotRequired[int]
