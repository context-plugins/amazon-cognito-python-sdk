from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ChallengeNameAdminRespondToAuthChallengeRequest(str, Enum):
    """The name of the challenge that you are responding to. Possible challenges include the following: All of the
    following challenges require USERNAME and, when the app client has a client secret, SECRET_HASH in the parameters.
    Include a DEVICE_KEY for device authentication. WEB_AUTHN: Respond to the challenge with the results of a successful
    authentication with a WebAuthn authenticator, or passkey, as CREDENTIAL. Examples of WebAuthn authenticators include
    biometric devices and security keys. PASSWORD: Respond with the user's password as PASSWORD. PASSWORD_SRP: Respond
    with the initial SRP secret"""

    SMS_MFA = "SMS_MFA"
    EMAIL_OTP = "EMAIL_OTP"
    SOFTWARE_TOKEN_MFA = "SOFTWARE_TOKEN_MFA"
    SELECT_MFA_TYPE = "SELECT_MFA_TYPE"
    MFA_SETUP = "MFA_SETUP"
    PASSWORD_VERIFIER = "PASSWORD_VERIFIER"
    CUSTOM_CHALLENGE = "CUSTOM_CHALLENGE"
    SELECT_CHALLENGE = "SELECT_CHALLENGE"
    DEVICE_SRP_AUTH = "DEVICE_SRP_AUTH"
    DEVICE_PASSWORD_VERIFIER = "DEVICE_PASSWORD_VERIFIER"
    ADMIN_NO_SRP_AUTH = "ADMIN_NO_SRP_AUTH"
    NEW_PASSWORD_REQUIRED = "NEW_PASSWORD_REQUIRED"
    SMS_OTP = "SMS_OTP"
    PASSWORD = "PASSWORD"
    WEB_AUTHN = "WEB_AUTHN"
    PASSWORD_SRP = "PASSWORD_SRP"

    __str__ = str.__str__


ChallengeNameAdminRespondToAuthChallengeRequestOrStr: TypeAlias = Annotated[
    ChallengeNameAdminRespondToAuthChallengeRequest | str,
    open_enum_validator(ChallengeNameAdminRespondToAuthChallengeRequest),
]
