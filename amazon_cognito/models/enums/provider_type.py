from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ProviderType(str, Enum):
    """The type of IdP that you want to add. Amazon Cognito supports OIDC, SAML 2.0, Login With Amazon, Sign In With
    Apple, Google, and Facebook IdPs."""

    SAML = "SAML"
    FACEBOOK = "Facebook"
    GOOGLE = "Google"
    LOGIN_WITH_AMAZON = "LoginWithAmazon"
    SIGN_IN_WITH_APPLE = "SignInWithApple"
    OIDC = "OIDC"

    __str__ = str.__str__


ProviderTypeOrStr: TypeAlias = Annotated[ProviderType | str, open_enum_validator(ProviderType)]
