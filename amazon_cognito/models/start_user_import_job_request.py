from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class StartUserImportJobRequest(SdkBaseModel):
    user_pool_id: str = Field(alias="UserPoolId")
    """The ID of the user pool that you want to start importing users into."""

    job_id: str = Field(alias="JobId")
    """The ID of a user import job that you previously created."""


class StartUserImportJobRequestDict(TypedDict):
    user_pool_id: str
    job_id: str
