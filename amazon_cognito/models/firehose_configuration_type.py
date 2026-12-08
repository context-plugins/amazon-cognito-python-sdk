from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class FirehoseConfigurationType(SdkBaseModel):
    stream_arn: Optional[str] = Field(default=UNSET, alias="StreamArn")
    """The ARN of an Amazon Data Firehose stream that's the destination for threat protection log export."""


class FirehoseConfigurationTypeDict(TypedDict):
    stream_arn: NotRequired[str]
