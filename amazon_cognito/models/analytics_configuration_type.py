from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AnalyticsConfigurationType(SdkBaseModel):
    application_id: Optional[str] = Field(default=UNSET, alias="ApplicationId")
    """Your Amazon Pinpoint project ID."""

    application_arn: Optional[str] = Field(default=UNSET, alias="ApplicationArn")
    """The Amazon Resource Name (ARN) of an Amazon Pinpoint project that you want to connect to your user pool app
    client. Amazon Cognito publishes events to the Amazon Pinpoint project that ApplicationArn declares. You can also
    configure your application to pass an endpoint ID in the AnalyticsMetadata parameter of sign-in operations. The
    endpoint ID is information about the destination for push notifications"""

    role_arn: Optional[str] = Field(default=UNSET, alias="RoleArn")
    """The ARN of an Identity and Access Management role that has the permissions required for Amazon Cognito to publish
    events to Amazon Pinpoint analytics."""

    external_id: Optional[str] = Field(default=UNSET, alias="ExternalId")
    """The external ID of the role that Amazon Cognito assumes to send analytics data to Amazon Pinpoint."""

    user_data_shared: Optional[bool] = Field(default=UNSET, alias="UserDataShared")
    """If UserDataShared is true, Amazon Cognito includes user data in the events that it publishes to Amazon Pinpoint
    analytics."""


class AnalyticsConfigurationTypeDict(TypedDict):
    application_id: NotRequired[str]
    application_arn: NotRequired[str]
    role_arn: NotRequired[str]
    external_id: NotRequired[str]
    user_data_shared: NotRequired[bool]
