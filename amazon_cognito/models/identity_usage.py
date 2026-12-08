from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class IdentityUsage(SdkBaseModel):
    identity_id: Optional[str] = Field(default=UNSET, alias="IdentityId")
    """A name-spaced GUID (for example, us-east-1:23EC4050-6AEA-7089-A2DD-08002EXAMPLE) created by Amazon Cognito. GUID
    generation is unique within a region."""

    identity_pool_id: Optional[str] = Field(default=UNSET, alias="IdentityPoolId")
    """A name-spaced GUID (for example, us-east-1:23EC4050-6AEA-7089-A2DD-08002EXAMPLE) created by Amazon Cognito. GUID
    generation is unique within a region."""

    last_modified_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="LastModifiedDate")
    """Date on which the identity was last modified."""

    dataset_count: Optional[int] = Field(default=UNSET, alias="DatasetCount")
    """Number of datasets for the identity."""

    data_storage: Optional[int] = Field(default=UNSET, alias="DataStorage")
    """Total data storage for this identity."""


class IdentityUsageDict(TypedDict):
    identity_id: NotRequired[str]
    identity_pool_id: NotRequired[str]
    last_modified_date: NotRequired[RFC3339DateTime]
    dataset_count: NotRequired[int]
    data_storage: NotRequired[int]
