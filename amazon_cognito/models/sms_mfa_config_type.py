from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .sms_configuration_type import SmsConfigurationType, SmsConfigurationTypeDict


class SmsMfaConfigType(SdkBaseModel):
    sms_authentication_message: Optional[str] = Field(default=UNSET, alias="SmsAuthenticationMessage")
    """The SMS authentication message that will be sent to users with the code they must sign in with. The message must
    contain the {####} placeholder. Your user pool replaces the placeholder with the MFA code. If this parameter isn't
    provided, your user pool sends a default message."""

    sms_configuration: Optional[SmsConfigurationType] = Field(default=UNSET, alias="SmsConfiguration")


class SmsMfaConfigTypeDict(TypedDict):
    sms_authentication_message: NotRequired[str]
    sms_configuration: NotRequired[SmsConfigurationTypeDict]
