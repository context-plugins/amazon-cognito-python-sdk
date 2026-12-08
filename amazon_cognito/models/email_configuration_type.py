from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.email_sending_account import EmailSendingAccountOrStr


class EmailConfigurationType(SdkBaseModel):
    source_arn: Optional[str] = Field(default=UNSET, alias="SourceArn")
    """The ARN of a verified email address or an address from a verified domain in Amazon SES. You can set a SourceArn
    email from a verified domain only with an API request. You can set a verified email address, but not an address in a
    verified domain, in the Amazon Cognito console. Amazon Cognito uses the email address that you provide in one of the
    following ways, depending on the value that you specify for the EmailSendingAccount parameter: If you specify
    COGNITO_DEFAULT, Amazon Cognito uses this address as the custom FROM address when it emails your users using its
    built-in email account. If you"""

    reply_to_email_address: Optional[str] = Field(default=UNSET, alias="ReplyToEmailAddress")
    """The destination to which the receiver of the email should reply."""

    email_sending_account: Optional[EmailSendingAccountOrStr] = Field(default=UNSET, alias="EmailSendingAccount")
    """Specifies whether Amazon Cognito uses its built-in functionality to send your users email messages, or uses your
    Amazon Simple Email Service email configuration. Specify one of the following values: COGNITO_DEFAULT When Amazon
    Cognito emails your users, it uses its built-in email functionality. When you use the default option, Amazon Cognito
    allows only a limited number of emails each day for your user pool. For typical production environments, the default
    email limit is less than the required delivery volume. To achieve a higher delivery volume, specify DEVELOPER to use
    your Amazon SES email"""

    from_: Optional[str] = Field(default=UNSET, alias="From")
    """Either the sender’s email address or the sender’s name with their email address. For example,
    testuser@example.com or Test User . This address appears before the body of the email."""

    configuration_set: Optional[str] = Field(default=UNSET, alias="ConfigurationSet")
    """The set of configuration rules that can be applied to emails sent using Amazon Simple Email Service. A
    configuration set is applied to an email by including a reference to the configuration set in the headers of the
    email. Once applied, all of the rules in that configuration set are applied to the email. Configuration sets can be
    used to apply the following types of rules to emails: Event publishing Amazon Simple Email Service can track the
    number of send, delivery, open, click, bounce, and complaint events for each email sent. Use event publishing to
    send information about these events to oth"""


class EmailConfigurationTypeDict(TypedDict):
    source_arn: NotRequired[str]
    reply_to_email_address: NotRequired[str]
    email_sending_account: NotRequired[EmailSendingAccountOrStr]
    from_: NotRequired[str]
    configuration_set: NotRequired[str]
