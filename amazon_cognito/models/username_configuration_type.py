from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class UsernameConfigurationType(SdkBaseModel):
    case_sensitive: bool = Field(alias="CaseSensitive")
    """Specifies whether user name case sensitivity will be applied for all users in the user pool through Amazon
    Cognito APIs. For most use cases, set case sensitivity to False (case insensitive) as a best practice. When
    usernames and email addresses are case insensitive, users can sign in as the same user when they enter a different
    capitalization of their user name. Valid values include: true Enables case sensitivity for all username input. When
    this option is set to true, users must sign in using the exact capitalization of their given username, such as
    “UserName”. This is the default value. fals"""


class UsernameConfigurationTypeDict(TypedDict):
    case_sensitive: bool
