from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DescribeUserImportJobRequest(SdkBaseModel):
    user_pool_id: str = Field(alias="UserPoolId")
    """The ID of the user pool that's associated with the import job."""

    job_id: str = Field(alias="JobId")
    """The Id of the user import job that you want to describe."""


class DescribeUserImportJobRequestDict(TypedDict):
    user_pool_id: str
    job_id: str
