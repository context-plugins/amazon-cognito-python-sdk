from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class EumsSmsConfigurationType(SdkBaseModel):
    caller_arn: str = Field(alias="CallerArn")
    """The ARN of the IAM role that Amazon Cognito assumes to send SMS messages through Amazon Web Services End User
    Messaging SMS. The role must grant permission to call the sms-voice:SendTextMessage operation."""

    external_id: Optional[str] = Field(default=UNSET, alias="ExternalId")
    """The external ID that Amazon Cognito includes when it assumes the CallerArn role. Use this value as a condition in
    the role trust policy to prevent the confused deputy problem."""

    origination_identity: Optional[str] = Field(default=UNSET, alias="OriginationIdentity")
    """The origination identity that Amazon Web Services End User Messaging SMS uses to send messages to your users.
    This value can be one of the following: A phone number – A long code, toll-free number, or short code that is
    assigned to your account. A sender ID – An alphabetic name that identifies the message sender in supported
    countries. A phone pool – A group of phone numbers that Amazon Web Services End User Messaging SMS selects from when
    it sends messages. You can provide an E.164 phone number or the ARN of the phone number, sender ID, or phone pool.
    Amazon Web Services End User Messaging SM"""

    configuration_set_name: Optional[str] = Field(default=UNSET, alias="ConfigurationSetName")
    """The name of the Amazon Web Services End User Messaging SMS configuration set that Amazon Cognito applies to
    messages, for logging and event destinations. If you omit this member, Amazon Cognito sends messages without
    applying a configuration set."""

    in_entity_id: Optional[str] = Field(default=UNSET, alias="InEntityId")
    """The principal entity ID required by India's Distributed Ledger Technology (DLT) regulations for SMS messages."""

    in_template_id: Optional[str] = Field(default=UNSET, alias="InTemplateId")
    """The registered template ID for the message template required by India's DLT regulations for SMS messages."""

    region: Optional[str] = Field(default=UNSET, alias="Region")
    """The Amazon Web Services Region of the Amazon Web Services End User Messaging SMS resources that Amazon Cognito
    uses to send messages. Amazon Web Services End User Messaging SMS must be available in your user pool's Region. If
    you omit this parameter, Amazon Cognito uses the same Region as your user pool. You can also set this parameter to
    your user pool's Region explicitly. Amazon Cognito rejects any other value with an InvalidParameterException."""


class EumsSmsConfigurationTypeDict(TypedDict):
    caller_arn: str
    external_id: NotRequired[str]
    origination_identity: NotRequired[str]
    configuration_set_name: NotRequired[str]
    in_entity_id: NotRequired[str]
    in_template_id: NotRequired[str]
    region: NotRequired[str]
