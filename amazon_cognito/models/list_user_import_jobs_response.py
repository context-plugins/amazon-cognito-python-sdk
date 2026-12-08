from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .user_import_job_type import UserImportJobType, UserImportJobTypeDict


class ListUserImportJobsResponse(SdkBaseModel):
    user_import_jobs: Optional[list[UserImportJobType]] = Field(default=UNSET, alias="UserImportJobs")
    """An array of user import jobs from the requested user pool. For each, the response includes logging destination,
    status, and the Amazon S3 pre-signed URL for CSV upload."""

    pagination_token: Optional[str] = Field(default=UNSET, alias="PaginationToken")
    """The identifier that Amazon Cognito returned with the previous request to this operation. When you include a
    pagination token in your request, Amazon Cognito returns the next set of items in the list. By use of this token,
    you can paginate through the full list of items."""


class ListUserImportJobsResponseDict(TypedDict):
    user_import_jobs: NotRequired[list[UserImportJobTypeDict]]
    pagination_token: NotRequired[str]
