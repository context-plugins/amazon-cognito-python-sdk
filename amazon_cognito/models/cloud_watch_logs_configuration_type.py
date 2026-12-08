from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CloudWatchLogsConfigurationType(SdkBaseModel):
    log_group_arn: Optional[str] = Field(default=UNSET, alias="LogGroupArn")
    """The Amazon Resource Name (arn) of a CloudWatch Logs log group where your user pool sends logs. The log group must
    not be encrypted with Key Management Service and must be in the same Amazon Web Services account as your user pool.
    To send logs to log groups with a resource policy of a size greater than 5120 characters, configure a log group with
    a path that starts with /aws/vendedlogs. For more information, see Enabling logging from certain Amazon Web Services
    services."""


class CloudWatchLogsConfigurationTypeDict(TypedDict):
    log_group_arn: NotRequired[str]
