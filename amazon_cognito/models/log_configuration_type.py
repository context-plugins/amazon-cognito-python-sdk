from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .cloud_watch_logs_configuration_type import CloudWatchLogsConfigurationType, CloudWatchLogsConfigurationTypeDict
from .enums.event_source import EventSourceOrStr
from .enums.log_level import LogLevelOrStr
from .firehose_configuration_type import FirehoseConfigurationType, FirehoseConfigurationTypeDict
from .s3_configuration_type import S3ConfigurationType, S3ConfigurationTypeDict


class LogConfigurationType(SdkBaseModel):
    log_level: LogLevelOrStr = Field(alias="LogLevel")
    """The errorlevel selection of logs that a user pool sends for detailed activity logging. To send userNotification
    activity with information about message delivery, choose ERROR with CloudWatchLogsConfiguration. To send
    userAuthEvents activity with user logs from threat protection with the Plus feature plan, choose INFO with one of
    CloudWatchLogsConfiguration, FirehoseConfiguration, or S3Configuration."""

    event_source: EventSourceOrStr = Field(alias="EventSource")
    """The source of events that your user pool sends for logging. To send error-level logs about user notification
    activity, set to userNotification. To send info-level logs about threat-protection user activity in user pools with
    the Plus feature plan, set to userAuthEvents."""

    cloud_watch_logs_configuration: Optional[CloudWatchLogsConfigurationType] = Field(
        default=UNSET, alias="CloudWatchLogsConfiguration"
    )
    s3_configuration: Optional[S3ConfigurationType] = Field(default=UNSET, alias="S3Configuration")
    firehose_configuration: Optional[FirehoseConfigurationType] = Field(default=UNSET, alias="FirehoseConfiguration")


class LogConfigurationTypeDict(TypedDict):
    log_level: LogLevelOrStr
    event_source: EventSourceOrStr
    cloud_watch_logs_configuration: NotRequired[CloudWatchLogsConfigurationTypeDict]
    s3_configuration: NotRequired[S3ConfigurationTypeDict]
    firehose_configuration: NotRequired[FirehoseConfigurationTypeDict]
