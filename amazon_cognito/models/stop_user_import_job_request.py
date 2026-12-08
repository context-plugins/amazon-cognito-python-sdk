from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class StopUserImportJobRequest(SdkBaseModel):
    user_pool_id: str = Field(alias="UserPoolId")
    """The ID of the user pool that you want to stop."""

    job_id: str = Field(alias="JobId")
    """The ID of a running user import job."""


class StopUserImportJobRequestDict(TypedDict):
    user_pool_id: str
    job_id: str
