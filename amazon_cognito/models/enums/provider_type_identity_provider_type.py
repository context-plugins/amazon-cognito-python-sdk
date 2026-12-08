from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ProviderTypeIdentityProviderType(str, Enum):
    """The type of IdP. Either SAML, OIDC, or a named social identity provider."""

    SAML = "SAML"
    FACEBOOK = "Facebook"
    GOOGLE = "Google"
    LOGIN_WITH_AMAZON = "LoginWithAmazon"
    SIGN_IN_WITH_APPLE = "SignInWithApple"
    OIDC = "OIDC"

    __str__ = str.__str__


ProviderTypeIdentityProviderTypeOrStr: TypeAlias = Annotated[
    ProviderTypeIdentityProviderType | str, open_enum_validator(ProviderTypeIdentityProviderType)
]
