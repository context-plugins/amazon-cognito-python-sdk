from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .eums_sms_configuration_type import EumsSmsConfigurationType, EumsSmsConfigurationTypeDict


class SmsConfigurationType(SdkBaseModel):
    sns_caller_arn: Optional[str] = Field(default=UNSET, alias="SnsCallerArn")
    """The Amazon Resource Name (ARN) of the Amazon SNS caller. This is the ARN of the IAM role in your Amazon Web
    Services account that Amazon Cognito will use to send SMS messages. SMS messages are subject to a spending limit."""

    external_id: Optional[str] = Field(default=UNSET, alias="ExternalId")
    """The external ID provides additional security for your IAM role. You can use an ExternalId with the IAM role that
    you use with Amazon SNS to send SMS messages for your user pool. If you provide an ExternalId, your Amazon Cognito
    user pool includes it in the request to assume your IAM role. You can configure the role trust policy to require
    that Amazon Cognito, and any principal, provide the ExternalID. If you use the Amazon Cognito Management Console to
    create a role for SMS multi-factor authentication (MFA), Amazon Cognito creates a role with the required permissions
    and a trust policy that de"""

    sns_region: Optional[str] = Field(default=UNSET, alias="SnsRegion")
    """The Amazon Web Services Region to use with Amazon SNS integration. You can choose the same Region as your user
    pool, or a supported Legacy Amazon SNS alternate Region. Amazon Cognito resources in the Asia Pacific (Seoul) Amazon
    Web Services Region must use your Amazon SNS configuration in the Asia Pacific (Tokyo) Region. For more information,
    see SMS message settings for Amazon Cognito user pools."""

    eums_sms: Optional[EumsSmsConfigurationType] = Field(default=UNSET, alias="EumsSms")


class SmsConfigurationTypeDict(TypedDict):
    sns_caller_arn: NotRequired[str]
    external_id: NotRequired[str]
    sns_region: NotRequired[str]
    eums_sms: NotRequired[EumsSmsConfigurationTypeDict]
