from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class EmailSendingAccount(str, Enum):
    """Specifies whether Amazon Cognito uses its built-in functionality to send your users email messages, or uses your
    Amazon Simple Email Service email configuration. Specify one of the following values: COGNITO_DEFAULT When Amazon
    Cognito emails your users, it uses its built-in email functionality. When you use the default option, Amazon Cognito
    allows only a limited number of emails each day for your user pool. For typical production environments, the default
    email limit is less than the required delivery volume. To achieve a higher delivery volume, specify DEVELOPER to use
    your Amazon SES email"""

    COGNITO_DEFAULT = "COGNITO_DEFAULT"
    DEVELOPER = "DEVELOPER"

    __str__ = str.__str__


EmailSendingAccountOrStr: TypeAlias = Annotated[EmailSendingAccount | str, open_enum_validator(EmailSendingAccount)]
