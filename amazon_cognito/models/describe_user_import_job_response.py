from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .user_import_job_type import UserImportJobType, UserImportJobTypeDict


class DescribeUserImportJobResponse(SdkBaseModel):
    user_import_job: Optional[UserImportJobType] = Field(default=UNSET, alias="UserImportJob")


class DescribeUserImportJobResponseDict(TypedDict):
    user_import_job: NotRequired[UserImportJobTypeDict]
