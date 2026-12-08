from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class S3ConfigurationType(SdkBaseModel):
    bucket_arn: Optional[str] = Field(default=UNSET, alias="BucketArn")
    """The ARN of an Amazon S3 bucket that's the destination for threat protection log export."""


class S3ConfigurationTypeDict(TypedDict):
    bucket_arn: NotRequired[str]
