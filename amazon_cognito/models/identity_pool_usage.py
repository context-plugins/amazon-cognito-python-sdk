from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class IdentityPoolUsage(SdkBaseModel):
    identity_pool_id: Optional[str] = Field(default=UNSET, alias="IdentityPoolId")
    """A name-spaced GUID (for example, us-east-1:23EC4050-6AEA-7089-A2DD-08002EXAMPLE) created by Amazon Cognito. GUID
    generation is unique within a region."""

    sync_sessions_count: Optional[int] = Field(default=UNSET, alias="SyncSessionsCount")
    """Number of sync sessions for the identity pool."""

    data_storage: Optional[int] = Field(default=UNSET, alias="DataStorage")
    """Data storage information for the identity pool."""

    last_modified_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="LastModifiedDate")
    """Date on which the identity pool was last modified."""


class IdentityPoolUsageDict(TypedDict):
    identity_pool_id: NotRequired[str]
    sync_sessions_count: NotRequired[int]
    data_storage: NotRequired[int]
    last_modified_date: NotRequired[RFC3339DateTime]
