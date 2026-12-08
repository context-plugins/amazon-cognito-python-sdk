from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ProviderTypeProviderDescription(str, Enum):
    """The type of the provider, for example SAML. Amazon Cognito supports SAML 2.0, OIDC, and social IdPs. User pools
    list supported social IdPs by name in this response parameter: Facebook, Google, Login with Amazon, and Sign in with
    Apple."""

    SAML = "SAML"
    FACEBOOK = "Facebook"
    GOOGLE = "Google"
    LOGIN_WITH_AMAZON = "LoginWithAmazon"
    SIGN_IN_WITH_APPLE = "SignInWithApple"
    OIDC = "OIDC"

    __str__ = str.__str__


ProviderTypeProviderDescriptionOrStr: TypeAlias = Annotated[
    ProviderTypeProviderDescription | str, open_enum_validator(ProviderTypeProviderDescription)
]
